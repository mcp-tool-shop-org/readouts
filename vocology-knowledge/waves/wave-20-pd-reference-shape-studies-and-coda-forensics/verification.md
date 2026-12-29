# Wave 20 — primary-source, white-box & matched-ear verification

**Dispatch:** [`dispatch.md`](dispatch.md)
**Runner:** Direct verification against merged `dogfood-lab/dogfood-vocals` `main` (`8287102` + `PR #33`, `4/4` green GitHub Actions CI across Node 22/24 & Python 3.11/3.12), 9 downloaded Public Domain / CC BY-SA vocal recordings (`REF-001`, `REF-004`, `REF-006`) and their `comparison_report.md` outputs, `v46_summary.json`, live SQLite FTS5 `<workspace>/rnd-local/bridge/patterns.db` (`31` patterns, critiques `crit_2266dc3b021e`, `crit_de49a5f29f78`), Google AI Studio blind session `1B6uw6yxKt4K1h0SDNGRYd9hYqPuveXpp`, and Director ground-truth audition of *"Porch Light Still On"* v1/v2. Run 2026-12-18.

## Result

| bucket | count | notes |
|---|---|---|
| existence resolved | **4 / 4** | Every finding maps directly to merged GitHub PRs (`#28`–`#33`), live Public Domain audio studies, SQLite records, JSON metrics, and blind AI Studio + Director audits. |
| verified primary / empirical | **4 / 4** | Zero unverified secondary claims; all numerical scores, consensus curves, and line-level code fixes reproduced directly on Robot rig. |
| refuted / retired | **0** | Sub-patch `55 ms` micro-rests and `-43 dB` tail trims superseded by measured `>= 130 ms` and `-54 dB + 260 ms` thresholds. |
