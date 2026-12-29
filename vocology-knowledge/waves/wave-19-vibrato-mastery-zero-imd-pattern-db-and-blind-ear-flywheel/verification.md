# Wave 19 — primary-source, white-box & matched-ear verification

**Dispatch:** [`dispatch.md`](dispatch.md)
**Runner:** Direct verification against merged `dogfood-lab/dogfood-vocals` `main` (`65eb587`, PRs `#4`–`#25`, `4/4` green GitHub Actions CI across Node 22/24 & Python 3.11/3.12), `v44_blind_audits.json`, `v45_summary.json`, live SQLite FTS5 `<workspace>/rnd-local/bridge/patterns.db` critique records (`crit_c6c53e0cba26`, `crit_a026df0d30fa`, `crit_594490c2481c`), Google AI Studio blind session `1fv_zfWD_eNtwuuDFQOG0HDUUgMRDE7qv`, and Director ground-truth audition. Run 2026-12-18.

## Result

| bucket | count | notes |
|---|---|---|
| existence resolved | **6 / 6** | Every finding maps directly to merged GitHub PRs, live SQLite records, JSON metrics, and blind AI Studio + Director audit transcripts. |
| verified primary / empirical | **6 / 6** | Zero unverified secondary claims; all numerical scores and line-level code root causes reproduced directly on Robot rig. |
| refuted / retired | **0** | Falsified anti-patterns (`PAT-003`, `PAT-004`, `PAT-009`, `PAT-010`, `PAT-013`) explicitly tagged as falsified constraints. |
