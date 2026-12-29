# Timing is a contract; Comfy fills the window
_auto-created from wave lane_ · wave 27 · 2026-12-19 · [‹ catalog index](README.md)

7 findings · 7 verified (abstract-supported accept).

| Finding | Authors · year | Claim | ✓ |
|---------|----------------|-------|---|
| ACE-Step | Gong et al. · 2025 | ACE-Step's audio_duration sizes a latent canvas - literally frame_length = int(duration * 44100 / 512 / 8), used as the last dimension of the (bsz, 8, 16, frame_length) latent - and it is not note MIDI: the model generates audio latents by diffusion and 'midi' appears nowhere in the repository. Correction: BPM is NOT an ACE-Step parameter at all (zero occurrences repo-wide); tempo can only ride along as free text inside the tag prompt, so it exerts no structural timing control. Gong et al., arXiv:2506.00045, 28 May 2025. | ✓ |
| ByteDanceSeedAudio | Comfy-Org · 2026 | The ComfyUI ByteDanceSeedAudio node documents per-sentence timestamp stamps of the form [5.5s:8.0s] that control 'when and how long' a quoted line is spoken - i.e. an absolute output timeline. Two limits the original claim missed: (1) stamps work only on model 'seed-audio-1.0-multilingual'; the tooltip states 'seed-audio-1.0: English and Chinese only, no timing control'. (2) 'Writes leading silence' is NOT documented anywhere in the node source or the Comfy docs - treat it as an unverified empirical observation and re-measure before depending on it. Limits: max 2 minutes per run, 3000 characters. | ✓ |
| Exploring Neural Transducers for End-to-End Speech Recognition (CTC vs attention) | Battenberg et al. · 2017 | CTC = hard monotonic latent alignments; attention = soft weighted frames. Holds for why CTC lyrics-to-audio ≠ lyrics-to-MIDI score-lock. Author per Verifier: Battenberg et al. (not Battenberg). | ✓ |
| Hybrid CTC/attention ASR | Watanabe / MERL · 2017 | CTC constrains monotonicity; attention alone is too flexible for speech order — prefer hard note/lyric schedules over free soft attention for practice lock. | ✓ |
| Sinsy | Hono et al. · 2021 | Sinsy time-lag: vowel onset tracks the score; consonants anticipate. | ✓ |
| music21 lyricTimingsFromEvents / MIDI translate | Cuthbert / music21 · 2024 | Music IR keeps lyric meta timestamps separate from Note pitch/time — dual IR clocks; one Lyric tick does not encode melisma across many MIDI notes. | ✓ |
| pretty_midi Lyric container | Raffel / pretty_midi · 2024 | pretty_midi Lyric events are separate from Note objects — dual-clock analog for lyric vs note schedules. | ✓ |

## Detail

