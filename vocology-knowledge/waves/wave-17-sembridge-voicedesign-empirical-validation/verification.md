# Wave 17 — primary-source & empirical receipt verification

**Dispatch:** [`dispatch.md`](dispatch.md)
**Runner:** Live upstream license/API fetches (`QwenLM/Qwen3-TTS`, `OpenBMB/VoxCPM`, `maya-research/maya1`, `hubertsiuzdak/snac`, `OpenSLR 109`) + local RTX 5090 blind empirical receipts (`Practice Runs 9, 9B, 9C, 10, 10B`, and `10B` Bonus Cast; `17` blind Director verdicts). Run 2026-12-16.

## Result

| bucket | count | notes |
|---|---|---|
| existence resolved | **8 / 8** | Every upstream model/dataset record and local blind-review receipt verified live |
| fabricated | **0** | — |
| confirmed on primary source | **8 / 8** | Exact Apache-2.0/MIT/CC-BY-4.0 licenses snapshotted (`<workspace>/licence-snapshots/2026-12-16/`) + raw JSON gate receipts matched |

## Key Live Receipts (2026-12-16)

- **Upstream Licenses Snapshotted (`<workspace>/licence-snapshots/2026-12-16/`):** `qwen3-tts-apache-2.0.txt` (`sha256: a44a6081c73a`, `11,343 B`), `voxcpm2-apache-2.0.txt` (`sha256: 4f10acc209ad`, `11,298 B`), `maya1-apache-2.0.txt` (`sha256: d00707985eca`, `58,339 B`), `snac-mit.txt` (`sha256: a82cc54b23e2`, `1,100 B`), `hifi-tts-openslr109-cc-by-4.0.txt` (`sha256: 827f1dd8cbba`, `3,409 B`).
- **Local Blind Listening Receipts:** `practice_run9_report.json` + `blind_key.json`, `practice_run9b_report.json` + `blind_key_9b.json`, `practice_run9c_report.json` + `blind_key_9c.json`, `practice_run10_report.json` + `blind_key_10.json`, `practice_run10b_report.json` + `blind_key_10b.json`, and `bonus_midnight_sage_report.json` + `blind_key_bonus.json` (`4-for-4` blind PASS in `10B` + `2-for-2` blind PASS in Bonus Cast).
