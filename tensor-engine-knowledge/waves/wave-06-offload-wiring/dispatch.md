# Wave 6 — Wire offload into real workflows — verifier panel -> roleos verify-citations, study-swarm preread compress, ollama-intern companion

- **Date:** 2026-06-03
- **Domain scope:** llm-serving (verifier + token-economy wiring)
- **Mode:** Hands-on session (no dispatch swarm); canonical `research-raw.json` exported from `engines.db`.

## Verifier Note

HANDS-ON + MEASURED on the live RTX 5090 / llama-swap :9090. The 0-false-confirm PANEL property was RE-PROVEN on a REAL 16-case arXiv citation set (not the rig's own measurements): mistral-nemo-12b solo false-confirmed a refuted claim (inverting arXiv:2404.13076's finding), the 3-seat conservative-majority panel held it at 'insufficient' (0 panel false-confirms). role-os wiring covered by 1196 passing tests; live end-to-end confirmed through role-os's own module against llama-swap.

## Notes

Closes the wave-5 #156 'NEXT' (wire the panel into roleos verify-citations). offload now SAVES Claude tokens in real pipelines, not on disk. Recipes #162-164.
