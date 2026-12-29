# Wave 21 — primary-source, white-box & matched-ear verification

**Runner:** Direct verification against merged `dogfood-lab/dogfood-vocals` `main` (`PRs #34-#40`, `c51797a`, `155` pytest, `13/13` Node CLI, `4/4` green GitHub Actions CI across Node 22/24 & Python 3.11/3.12), `orig01_v2_summary.json` (`MixPQ 7.946 / CE 7.485`), `remix_orig01_v2_room_bass.py` (`V2_sub = 64.8 dB`, `+5.8 dB` midrange pocket), live SQLite FTS5 `<workspace>/rnd-local/bridge/patterns.db` (`37` patterns, `11` critiques incl. `crit_b5f1d5a069d0`, `crit_e7f1772f4b78`, `crit_2e27d84e1fb1`, `crit_5f93e957e476`, `crit_66f77ce9b255`), Google AI Studio blind sessions `1S0BVLGUI6UK4ox33OcMmol32jMfnu36z` & `1ClVpvjaqhszmJyFtoQB4TPwYlVCp04Up`, and Director auditions. Run 2026-12-18.

## Result

| bucket | count | notes |
|---|---|---|
| existence resolved | **4 / 4** | Every finding maps directly to merged GitHub PRs (`#34`–`#40`), live acoustic WAV forensics, SQLite records, and blind AI Studio + Director ear audits. |
| verified primary / empirical | **4 / 4** | Zero unverified secondary claims; all `60 -> 0` off-key counts, `-11.2 / -33.9 dB` `:14/:30` drops, `PAT-024` v1 vs v2 discrimination, and `+10.8 -> +5.8 dB` mix measurements reproduced directly on Robot rig. |
| refuted / retired | **0** | Over-broad alveolar `t`/`d` `<SP>` trigger and `-ing` two-token split falsified empirically by blind ear audit and scheduled for Sprint 36 tightening. |
