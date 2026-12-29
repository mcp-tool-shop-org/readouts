# Wave 16 — citation & live-source verification

**Dispatch:** [`dispatch.md`](dispatch.md)
**Runner:** Live retrieval oracle (GitHub REST API & raw source files, Hugging Face Hub API & raw model cards, arXiv Query API & `arxiv.org/html/2608.07462v3`, Zenodo REST API, Crossref REST API, and local `<workspace>/SoulX-Singer` code inspection) + cross-model architectural review with Gemini 4 Carbon (`https://aistudio.google.com/prompts/1D7DIw4QbhYZSEN9rtwEMIgr5Fdqb4V-g`). Run 2026-12-15.
**Verifier maturity — stated plainly:** Every finding was checked against primary upstream artifacts by a live retrieval oracle (existence, exact SPDX/license terms, table figures, source code constants, and DOIs). All synthetic/simulated figures from earlier secondary prose were stripped and excluded; only directly observed upstream values enter `research-raw.json`.

## Result

| bucket | count | notes |
|---|---|---|
| existence resolved | **18 / 18** | Every arXiv ID, GitHub repo, HF model, Zenodo record, and Crossref DOI resolved live |
| fabricated | **0** | — |
| confirmed on primary source | **18 / 18** | Exact tables, code lines, license headers, and bibliographic records verified |
| corrections caught vs secondary prose | **5** | `Cantoría` is `cc-by-nc-4.0` (not `CC BY 4.0`); `openvpi/vocoders` repo is `AGPL-3.0`; `YingMusic-Singer-Plus` bundles Stability AI Community License VAE; `Saitou, Unoki & Akagi` journal year is `2005` (`10.1016/j.specom.2005.01.010`); `SemBridge` core uses `max_new_patches`/`min_new_patches` (not `length_control="from_score"`). |

## Key Live Source Receipts (2026-12-15)

- **ASLP-lab/SemBridge:** GitHub `Apache-2.0` (`112` stars, pushed `2026-12-02`), HF `ASLP-lab/SemBridge` ungated `apache-2.0` (`16` files incl. `model.safetensors`, `unified_audiovae.safetensors`). `arxiv.org/html/2608.07462v3` Table 4 (`GMO-SVS` EN: `WER 14.77%`, `SIM 0.926`, `FFE 25.89%`, `SingMOS 4.444`, `Sheet 3.994` vs SoulX-Singer `14.90%`, `0.926`, `16.40%`, `4.303`, `3.705`) & Table S8 (`SoulX-Singer-Eval` EN: `WER 9.50%`, `SIM 0.914`, `SingMOS 4.456`, `Sheet 4.088` vs SoulX-Singer `12.90%`, `0.914`, `4.255`, `3.690`). `docs/INFERENCE.md` confirms `prompt_task="speech"` for SVS, `task="unified"`, `44.1 kHz` BigVGAN-Large (no custom CUDA kernels, no GLM-4-Voice at inference), and `LICENSE` warns `examples/` audio retains original corpus rights.
- **SoulX-Singer local code:** `<workspace>/SoulX-Singer/soulxsinger/models/soulxsinger.py:64-108` & `soulxsinger_svc.py:37-79` confirm `f0_coarse = (f0_cents / 20) + 1; torch.round(f0_coarse).long()` (`361` discrete bins).
- **OpenVPI / BigVGAN-v2 / YingMusic-Singer-Plus / CHiAKi:** GitHub `openvpi/DiffSinger` (`Apache-2.0`), `openvpi/vocoders` (`AGPL-3.0`), HF `nvidia/bigvgan_v2_44khz_128band_512x` (`mit`, ungated, `31` files), HF `ASLP-lab/YingMusic-Singer-Plus` (`cc-by-4.0` card but `README.md` binds `stable_audio_2_0_vae_20hz_official.ckpt` to `LICENSE-STABILITY`), HF `chiakic/chiaki-diffsinger` (`v1.8.1`, `2026-12-10`) & `chiaki.ch/en/character/chiaki#chiaki-terms`.
- **Zenodo REST API:** `5578807` (`vocadito`, `cc-by-4.0`), `5878677` (`Cantoría Dataset`, `cc-by-nc-4.0`), `4916302` (`CSD`, `cc-by-nc-sa-4.0`), `10265401` (`SingStyle111`, `cc-by-4.0` metadata header, quarantined pending consent review).
- **Neural SQA `16 kHz` confirmation:** `South-Twilight/SingMOS` (`MIT`, `arXiv:2510.01812v4`, `7,981` clips / `41` models / `12` datasets; README: *"All models were trained at a 16 kHz sampling rate"*), `unilight/sheet` (`MIT`, `arXiv:2411.03715` / `10.21437/interspeech.2025-1977`), `facebookresearch/audiobox-aesthetics` (`CC-BY-4.0`, `arXiv:2502.05139v1`; `infer.py`: `sample_rate: int = 16000 # const`), `CyberAgentAILab/aesca` (`Apache-2.0`, `arXiv:2512.05592`), `arXiv:2411.11123v3` (`PS-SQA`).
- **Crossref REST API primary DOIs resolved:** `10.1121/1.3160296` (Titze & Worley 2009), `10.1121/1.411872` (Hillenbrand et al. 1995), `10.1044/jshr.2801.104` (Watson & Hixon 1985), `10.3109/14015439709075316` & `10.1016/s0892-1997(99)80008-3` (Thomasson & Sundberg 1997/1999), `10.1515/9783110809411.77` (Fant 1997), `10.1121/1.2697522` (Iseli, Shue & Alwan 2007), `10.1016/0749-596x(92)90027-u` (Palmer & Kelly 1992), `10.1017/S0261143000008710` & `10.1146/annurev-linguistics-031220-121126` (Temperley 1999/2022), `10.1017/s1360674322000156` (Ryan 2022), `10.2307/40285901` (von Hippel & Huron 2000), `10.1016/j.specom.2005.01.010` (Saitou, Unoki & Akagi 2005), `10.1121/1.3021306` (Hanson 2009), `10.1044/2020_ajslp-20-00001` (Murton, Hillman & Mehta 2020).
