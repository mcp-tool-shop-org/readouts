# Wave 17 — Empirical Validation of SemBridge 44.1 kHz + Apache-2.0 Voice Design + VocalMelodyComposer v2

**Date:** 2026-12-16
**Trigger:** Six blind RTX 5090 listening rounds (`Practice Runs 9, 9B, 9C, 10, 10B`, and Bonus Cast; `17` blind Director ear evaluations) validating the Wave 16 architecture end-to-end and retiring failed workarounds before shipping full-length vocal songs.
**Scope:** Four lanes (`8` verified empirical and primary-source findings, `8 / 8` verified against live upstream repositories and local experimental receipts):

1. **Commercial-Safe Local Voice Design Casting (`svs-vs-song-generator`, `singing-datasets`):**
   - Verified `Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign` (`arXiv:2601.15621`, `Apache-2.0`), `openbmb/VoxCPM2` (`arXiv:2509.24650`, `2B`, `48 kHz`, `Apache-2.0`), `maya-research/maya1` (`3B`, `Apache-2.0` + `hubertsiuzdak/snac` `MIT`), and `NVIDIA Hi-Fi TTS` (`OpenSLR 109`, `CC BY 4.0`, `44.1 kHz`).
   - Proved `vocadito` consumer-mic roll-off (`-59` to `-69 dB` above `10 kHz`) transfers directly into `SemBridge` (`-75.2 dB`), whereas `Qwen3-TTS-1.7B-VoiceDesign` dry studio speech prompts outperformed `VoxCPM2` `2-for-2` inside `SemBridge` (`MixPQ 7.86 vs 6.16`, `NARPA 87.8% vs 56.4%`, `Air -21.6 vs -28.2 dB`) and unlocked two blind-PASS American Jazz elder baritones (`06_qwen3_gravel_sage` `2-for-2` blind winner; `10_qwen3_harlem_baritone_sage` blind `PASS`).
2. **Empirical Falsifications of SVS Workarounds (`expressive-control`, `one-identity-retune-f0`):**
   - Two-stage `prompt_task="svs"` self-bootstrapping failed `2-for-2` blind ("robotic enunciation", `PER 0.0% -> 6.7–7.3%`).
   - Sub-patch (`75–100 ms`, `< 1` `80 ms` patch) `note_type=3` scoop splits degraded `SemBridge` pitch and diction (`NARPA 92.8% -> 59.5%`, `GPE 5.0% -> 35.4%`, `PER 0.0% -> 7.8%`).
   - `ffmpeg rubberband` (`formant=preserved, pitchq=consistency`) waveform pitch-shifting failed `3-for-3` blind to the exact second (`6.70 s` metallic boundary; `PQ 8.12 -> 6.02` when double-applied). Pure unshifted `SemBridge` waveforms in pitch-locked keys (`Dm9` `MIDI 50–65` male / `Fm9` `MIDI 53–68` female) with `K=7` pure seed selection solved pitch lock with zero metallic artifacts.
3. **`VocalMelodyComposer v2` Blind Proof (`musical-vs-speech-prosody`):**
   - Bimodal jazz-soul phrasing (`0.250–0.325 s` pickups -> `1.000–1.850 s` anchors, `CV = 0.634`, `7.4×` contrast), Meyer-Huron `+7/+8 st` Chorus hooks, full-octave Verse-to-Chorus bloom, upgraded Gospel-Jazz harmony (`V7#5b9`, Dorian `IV13`, `bVImaj9`), and sustained-only `note_type=3 >= 0.425 s` beat our `3-for-3` `v1` Champion blind (`celeste_10b_v2_pure_fm9` all-time studio highs: `MixPQ = 8.028`, `MixCE = 7.634`, `PQ Δ = +1.201`).
4. **Calibrated Ear-Protection Gate Hierarchy (`singing-assessment`):**
   - Proved `SingMOS-Pro` and unwarped wall-clock `RPA` invert human preference `3-for-3` on monotone takes, whereas `Audiobox MixPQ`, `PQ Cohesion Δ = MixPQ - InstPQ`, Sakoe-Chiba DTW `NARPA@50c`, and `IntervalCorr r` predicted every blind Director winner (`3-for-3` pairs in Practice Run 10B + Bonus Cast) with archetype-aware `SustainedStd_c` (`25–58c` smooth alto / `35–90c` gravelly blues elder).
