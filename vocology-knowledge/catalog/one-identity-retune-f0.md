# One identity, retune F0 — never 14 people
_auto-created from wave lane_ · wave 27 · 2026-12-19 · [‹ catalog index](README.md)

2 findings · 2 verified (abstract-supported accept).

| Finding | Authors · year | Claim | ✓ |
|---------|----------------|-------|---|
| Empirical Falsification of Waveform Pitch-Shifters (ffmpeg rubberband) vs Pitch-Locked Vocal Key Selection (Dm9/Fm9) | Local RTX 5090 Empirical Study (Practice Runs 10 & 10B) · 2026 | In Practice Run 10, applying ffmpeg rubberband (formant=preserved, pitchq=consistency) to trim scalar phrase-body pitch bias (+23 to +110 c) failed 3-for-3 blind to the exact second: the Director flagged metallic vocals starting at 6.70 s (the exact boundary between untouched spoken intro and rubberband-shifted singing) on both celeste-10-A and solomon-10-A, and 'martian entire song' on double-shifted solomon-10-B (PQ 8.12 -> 6.02), while untouched celeste-10-B passed 3-for-3. Removing all pitch-shifters and raising Solomon +2 st from Cm9 (MIDI 48-63) into Dm9 (MIDI 50-65, D3-F4) with K=7 pure seed selection produced a 4-for-4 blind PASS in Practice Run 10B. | ✓ |
| XiaoiceSing | Lu et al. · 2020 | XiaoiceSing residual F0 and DiffSinger MIDI-B condition one model on lyrics+MIDI. | ✓ |

## Detail

### Empirical Falsification of Waveform Pitch-Shifters (ffmpeg rubberband) vs Pitch-Locked Vocal Key Selection (Dm9/Fm9) · `load-bearing`
**In Practice Run 10, applying ffmpeg rubberband (formant=preserved, pitchq=consistency) to trim scalar phrase-body pitch bias (+23 to +110 c) failed 3-for-3 blind to the exact second: the Director flagged metallic vocals starting at 6.70 s (the exact boundary between untouched spoken intro and rubberband-shifted singing) on both celeste-10-A and solomon-10-A, and 'martian entire song' on double-shifted solomon-10-B (PQ 8.12 -> 6.02), while untouched celeste-10-B passed 3-for-3. Removing all pitch-shifters and raising Solomon +2 st from Cm9 (MIDI 48-63) into Dm9 (MIDI 50-65, D3-F4) with K=7 pure seed selection produced a 4-for-4 blind PASS in Practice Run 10B.**
- **Implication:** Ban all waveform pitch-shifters (rubberband, PSOLA, phase vocoders) on both voice prompts and SemBridge vocal stems. Solve deep-male flat pull structurally by scoring male baritones in Dm9 (MIDI 50-65) and female altos in Fm9 (MIDI 53-68) with best-of-K=7 pure seed selection.
- **Identifier:** `rnd:2026-12-16-rubberband-falsification`
- **Verify:** Verified 2026-12-16 against primary upstream record (rnd:2026-12-16-rubberband-falsification) and local blind RTX 5090 receipts; see waves/wave-17-sembridge-voicedesign-empirical-validation/verification.md.
- **Sources:** [Empirical Falsification of Waveform Pitch-Shifters (ffmpeg rubberband) vs Pitch-Locked Vocal Key Selection (Dm9/Fm9)](https://github.com/ASLP-lab/SemBridge)

### XiaoiceSing · `load-bearing`
**XiaoiceSing residual F0 and DiffSinger MIDI-B condition one model on lyrics+MIDI.**
- **Implication:** score F0 is a residual around one singer, not a new TTS per note.
- **Identifier:** `arXiv:2006.06261`
- **Verify:** arXiv:2006.06261 abstract: 'we add a residual connection in F0 prediction' plus score note pitch/length inputs. DiffSinger MIDI-B confirmed in the official repo changelog (Mar.2 2022) and its Lyric+MIDI->Mel recipe.
- **Sources:** [XiaoiceSing](https://arxiv.org/abs/2006.06261)

