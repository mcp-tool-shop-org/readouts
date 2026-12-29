# Comfy Cloud audio-to-audio (what actually takes a wav)
_auto-created from wave lane_ · wave 27 · 2026-12-19 · [‹ catalog index](README.md)

1 findings · 1 verified (abstract-supported accept).

| Finding | Authors · year | Claim | ✓ |
|---------|----------------|-------|---|
| ElevenLabsSpeechToSpeech | Comfy-Org · 2026 | ElevenLabsSpeechToSpeech keeps words and emotion; knobs are speed/stability, not pitch_rate. | ✓ |

## Detail

### ElevenLabsSpeechToSpeech · `load-bearing`
**ElevenLabsSpeechToSpeech keeps words and emotion; knobs are speed/stability, not pitch_rate.**
- **Implication:** this is the Cloud node that transforms the Kokoro file without minting new text.
- **Identifier:** `Comfy ElevenLabsSpeechToSpeech`
- **Verify:** Live Comfy Cloud catalog (get_node): desc 'preserving the original content and emotion'; full input spec is stability, model.speed, similarity_boost, style, seed, output_format, noise-removal. No pitch field. AUDIO in/out.
- **Sources:** [ElevenLabsSpeechToSpeech](https://docs.comfy.org/built-in-nodes/ElevenLabsSpeechToSpeech)