### ACE-Step · `load-bearing`
**ACE-Step's audio_duration sizes a latent canvas - literally frame_length = int(duration * 44100 / 512 / 8), used as the last dimension of the (bsz, 8, 16, frame_length) latent - and it is not note MIDI: the model generates audio latents by diffusion and 'midi' appears nowhere in the repository. Correction: BPM is NOT an ACE-Step parameter at all (zero occurrences repo-wide); tempo can only ride along as free text inside the tag prompt, so it exerts no structural timing control. Gong et al., arXiv:2506.00045, 28 May 2025.**
- **Implication:** ACE-Step cannot honor New Britain onsets.
- **Identifier:** `arXiv:2506.00045`
- **Verify:** CORRECTED: ACE-Step's audio_duration sizes a latent canvas - literally frame_length = int(duration * 44100 / 512 / 8), used as the last dimension of the (bsz, 8, 16, frame_length) latent - and it is not note MIDI: the model generates audio latents by diffusion and 'midi' appears nowhere in the repository. Correction: BPM is NOT an ACE-Step parameter at all (zero occurrences repo-wide); tempo can only ride along as free text inside the tag prompt, so it exerts no structural timing control. Gong et al., arXiv:2506.00045, 28 May 2025. · Pipeline code: frame_length = int(duration * 44100 / 512 / 8), then shape=(bsz,8,16,frame_length) - duration literally sizes the latent. But GitHub code search over the whole repo returns 0 hits for 'bpm' and 0 for 'midi'.
- **Sources:** [ACE-Step](https://arxiv.org/abs/2506.00045)

### ByteDanceSeedAudio · `load-bearing`
**The ComfyUI ByteDanceSeedAudio node documents per-sentence timestamp stamps of the form [5.5s:8.0s] that control 'when and how long' a quoted line is spoken - i.e. an absolute output timeline. Two limits the original claim missed: (1) stamps work only on model 'seed-audio-1.0-multilingual'; the tooltip states 'seed-audio-1.0: English and Chinese only, no timing control'. (2) 'Writes leading silence' is NOT documented anywhere in the node source or the Comfy docs - treat it as an unverified empirical observation and re-measure before depending on it. Limits: max 2 minutes per run, 3000 characters.**
- **Implication:** jam-sessions startSec/durationSec emit those stamps; Python is the clock.
- **Identifier:** `Comfy ByteDanceSeedAudio`
- **Verify:** CORRECTED: The ComfyUI ByteDanceSeedAudio node documents per-sentence timestamp stamps of the form [5.5s:8.0s] that control 'when and how long' a quoted line is spoken - i.e. an absolute output timeline. Two limits the original claim missed: (1) stamps work only on model 'seed-audio-1.0-multilingual'; the tooltip states 'seed-audio-1.0: English and Chinese only, no timing control'. (2) 'Writes leading silence' is NOT documented anywhere in the node source or the Comfy docs - treat it as an unverified empirical observation and re-measure before depending on it. Limits: max 2 minutes per run, 3000 characters. · Node source read. Tooltip verbatim: a line 'can start with a timestamp range that controls when and how long it is spoken, e.g. [5.5s:8.0s]'. Stamps are multilingual-model-only; leading silence is undocumented.
- **Sources:** [ByteDanceSeedAudio](https://docs.comfy.org/built-in-nodes/ByteDanceSeedAudio)

### Exploring Neural Transducers for End-to-End Speech Recognition (CTC vs attention) · `load-bearing`
**CTC = hard monotonic latent alignments; attention = soft weighted frames. Holds for why CTC lyrics-to-audio ≠ lyrics-to-MIDI score-lock. Author per Verifier: Battenberg et al. (not Battenberg).**
- **Implication:** CTC vs attention analog hold-with-limit.
- **Identifier:** `arXiv:1707.07413`
- **Verify:** Full text verbatim: CTC models 'marginalize over all possible hard alignments while the attention mechanism models a soft alignment between each output step and every input step'. Battenberg+10, 2017. Speech (Hub5'00).
- **Sources:** [Exploring Neural Transducers for End-to-End Speech Recognition (CTC vs attention)](https://arxiv.org/abs/1707.07413)

### Hybrid CTC/attention ASR · `load-bearing`
**CTC constrains monotonicity; attention alone is too flexible for speech order — prefer hard note/lyric schedules over free soft attention for practice lock.**
- **Implication:** Hybrid CTC constraint hold-with-limit.
- **Identifier:** `merl:TR2017-190`
- **Verify:** TR2017-190 PDF verbatim: 'This basic temporal attention mechanism is too flexible in the sense that it allows extremely nonsequential alignments'; 'CTC permits the efficient computation of a strictly monotonic alignment'.
- **Sources:** [Hybrid CTC/attention ASR](https://www.merl.com/publications/docs/TR2017-190.pdf)

### Sinsy · `load-bearing`
**Sinsy time-lag: vowel onset tracks the score; consonants anticipate.**
- **Implication:** stamps should target vowel windows, not letter onsets.
- **Identifier:** `arXiv:2108.02776`
- **Verify:** Sinsy Sec III-C time-lag model, verbatim: 'humans generally tend to begin to utter consonants earlier than the absolute musical note onset timing'; it uses 'the first vowel or silence for rests' as the reference phoneme.
- **Sources:** [Sinsy](https://arxiv.org/abs/2108.02776)

### music21 lyricTimingsFromEvents / MIDI translate · `load-bearing`
**Music IR keeps lyric meta timestamps separate from Note pitch/time — dual IR clocks; one Lyric tick does not encode melisma across many MIDI notes.**
- **Implication:** Lyric IR ≠ note IR hold-with-limit.
- **Identifier:** `music21:midiTranslate`
- **Verify:** Source read: lyricTimingsFromEvents(...) -> dict[int, str] reads only MetaEvents.LYRIC; 'If more than one lyric is found at a given tick time, the last one found is stored' - one tick, one string, so melisma cannot be encoded.
- **Sources:** [music21 lyricTimingsFromEvents / MIDI translate](https://music21.org/music21docs/moduleReference/moduleMidiTranslate.html)

### pretty_midi Lyric container · `load-bearing`
**pretty_midi Lyric events are separate from Note objects — dual-clock analog for lyric vs note schedules.**
- **Implication:** pretty_midi lyric container hold-with-limit.
- **Identifier:** `pretty_midi:Lyric`
- **Verify:** Source read: class Lyric holds only (text, time), distinct from Note (velocity, pitch, start, end), and lyrics live on the top-level PrettyMIDI.lyrics list rather than on Instrument. Dual-clock analog holds.
- **Sources:** [pretty_midi Lyric container](https://craffel.github.io/pretty-midi/containers.html)

