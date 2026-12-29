# Wave 23 — primary-source, white-box & blind-ear verification

**Runner:** Direct verification against merged `dogfood-lab/dogfood-vocals` `main` (`PRs #48-#50`, `c684c6a`, `186` pytest, `14/14` Node CLI, `4/4` green GitHub Actions CI across Node 22/24 & Python 3.11/3.12, extending Gemini Agent's streak to `44` consecutive first-shot PRs), fresh blind Google AI Studio (`Gemini 4 Carbon`) session `1MU5P_ftxtrh5cIglpye13pCuhbq3XwLs` (`5.4/10`, `+1.6` over v3 `3.8/10`, `crit_9a12a2178ed8`), RTX 5090 v4 render telemetry (`orig01_v4_summary.json`, `task-46398.log`, `0.71%` WER, `19/20` zero-WER phrases, `17.1c` MAE, `8.4c` CadHold), real-boundary CLI runs (`task-46413.log`, `task-46456.log`, `task-46485.log` confirming `8.36 -> 2.02 dB` adjacent RMS step), and live SQLite FTS5 `<workspace>/rnd-local/bridge/patterns.db` (`53` patterns: `25 PROVEN`, `6 FALSIFIED`, `22 CANDIDATE`; `17` critiques across `7` unique songs). Run 2026-12-19.

## Result

| bucket | count | notes |
|---|---|---|
| existence resolved | **3 / 3** | Every finding maps directly to merged GitHub PRs (`#48`–`#50`), live RTX 5090 WAV/Whisper/FCPE/YIN measurements, SQLite `patterns.db` records, and unfiltered blind AI Studio (`Gemini 4 Carbon`) audio evaluation. |
| verified primary / empirical | **3 / 3** | Zero unverified secondary claims; all v3 -> v4 A/B deltas (`3.8 -> 5.4/10`, `1.43% -> 0.71%` WER, `8.36 -> 2.02 dB` adjacent RMS step, `18.3c -> 17.1c` MAE, `9.0c -> 8.4c` CadHold) reproduced directly on Robot rig. |
| refuted / retired | **0** | `PAT-034` (`-34 dBFS` synthetic 1/f pink-noise breaths & light comb reverb) was honestly falsified via blind ear audit (`1MU5P_ftxtrh5cIglpye13pCuhbq3XwLs`), marked `FALSIFIED` in `patterns.db`, and superseded by candidate laws `PAT-035`–`PAT-037`. |
