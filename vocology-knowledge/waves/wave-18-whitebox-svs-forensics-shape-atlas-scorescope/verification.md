# Wave 18 — primary-source, white-box PyTorch, & blind audit verification

**Dispatch:** [`dispatch.md`](dispatch.md)
**Runner:** Direct white-box inspection of `<workspace>/SemBridge/sembridge/models/{savae.py, cfm.py, generator.py}` and `<workspace>/SoulX-Singer/soulxsinger/models/{soulxsinger_svc.py, modules/flow_matching.py, modules/whisper_encoder.py}` + SHA-256 license snapshots (`<workspace>/licence-snapshots/2026-12-17/`) + `whitebox_v4_1_comparison.json` + two independent 100% blind single-track Google AI Studio audits + Director ear verification. Run 2026-12-17.

## Result

| bucket | count | notes |
|---|---|---|
| existence resolved | **8 / 8** | Every upstream source module, SHA-256 license snapshot, AI Studio chat transcript, and JSON forensic report verified live |
| fabricated | **0** | — |
| confirmed on primary source | **8 / 8** | Exact PyTorch equations, CLI `vocal-critic glitch-scan` JSON output (`95.5/100 PASS, 0 FAILs`), `40/40` Python `pytest` + `7/7` TypeScript `ScoreScope` tests passing |

## Key Live Receipts (2026-12-17)

- **Upstream Licenses Snapshotted (`<workspace>/licence-snapshots/2026-12-17/`):** `ace-step-apache-2.0.txt` (`sha256: b728e3ba4b4e`, `11,560 B`), `basic-pitch-apache-2.0.txt` (`sha256: d98c2f738f4f`, `11,389 B`), `loc-afc-clean-corpus-manifest-pd.txt` (`sha256: 6b2a2b128b25`, `14,187 B`).
- **Google AI Studio Primary Transcripts (`BROWSER_HOST_FACTS` verified):**
  - Scientific Monograph Co-Authorship (`Propositions 1–5`, Wave 6 Subglottal Arc, `Laws I–VIII`): `https://aistudio.google.com/prompts/1DzQP84xoPgmvSzvitsTibV4ou81PMKIR`
  - Blind Fresh-Chat Audit `#1 SemBridge 44.1k White-Box v4.1` (`8.5/10` Naturalness, `9.5/10` Intonation): `https://aistudio.google.com/prompts/1DOYimKBfIspfZO90b8bqUTjsOblnHplk`
  - Blind Fresh-Chat Audit `#2 SemBridge -> SoulX-SVC White-Box v4.1` (`8.5/10` Naturalness, `9.5/10` Intonation): `https://aistudio.google.com/prompts/1G6T0UxnpXAbvsm21tUZkcLAh1YwlrGBy`
- **Local Experimental & CLI Receipts:** `whitebox_v4_1_comparison.json` (`#1`: `14 -> 0` FAILs, `98.2%` pitch, `10.3c` MAE, `0.0%` WER, `VocPQ 7.812`; `#2`: `29 -> 10` FAILs, `93.8%` pitch, `8.9c` MAE, `MixPQ 8.064`) + Director ground-truth preference (`#1 > #2`).
