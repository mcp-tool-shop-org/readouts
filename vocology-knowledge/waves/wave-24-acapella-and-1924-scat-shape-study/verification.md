# Wave 24 — primary-source, archival-audio & real-boundary CLI verification

**Runner:** Direct verification against merged `dogfood-lab/dogfood-vocals` `main` (`PRs #51-#52`, `c27ae80`, `192` pytest, `15/15` Node CLI, `4/4` green GitHub Actions CI across Node 22/24 & Python 3.11/3.12, extending Gemini Agent's streak to `46` consecutive first-shot PRs), 6 Public-Domain archival FLAC/MP3 recordings (`18.8` minutes total: 1914 Tuskegee Institute Singers, 1916 Fisk University Jubilee Quartet, 1921 The Southern Four, 1924 Cliff Edwards *"Ukulele Ike"* x2, 1924 Marion Harris), `run_acapella_scat_shape_study.py` & `acapella_scat_study_summary.json` (`task-46635.log`), real-boundary `dogfood-vocals scat-scan` CLI runs (`task-46645.log`), 19-for-19 breath-swoosh forensic match & official Director `PASS` (`task-46548.log`, `task-46556.log`, `crit_eee287e4cc8a`, `crit_f8f3cc29bb77`), and live SQLite FTS5 `<workspace>/rnd-local/bridge/patterns.db` (`65` patterns: `31 PROVEN`, `6 FALSIFIED`, `28 CANDIDATE`; `21` critiques across `9` unique songs). Run 2026-12-19.

## Result

| bucket | count | notes |
|---|---|---|
| existence resolved | **3 / 3** | Every finding maps directly to merged GitHub PRs (`#51`–`#52`), 6 downloadable Public-Domain Internet Archive / LOC Jukebox recordings, live WAV/YIN/Whisper telemetry, and SQLite `patterns.db` records. |
| verified primary / empirical | **3 / 3** | Zero unverified secondary claims; all 6-recording swing ratios (`1.614x` / `1.714x`), staccato pocket release ratios (`84.9%` / `91.6%–94.0%`), blue-note scoop & fall-off distributions (`+65.7..+75.1c` / `-148.4..-175.0c`), catch-breaths (`0.16–0.19 s`), and 19/19 breath-swoosh timestamps reproduced directly on Robot rig. |
| refuted / retired | **0** | `PAT-034` falsified in `catalog/patterns.json` (`PR #51`) and superseded by `PROVEN` laws `PAT-035`, `PAT-036`, and `PAT-038`–`PAT-041`. |
