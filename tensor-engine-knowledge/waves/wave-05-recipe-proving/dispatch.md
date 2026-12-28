# Wave 5 — Recipe-proving II (hands-on) - native-Win llama.cpp->llama-swap serving, SageAttention 2.2.x, Unsloth LLM-LoRA on the RTX 5090

- **Date:** 2026-06-03
- **Domain scope:** llm-serving, attention-kernels/diffusion, training
- **Mode:** Hands-on session (no dispatch swarm); canonical `research-raw.json` exported from `engines.db`.

## Verifier Note

HANDS-ON MEASURED on the live RTX 5090 (llama-bench pp/tg, llama-swap OpenAI-proxy timings, nvidia-smi telemetry) - direct measurement IS the verifier. The one researched claim (the official prebuilt CUDA-12 llama.cpp ships working sm_120 MMQ) was empirically confirmed: pp512=7251 t/s = 7.3x the cuBLAS-fallback level.

## Notes

Continues the recipe-proving pass begun under wave 4 (#147-151).
