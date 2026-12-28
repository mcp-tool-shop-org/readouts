# readouts — tensor-engine-knowledge

> Verified knowledge base of the ENGINES that run & train AI models locally on the RTX 5090 (Blackwell / sm_120 / Windows) rig.
>
> **124 engines · 124 verified · 417 sources · 21 waves · generated 2026-12-28.**  
> Decisive axis: native-Windows Blackwell survivability + commercial license (a LoRA/app inherits its engine's license).

## Domains

| Domain | Engines | Verified | Top pick | License | Readout |
|---|--:|--:|---|---|---|
| LLM inference engines | 15 | 15/15 | llama.cpp (+ GGUF ecosystem) | commercial | [`readout-llm-inference.html`](readout-llm-inference.html) |
| Serving, batching & routing | 12 | 12/12 | llama.cpp server (llama-server) | commercial | [`readout-llm-serving.html`](readout-llm-serving.html) |
| Structured output & constrained decoding | 8 | 8/8 | Instructor | commercial | [`readout-structured-output.html`](readout-structured-output.html) |
| Quantization frameworks & formats | 11 | 11/11 | llama.cpp (GGUF + llama-quantize, k-quants / i-quants / imatrix) | commercial | [`readout-quantization.html`](readout-quantization.html) |
| Attention backends & GPU kernels | 11 | 11/11 | cuDNN Fused Attention (SDPA backend) | commercial | [`readout-attention-kernels.html`](readout-attention-kernels.html) |
| Training & fine-tuning engines | 18 | 18/18 | Hugging Face TRL + PEFT | commercial | [`readout-training.html`](readout-training.html) |
| Speech engines (ASR / TTS runtimes) | 11 | 11/11 | Chatterbox TTS (Resemble AI) | commercial | [`readout-speech-engines.html`](readout-speech-engines.html) |
| Diffusion inference engines | 14 | 14/14 | ComfyUI | conditional | [`readout-diffusion-engines.html`](readout-diffusion-engines.html) |
| Foundational runtimes & compilers | 12 | 12/12 | CUDA Toolkit + cuDNN + cuBLAS (the substrate) | conditional | [`readout-runtime-foundations.html`](readout-runtime-foundations.html) |
| Profiling, benchmarking & observability | 12 | 12/12 | Arize Phoenix | conditional | [`readout-profiling-bench.html`](readout-profiling-bench.html) |

## Install-first shortlist (recommended, by KB download priority)

1. **Arize Phoenix** (Profiling, benchmarking & observability) — conditional
2. **Chatterbox TTS (Resemble AI)** (Speech engines (ASR / TTS runtimes)) — commercial
3. **ComfyUI** (Diffusion inference engines) — conditional
4. **CUDA Toolkit + cuDNN + cuBLAS (the substrate)** (Foundational runtimes & compilers) — conditional
5. **cuDNN Fused Attention (SDPA backend)** (Attention backends & GPU kernels) — commercial
6. **faster-whisper (CTranslate2)** (Speech engines (ASR / TTS runtimes)) — commercial
7. **FlexAttention (PyTorch)** (Attention backends & GPU kernels) — commercial
8. **ggml / llama.cpp** (Foundational runtimes & compilers) — commercial
9. **Hugging Face TRL + PEFT** (Training & fine-tuning engines) — commercial
10. **Instructor** (Structured output & constrained decoding) — commercial
11. **InvokeAI** (Diffusion inference engines) — commercial
12. **llama-bench (llama.cpp)** (Profiling, benchmarking & observability) — commercial
13. **llama.cpp (+ GGUF ecosystem)** (LLM inference engines) — commercial
14. **llama.cpp (GGUF + llama-quantize, k-quants / i-quants / imatrix)** (Quantization frameworks & formats) — commercial
15. **llama.cpp GBNF grammars + JSON-schema** (Structured output & constrained decoding) — commercial
16. **llama.cpp server (llama-server)** (Serving, batching & routing) — commercial
17. **LM Studio engine (llama.cpp + MLX backends)** (LLM inference engines) — conditional
18. **ms-swift (ModelScope Swift)** (Training & fine-tuning engines) — commercial

## Go deeper

- **Per-domain readout:** `readout-<slug>.html` — filterable table + sources + verify trail
- **Wave dispatches** (research log): `waves.md` / `waves.html`
- **Verification receipt** (trust trail): `verification.md` / `verification.html`
- **Query the DB:** `engines.db (views v_recommended, v_best_for; FTS engines_fts)`
- **Resolve via loadout:** `ai-loadout resolve --project ./tensor-engine-knowledge`
- **Programmatic map:** `index.json`

## Provenance

Every fact carries a **wave id** and a **verified** flag; sources are retrieval-checked by a different-family verifier. 21 waves; 124/124 engines verified.
