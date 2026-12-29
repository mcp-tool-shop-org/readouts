"""Collect a Comfy Cloud batch-output JSON into Grounded run-artifact folders.

Usage: python collect_wave.py <batch_output.json>
- Downloads every output whose job_id is in MAP into its cue folder with
  canonical fixture-style names (<short>-track_mix.flac etc.).
- Instrumented job: downloads only .txt telemetry; audio filenames go to the
  determinism comparison instead of disk.
- Prints per-folder inventory, every LUFS/BPM manifest line, sha256 table,
  and the instrumented-vs-production content-address comparison.
"""
import argparse
import hashlib
import ipaddress
import json
import socket
import sys
import urllib.parse
import urllib.request
from pathlib import Path

BASE = Path(r"model-knowledge/generated/grounded")
DEFAULT_TIMEOUT = 40
ALLOWED_SCHEMES = frozenset({"http", "https"})

MAP = {
    "bfde6090": ("cue-ardent-ready-s101", "ardent-ready-s101"),
    "af5983d5": ("cue-ardent-ready-s102", "ardent-ready-s102"),
    "41639142": ("cue-ardent-sweep-s103", "ardent-sweep-s103"),
    "e1080f7a": ("cue-ardent-sweep-s104", "ardent-sweep-s104"),
    "ba9fdcfd": ("cue-court-martial-s105", "court-martial-s105"),
    "e58cd3b6": ("cue-court-martial-s106", "court-martial-s106"),
    "71c004dc": ("cue-ambush-s201", "ambush-s201"),
    "ba8ed7b8": ("cue-derelict-s202", "derelict-s202"),
    "8b12e374": ("cue-freeport-s301", "freeport-s301"),
    "a2450dd0": ("cue-contracts-s302", "contracts-s302"),
    "8e79d1ba": ("cue-communion-s401", "communion-s401"),   # failed run; remap replaces
    "b1d49f9b": ("cue-investigation-s501", "investigation-s501"),
    "92bd0ee0": ("cue-crew-s601", "crew-s601"),
    "ca6dd409": ("_instrumented-ardent-ready-s101", "instr-ardent-ready-s101"),
    # remap batch
    "318d8252": ("cue-communion-s401", "communion-s401"),
    "bf663bac": ("cue-investigation-s501", "investigation-s501"),
    "68a54a21": ("cue-crew-s601", "crew-s601"),
}

PRODUCTION_S101 = "bfde6090"
INSTRUMENTED = "ca6dd409"


def _is_disallowed_ip(ip_str: str, *, allow_loopback: bool = False) -> bool:
    ip = ipaddress.ip_address(ip_str.split("%", 1)[0])
    if isinstance(ip, ipaddress.IPv6Address) and ip.ipv4_mapped is not None:
        ip = ip.ipv4_mapped
    if allow_loopback and ip.is_loopback:
        return False
    return (
        ip.is_private
        or ip.is_loopback
        or ip.is_link_local
        or ip.is_multicast
        or ip.is_unspecified
        or ip.is_reserved
        or not ip.is_global
    )


def validate_url(url: str, *, allow_loopback: bool = False) -> str:
    """Ensure url is an http(s) URL resolving only to public IP addresses."""
    if not isinstance(url, str) or not url.strip():
        raise ValueError("URL must be a non-empty string")
    parsed = urllib.parse.urlparse(url)
    scheme = parsed.scheme.lower()
    if scheme not in ALLOWED_SCHEMES:
        raise ValueError(f"Unsupported URL scheme {parsed.scheme!r}; only http and https are allowed")
    host = parsed.hostname
    if not host:
        raise ValueError(f"URL is missing a hostname: {url!r}")
    try:
        port = parsed.port
    except ValueError as exc:
        raise ValueError(f"Invalid port in URL {url!r}: {exc}") from exc
    resolved_port = port or (443 if scheme == "https" else 80)
    try:
        addrinfos = socket.getaddrinfo(host, resolved_port, type=socket.SOCK_STREAM)
    except socket.gaierror as exc:
        raise ValueError(f"Failed to resolve host {host!r} in URL {url!r}: {exc}") from exc
    if not addrinfos:
        raise ValueError(f"Host {host!r} in URL {url!r} resolved to no IP addresses")
    for _family, _socktype, _proto, _canonname, sockaddr in addrinfos:
        ip_str = sockaddr[0]
        if _is_disallowed_ip(ip_str, allow_loopback=allow_loopback):
            raise ValueError(f"Blocked non-public IP address {ip_str} for host {host!r} in URL {url!r}")
    return url


