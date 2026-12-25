# Wave 27 — bebop/scat hold, PAT-044..046 & dogfood-vocals v0.3.0 real-boundary verification

**Runner:** Direct verification against Director producer hold critique `crit_339be27283f2` in SQLite `patterns.db` (`70` patterns, `27` critiques across `13` songs), per-stem `> 900 Hz` transient spike forensics (`task-47185.log`: `212` spikes on `piano_L` vs `0` on `bass_L`), isolated unpacked npm tarball proof (`task-47250.log`: `@dogfood-lab/dogfood-vocals@0.3.0`, `46` patterns, `8` studies, `27/27` shipcheck `100%`), and merged `dogfood-lab/dogfood-vocals#57` (`v0.3.0`, `205` pytest, `16/16` Node CLI). Run 2026-12-19.

## Result

| bucket | count | notes |
|---|---|---|
| existence resolved | **2 / 2** | Mapped directly to merged `dogfood-vocals#57` (`v0.3.0`), `task-47185.log`, `task-47250.log`, and `crit_339be27283f2`. |
| verified primary / empirical | **2 / 2** | `PAT-039 -> FALSIFIED`, `PAT-045` `>= 1.35 s` SFZ release click gate (`atol=1e-12` on short chords), and unpacked `0.3.0` tarball verified on Robot rig. |
| refuted / retired | **0** | Zero unverified claims. |
