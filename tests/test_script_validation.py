"""Unit tests for URL and output path validation in research scripts.

Standard library only (runs via ``python -m unittest discover -s tests``).
"""

from __future__ import annotations

import importlib.util
import io
import json
import socket
import tempfile
import unittest
import urllib.request
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent


def _load_module(name: str, rel_path: str):
    path = ROOT / rel_path
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


collect_wave = _load_module("collect_wave", "model-knowledge/scripts/collect_wave.py")
preread = _load_module("preread", "tensor-engine-knowledge/scripts/preread.py")


def _addrinfo(ip: str, port: int = 443) -> list[tuple]:
    if ":" in ip:
        return [(socket.AF_INET6, socket.SOCK_STREAM, 6, "", (ip, port, 0, 0))]
    return [(socket.AF_INET, socket.SOCK_STREAM, 6, "", (ip, port))]


class _FakeResponse(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        self.close()
        return False


class TestUrlValidation(unittest.TestCase):
    MODULES = (("collect_wave", collect_wave), ("preread", preread))

    def test_rejects_disallowed_schemes(self) -> None:
        bad_urls = [
            "file:///etc/passwd",
            "FILE:///C:/Windows/win.ini",
            "ftp://example.com/archive.tar.gz",
            "gopher://example.com/1",
            "data:text/plain;base64,SGVsbG8=",
            "/relative/path",
            "",
            "   ",
        ]
        for mod_name, mod in self.MODULES:
            for url in bad_urls:
                with self.subTest(module=mod_name, url=url):
                    with self.assertRaises(ValueError):
                        mod.validate_url(url)

    def test_rejects_missing_hostname(self) -> None:
        for mod_name, mod in self.MODULES:
            with self.subTest(module=mod_name):
                with self.assertRaises(ValueError):
                    mod.validate_url("https:///no-host")

    def test_rejects_non_public_ips(self) -> None:
        blocked_ips = [
            "127.0.0.1",
            "::1",
            "169.254.169.254",
            "fe80::1",
            "fe80::1%eth0",
            "10.0.0.1",
            "172.16.0.1",
            "192.168.1.10",
            "fc00::1",
            "224.0.0.1",
            "ff02::1",
            "0.0.0.0",
            "::",
            "100.64.0.1",
            "::ffff:127.0.0.1",
            "::ffff:169.254.169.254",
            "::ffff:10.0.0.1",
        ]
        for mod_name, mod in self.MODULES:
            for ip in blocked_ips:
                with self.subTest(module=mod_name, ip=ip):
                    with mock.patch.object(
                        mod.socket, "getaddrinfo", return_value=_addrinfo(ip)
                    ):
                        with self.assertRaises(ValueError):
                            mod.validate_url("https://target.example/resource")

    def test_rejects_dual_stack_when_any_resolved_ip_is_blocked(self) -> None:
        mixed = _addrinfo("93.184.216.34") + _addrinfo("::1")
        for mod_name, mod in self.MODULES:
            with self.subTest(module=mod_name):
                with mock.patch.object(mod.socket, "getaddrinfo", return_value=mixed):
                    with self.assertRaises(ValueError):
                        mod.validate_url("https://dual-stack.example/file")

    def test_handles_dns_resolution_failure_cleanly(self) -> None:
        for mod_name, mod in self.MODULES:
            with self.subTest(module=mod_name):
                with mock.patch.object(
                    mod.socket,
                    "getaddrinfo",
                    side_effect=socket.gaierror("name or service not known"),
                ):
                    with self.assertRaisesRegex(ValueError, "Failed to resolve host"):
                        mod.validate_url("https://nonexistent.invalid/data")

    def test_accepts_public_https_url(self) -> None:
        public = _addrinfo("93.184.216.34") + _addrinfo("2606:2800:220:1:248:1893:25c8:1946")
        for mod_name, mod in self.MODULES:
            with self.subTest(module=mod_name):
                with mock.patch.object(mod.socket, "getaddrinfo", return_value=public):
                    self.assertEqual(
                        mod.validate_url("https://example.com/artifact.flac"),
                        "https://example.com/artifact.flac",
                    )

    def test_redirect_handler_blocks_internal_and_non_http_targets(self) -> None:
        for mod_name, mod in self.MODULES:
            handler = mod._ValidatingRedirectHandler()
            req = urllib.request.Request("https://example.com/start")

            with self.subTest(module=mod_name, target="loopback"):
                fp = mock.Mock()
                with mock.patch.object(
                    mod.socket, "getaddrinfo", return_value=_addrinfo("127.0.0.1", 80)
                ):
                    with self.assertRaises(ValueError):
                        handler.redirect_request(
                            req, fp, 302, "Found", {}, "http://127.0.0.1/admin"
                        )
                fp.close.assert_called_once()

            with self.subTest(module=mod_name, target="metadata"):
                fp = mock.Mock()
                with mock.patch.object(
                    mod.socket,
                    "getaddrinfo",
                    return_value=_addrinfo("169.254.169.254", 80),
                ):
                    with self.assertRaises(ValueError):
                        handler.redirect_request(
                            req,
                            fp,
                            302,
                            "Found",
                            {},
                            "http://169.254.169.254/latest/meta-data/",
                        )
                fp.close.assert_called_once()

            with self.subTest(module=mod_name, target="ftp_scheme"):
                fp = mock.Mock()
                with self.assertRaises(ValueError):
                    handler.redirect_request(
                        req, fp, 302, "Found", {}, "ftp://example.com/secret"
                    )
                fp.close.assert_called_once()

    def test_collect_wave_allow_loopback_opt_in(self) -> None:
        with mock.patch.object(
            collect_wave.socket, "getaddrinfo", return_value=_addrinfo("127.0.0.1", 8188)
        ):
            with self.assertRaises(ValueError):
                collect_wave.validate_url("http://127.0.0.1:8188/view")
            self.assertEqual(
                collect_wave.validate_url(
                    "http://127.0.0.1:8188/view", allow_loopback=True
                ),
                "http://127.0.0.1:8188/view",
            )

        # Even with allow_loopback=True, metadata and file:// must stay blocked.
        with mock.patch.object(
            collect_wave.socket,
            "getaddrinfo",
            return_value=_addrinfo("169.254.169.254", 80),
        ):
            with self.assertRaises(ValueError):
                collect_wave.validate_url(
                    "http://169.254.169.254/latest/meta-data/", allow_loopback=True
                )
        with self.assertRaises(ValueError):
            collect_wave.validate_url("file:///etc/passwd", allow_loopback=True)

        parsed = collect_wave._parse_args(["--allow-loopback", "batch.json"])
        self.assertTrue(parsed.allow_loopback)
        self.assertEqual(parsed.batch_output, "batch.json")


class TestCollectWavePathAndDownload(unittest.TestCase):
    def test_rejects_traversal_and_invalid_filename_prefixes(self) -> None:
        bad_prefixes = [
            "",
            "   ",
            ".",
            "..",
            "../escape",
            "..\\..\\escape",
            "subdir/track_mix",
            "subdir\\track_mix",
            "track..mix",
            "track\x00mix",
        ]
        for raw in bad_prefixes:
            with self.subTest(prefix=raw):
                with self.assertRaises(ValueError):
                    collect_wave.validate_filename_prefix(raw)

    def test_resolve_output_path_enforces_containment(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            valid = collect_wave.resolve_output_path(
                base, "cue-ardent-ready-s101", "ardent-ready-s101", "track_mix", ".flac"
            )
            self.assertEqual(
                valid,
                base / "cue-ardent-ready-s101" / "ardent-ready-s101-track_mix.flac",
            )
            with self.assertRaises(ValueError):
                collect_wave.resolve_output_path(
                    base, "cue-ardent-ready-s101", "../../escape", "track_mix", ".flac"
                )

    def test_main_downloads_valid_https_artifact_with_timeout(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            batch_file = tmp_path / "batch.json"
            batch_file.write_text(
                json.dumps(
                    {
                        "outputs": [
                            {
                                "job_id": "bfde6090-1234-5678-90ab-cdef12345678",
                                "filename_prefix": "track_mix",
                                "filename": "abc123.flac",
                                "class_type": "SaveAudioAdvanced",
                                "url": "https://cdn.example.com/abc123.flac",
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )

            fake_opener = mock.Mock()
            fake_opener.open.return_value = _FakeResponse(b"FLACDATA")

            with (
                mock.patch.object(collect_wave, "BASE", tmp_path / "grounded"),
                mock.patch.object(
                    collect_wave.socket,
                    "getaddrinfo",
                    return_value=_addrinfo("93.184.216.34"),
                ),
                mock.patch.object(
                    collect_wave.urllib.request,
                    "build_opener",
                    return_value=fake_opener,
                ),
                mock.patch("builtins.print"),
            ):
                collect_wave.main(str(batch_file))

            expected = (
                tmp_path
                / "grounded"
                / "cue-ardent-ready-s101"
                / "ardent-ready-s101-track_mix.flac"
            )
            self.assertTrue(expected.is_file())
            self.assertEqual(expected.read_bytes(), b"FLACDATA")
            fake_opener.open.assert_called_once_with(
                "https://cdn.example.com/abc123.flac",
                timeout=collect_wave.DEFAULT_TIMEOUT,
            )

    def test_main_rejects_backslash_traversal_before_download(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            batch_file = tmp_path / "batch.json"
            batch_file.write_text(
                json.dumps(
                    {
                        "outputs": [
                            {
                                "job_id": "bfde6090-1234-5678-90ab-cdef12345678",
                                "filename_prefix": "..\\..\\evil",
                                "filename": "evil.flac",
                                "class_type": "SaveAudioAdvanced",
                                "url": "https://cdn.example.com/evil.flac",
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )

            with (
                mock.patch.object(collect_wave, "BASE", tmp_path / "grounded"),
                mock.patch.object(collect_wave, "open_validated_url") as open_mock,
            ):
                with self.assertRaises(ValueError):
                    collect_wave.main(str(batch_file))
            open_mock.assert_not_called()
            self.assertFalse((tmp_path / "grounded").exists())


class TestPrereadReadSource(unittest.TestCase):
    def test_read_source_valid_https_strips_html_and_passes_timeout(self) -> None:
        fake_opener = mock.Mock()
        fake_opener.open.return_value = _FakeResponse(
            b"<html><head><title>T</title></head><body><p>Hello world</p></body></html>"
        )
        with (
            mock.patch.object(
                preread.socket,
                "getaddrinfo",
                return_value=_addrinfo("93.184.216.34"),
            ),
            mock.patch.object(
                preread.urllib.request, "build_opener", return_value=fake_opener
            ),
        ):
            label, text = preread.read_source(("url", "https://example.com/page"))

        self.assertEqual(label, "https://example.com/page")
        self.assertEqual(text, "Hello world")
        self.assertEqual(fake_opener.open.call_count, 1)
        _, kwargs = fake_opener.open.call_args
        self.assertEqual(kwargs["timeout"], preread.DEFAULT_TIMEOUT)

    def test_read_source_rejects_file_url_but_allows_file_kind(self) -> None:
        with self.assertRaises(ValueError):
            preread.read_source(("url", "file:///etc/passwd"))

        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "note.txt"
            p.write_text("local content", encoding="utf-8")
            label, text = preread.read_source(("file", str(p)))
            self.assertEqual(label, str(p))
            self.assertEqual(text, "local content")


if __name__ == "__main__":
    unittest.main()