class _ValidatingRedirectHandler(urllib.request.HTTPRedirectHandler):
    def __init__(self, *, allow_loopback: bool = False) -> None:
        super().__init__()
        self._allow_loopback = allow_loopback

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        try:
            validate_url(newurl, allow_loopback=self._allow_loopback)
        except Exception:
            if fp is not None:
                fp.close()
            raise
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def open_validated_url(
    url: str,
    *,
    timeout: float = DEFAULT_TIMEOUT,
    allow_loopback: bool = False,
):
    validate_url(url, allow_loopback=allow_loopback)
    opener = urllib.request.build_opener(
        _ValidatingRedirectHandler(allow_loopback=allow_loopback)
    )
    return opener.open(url, timeout=timeout)


def validate_filename_prefix(raw_prefix: str) -> str:
    """Enforce a strict single-segment filename prefix with no path separators or traversal."""
    if not isinstance(raw_prefix, str) or not raw_prefix.strip():
        raise ValueError("filename_prefix must be a non-empty string")
    if "/" in raw_prefix or "\\" in raw_prefix or "\x00" in raw_prefix:
        raise ValueError(f"Invalid filename_prefix {raw_prefix!r}: path separators are not allowed")
    if ".." in raw_prefix or raw_prefix == ".":
        raise ValueError(f"Invalid filename_prefix {raw_prefix!r}: parent or dot segments are not allowed")
    p = Path(raw_prefix)
    if p.name != raw_prefix or p.parts != (raw_prefix,):
        raise ValueError(f"Invalid filename_prefix {raw_prefix!r}: must be a single filename segment")
    return raw_prefix


def resolve_output_path(base: Path, folder: str, short: str, prefix: str, ext: str) -> Path:
    """Build destination path and verify it stays strictly within (base / folder)."""
    folder_dir = (base / folder).resolve()
    dest = base / folder / f"{short}-{prefix}{ext}"
    resolved_dest = dest.resolve()
    if not resolved_dest.is_relative_to(folder_dir) or resolved_dest == folder_dir:
        raise ValueError(f"Output path {dest!r} escapes target directory {folder_dir!r}")
    return dest


def main(path: str, *, allow_loopback: bool = False, timeout: float = DEFAULT_TIMEOUT) -> None:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    outputs = data["outputs"]
    by_job: dict[str, dict[str, str]] = {}
    downloaded = []
    for out in outputs:
        jid8 = out["job_id"][:8]
        if jid8 not in MAP:
            continue
        folder, short = MAP[jid8]
        prefix = validate_filename_prefix(out["filename_prefix"])
        by_job.setdefault(jid8, {})[prefix] = out["filename"]
        ext = ".flac" if out["class_type"] == "SaveAudioAdvanced" else ".txt"
        if jid8 == INSTRUMENTED and ext == ".flac":
            continue  # determinism check uses content-addresses, not bytes
        dest = resolve_output_path(BASE, folder, short, prefix, ext)
        if dest.exists() and dest.stat().st_size > 0:
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        with open_validated_url(
            out["url"],
            timeout=timeout,
            allow_loopback=allow_loopback,
        ) as r, open(dest, "wb") as f:
            while chunk := r.read(1 << 20):
                f.write(chunk)
        downloaded.append(dest)

    print(f"downloaded {len(downloaded)} new files")
    for folder in sorted({m[0] for m in MAP.values()}):
        d = BASE / folder
        if not d.exists():
            continue
        files = sorted(p for p in d.iterdir() if p.is_file())
        if not files:
            continue
        print(f"\n== {folder} ({len(files)} files)")
        for p in files:
            digest = hashlib.sha256(p.read_bytes()).hexdigest()[:16]
            line = f"  {p.name}  {p.stat().st_size}  sha256:{digest}"
            if p.suffix == ".txt":
                line += "  | " + p.read_text(encoding="utf-8", errors="replace").strip()[:120]
            print(line)

    prod = by_job.get(PRODUCTION_S101, {})
    instr = by_job.get(INSTRUMENTED, {})
    if prod and instr:
        print("\n== determinism: instrumented vs production s101 (cloud content-addresses)")
        for key in sorted(prod):
            a, b = prod.get(key), instr.get(key)
            verdict = "MATCH" if a == b else "DIFFER"
            print(f"  {key}: {verdict}  prod={str(a)[:12]}  instr={str(b)[:12]}")


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    ap = argparse.ArgumentParser(
        description="Collect a Comfy Cloud batch-output JSON into Grounded run-artifact folders."
    )
    ap.add_argument("batch_output", help="Path to Comfy Cloud batch-output JSON file")
    ap.add_argument(
        "--allow-loopback",
        action="store_true",
        help="Allow downloads from loopback targets (e.g. a trusted local Comfy server)",
    )
    return ap.parse_args(argv)


if __name__ == "__main__":
    args = _parse_args()
    main(args.batch_output, allow_loopback=args.allow_loopback)
