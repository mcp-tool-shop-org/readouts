# Motion data licensing doctrine
_How motion-capture DATA licensing actually works for shipping a commercial game: royalty-free vs no-raw-redistribution vs research-only; whether you may train a model on it; Mixamo must-incorporate; the AMASS-NC downstream-poison trap._ · wave 23 · 2026-12-26 · [‹ catalog index](README.md)

12 recipes · 11 recommended · 1 measured-on-rig.

| ↓ | Recipe | Engine | Applies | Evidence | Comm | Rig | Studio | ✓ |
|---|--------|--------|---------|----------|------|-----|--------|---|
| 1 | Pin Google GNM v4.0 (Apache-2.0) Checkpoints by SHA-256 & Preserve Consented-Scan MIA Provenance | custom | both | primary-source-confirmed | ✅ yes | 5 | 5 | · |
| 1 | Portable PIPELINE_STACK.json + Live Environment Drift Exit-4 ANDON Auditor (facet v0.12.3) | python | both | ▣ measured | ✅ yes | 5 | 5 | · |
| 1 | Replace Fail-Open UNSPECIFIED / Substring Model License Guessing With Digest-Bound in-toto + SPDX Evidence Receipts | python | sprites | ▸ reproduced | ✅ yes | 5 | 5 | · |
| 2 | "Royalty-free" ≠ "do anything" — the Mixamo case | n/a | licensing | ▸ reproduced | ⚠ cond | 5 | 5 | ✓ |
| 2 | Academic mocap datasets are non-commercial — AMASS, Human3.6M, HumanAct12 | n/a | licensing | ▸ reproduced | ⛔ no | 5 | 5 | ✓ |
| 2 | Creative Commons license variants — which are shippable in a commercial game | n/a | licensing | ▸ reproduced | ⚠ cond | 5 | 5 | ✓ |
| 2 | Engine marketplace motion grants — incorporated-use only, no raw redistribution | n/a | licensing | ▸ reproduced | ⚠ cond | 5 | 5 | ✓ |
| 2 | The SMPL / SMPL-X body-model poison — research-only even with clean motion data | n/a | licensing | ▸ reproduced | ⛔ no | 5 | 5 | ✓ |
| 2 | The non-commercial training-data poison rule (AMASS / HumanML3D) | n/a | licensing | ▸ reproduced | ⛔ no | 5 | 5 | ✓ |
| 2 | The safe-harbor recipe for shippable motion | n/a | all-motion | ▸ reproduced | ✅ yes | 5 | 5 | ✓ |
| 6 | Data license governs — not the code license | n/a | licensing | · community | ⚠ cond | 5 | 5 | ✓ |
| 99 | Quarantine Public RTMW3D-x (cocktail14 / COCO-WholeBody / H36M) & MotionAGFormer Checkpoints; Isolate GEM-X via Cached Blender Boxes | python | animation | ▸ reproduced | ⛔ no | 0 | 0 | · |

## Detail

### Pin Google GNM v4.0 (Apache-2.0) Checkpoints by SHA-256 & Preserve Consented-Scan MIA Provenance · `recommended` · primary-source-confirmed
**Google GNM v4.0 clears the studio commercial licence firewall under pure Apache-2.0 across both code and ungated .npz weights (unlike non-commercial SMPL-X / FLAME), and was trained on consented internal 3D scans evaluated non-identifying via Membership Inference Attack (MIA) evaluations rather than synthetic data.**
Primary-source licence and provenance audit (ho-20261226-1597e8) of google/GNM and huggingface.co/google/gnm-v4 (gated: false, license: apache-2.0): (1) Licence firewall clearance: Model card states verbatim 'This project and model weights are licensed under the Apache License, Version 2.0', imposing zero commercial, derivative, or output restrictions across code and weights (replacing non-commercial SMPL-X / FLAME dependencies); (2) Pinned v4_0 checkpoint SHA-256 digests: v4_0/gnm_body.npz = 262c7a3ff1a3b28926b3b251324a58c465eace7a8d1950c9da28f41db3556353, v4_0/gnm_head.npz = 89bfb586614cf9baf7afbbe552877d6e96ea9d1877117fb8d01ebca0b0a2fc44, v4_0/gnm_openxr_head.npz = 92b12b276fa9612c529ff58ff68847691ba31ec3551f498f8f7e32a5dc544229; and (3) Provenance correction: README_BODY.md documents that internal 3D scan captures were collected with participant consent and evaluated non-identifying via Membership Inference Attack (MIA) evaluations (correcting loose secondary descriptions of 'synthetic data': training inputs were consented internal 3D scans, while generated meshes are population-level statistical combinations with zero raw scans, textures, per-subject metadata, or telemetry distributed).
- **For the pipeline:** Allowlist google/gnm-v4 under Apache-2.0 in PIPELINE_STACK.json with exact SHA-256 checkpoint pins and cite consented-scan + MIA provenance accurately instead of repeating secondary 'synthetic data' summaries.
- **Engine:** custom · **Applies to:** both · **Base:** gnm-v4 · **Kind:** policy
- **Seed:** deterministic · **Runs:** 1 · **Tuning budget:** $0.00 · **VRAM:** 0
- **Variance:** Direct inspection of huggingface.co/google/gnm-v4 model card, v4_0 tree digests, and README_BODY.md.
- **Validated under:** huggingface.co/google/gnm-v4 & google/GNM (2026-12-26).
- **Output license:** commercial **yes** (license: Apache-2.0) — Pure Apache-2.0 code and weights; ungated download.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| gnm_v4_0_checkpoint_sha256_pins | gnm_body.npz=262c7a3ff1a3b28926b3b251324a58c465eace7a8d1950c9da28f41db3556353; gnm_head.npz=89bfb586614cf9baf7afbbe552877d6e96ea9d1877117fb8d01ebca0b0a2fc44; gnm_openxr_head.npz=92b12b276fa9612c529ff58ff68847691ba31ec3551f498f8f7e32a5dc544229 sha256 | ● | Ungated Apache-2.0 weights at huggingface.co/google/gnm-v4/tree/main/v4_0. |


**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| Compliance review flags inaccurate 'synthetic training data' claims or unpinned remote checkpoints. | Repeating secondary blog/aggregator summaries instead of primary README_BODY.md provenance, or downloading unpinned weights. | Cite consented internal 3D scans + MIA non-identifying evaluation verbatim from README_BODY.md and pin all three v4_0/*.npz SHA-256 digests. | gnm_v4_0_checkpoint_sha256_pins |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| audit | gnm-v4-apache20-and-sha256-provenance-audit | Apache-2.0 across code and weights (gated: false); 3/3 v4_0/*.npz SHA-256 digests pinned; consented-scan + MIA provenance recorded | Permissive SPDX allowlist + exact SHA-256 pins + accurate provenance | ✓ | Primary-source Hugging Face model card and GitHub README_BODY.md audit |

- **Best for:** Adopt a commercially permissible Apache-2.0 parametric body model with pinned SHA-256 weights and accurate data provenance (production, fit 5)
- **Verify:** Primary-source R&D scout ho-20261226-1597e8 against huggingface.co/google/gnm-v4 and README_BODY.md. [no external verdict — not checked]
- **Sources:** [huggingface.co/google/gnm-v4 (Apache-2.0 v4_0 checkpoints)](https://huggingface.co/google/gnm-v4) — Hosts ungated Apache-2.0 v4_0/gnm_body.npz, gnm_head.npz, and gnm_openxr_head.npz checkpoints with SHA-256 digests. ; [google/GNM repository (google-gnm 3.0.0)](https://github.com/google/GNM) — Apache-2.0 source repository (requires-python >=3.12, NumPy/JAX/PyTorch/TensorFlow).

### Portable PIPELINE_STACK.json + Live Environment Drift Exit-4 ANDON Auditor (facet v0.12.3) · `recommended` · ▣ measured
**Pinning commercial-clean Hugging Face checkpoints by 64-hex SHA-256 and 40-hex commit revision in a committed PIPELINE_STACK.json audited by tools/pipeline_stack_audit.py --check-env enforces separate code-vs-weights SPDX checks and os_subprocess_only GPL-3.0 isolation with exit-4 ANDON refusal.**
Shipped in mcp-tool-shop-org/facet v0.12.3 (fd7b708, 15-wave dogfood swarm swarm-1798158556-441f, 121 findings fixed, 1,573 total / 1,516 hermetic tests): PIPELINE_STACK.json (schema_version 1.0.0) pins 5 active commercial-clean Hugging Face checkpoints (ZhengPeng7/BiRefNet MIT, microsoft/TRELLIS.2-4B MIT, VAST-AI/UniRig MIT with gpl3-subtree:michelangelo isolated os_subprocess_only, Comfy-Org/Wan_2.2_ComfyUI_Repackaged Apache-2.0, Wan-AI/Wan2.2-TI2V-5B-Diffusers Apache-2.0), quarantines briaai/RMBG-2.0 (CC-BY-NC-4.0) and talmolab/sleap (SLEAP-Modified-BSD3-NonCommercial), tracks 8 research repositories and 6 toolchains (python, blender-lts, open3d, comfyui, uv, node), and codifies FACET-DOGFOOD-01..07. tools/pipeline_stack_audit.py (809 lines; validate_manifest L211, --check-env L725, --strict-env L732) emits structured exit-4 JSON ANDON refusals on license violations or environment drift and runs under CI + Atheris fuzzing selector 5.
- **For the pipeline:** Commit a portable PIPELINE_STACK.json with 64-hex SHA-256 + 40-hex commit pins and run tools/pipeline_stack_audit.py --check-env in CI across every 3D/motion repository so non-commercial models (RMBG-2.0, SLEAP) and GPL-3.0 subtrees cannot silently leak into MIT packages.
- **Engine:** python · **Applies to:** both · **Base:** n/a · **Kind:** workflow
- **Seed:** deterministic · **Runs:** 15 · **Tuning budget:** $0.00 · **VRAM:** 0
- **Variance:** Deterministic JSON schema, SPDX policy, and environment drift audit across 15 dogfood swarm waves.
- **Validated under:** mcp-tool-shop-org/facet v0.12.3 (fd7b708), 1,573 total / 1,516 hermetic tests, Release run 51748610727.
- **Output license:** commercial **yes** (license: MIT) — MIT provenance manifest & auditor enforcing commercial-clean SPDX allowlist and GPL-3.0 os_subprocess_only boundaries.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| gpl_isolation_mode | os_subprocess_only policy | ● | Enforced for UniRig/Michelangelo, TRELLIS.2, GEM-X, and Blender. |
| andon_exit_code | 4 exit-code | ● | Structured JSON refusal emitted by --strict-env or denied SPDX match. |


**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| Hidden non-commercial dependencies (such as briaai/RMBG-2.0 inside TRELLIS.2 pipeline.json) or unpinned toolchain upgrades drift into commercial pipelines. | Unpinned Hugging Face repo IDs and missing code-vs-weights SPDX separation. | Pin 40-hex revisions + 64-hex SHA-256 digests in PIPELINE_STACK.json and enforce tools/pipeline_stack_audit.py --check-env in CI. | gpl_isolation_mode |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | dogfood-swarm-and-hermetic-tests | 15 waves, 121 findings fixed (0 open), 1,573 total / 1,516 hermetic tests passing, live across PyPI/npm/MCP Registry/GitHub Release | 0 open findings + 0 denied SPDX | ✓ | facet v0.12.3 CI + Release 51748610727 |

- **Best for:** Checkpoint SHA-256 and SPDX license drift gate (release-gate, fit 5)
- **Verify:** Primary-source verified in facet v0.12.3 (fd7b708); awaiting external verdict sweep per readouts policy. [no external verdict — not checked]
- **Sources:** [mcp-tool-shop-org/facet v0.12.3 Release](https://github.com/mcp-tool-shop-org/facet/releases/tag/v0.12.3) — Ships portable PIPELINE_STACK.json and tools/pipeline_stack_audit.py --check-env. ; [facet-mcp 0.12.3 on PyPI](https://pypi.org/project/facet-mcp/0.12.3/) — Published Python distribution for facet v0.12.3.

### Replace Fail-Open UNSPECIFIED / Substring Model License Guessing With Digest-Bound in-toto + SPDX Evidence Receipts · `recommended` · ▸ reproduced
**Commercial export gates must resolve digest-bound generation receipts (in-toto Statement v1.0 + SPDX v3.0.1 evidence distinction) rather than defaulting UNSPECIFIED/unknown providers to commercialUseAllowed: true or matching model names by version-insensitive substrings.**
In charter-worlds v1.0.0-rc.1 src/shared/schema.ts (L112-143), isLicenseCommerciallyPermissive() returns true for every license except 'CC-BY-NC-SA-4.0' and 'NOASSERTION' (treating 'UNSPECIFIED' and 'PROPRIETARY' as commercially permissive), and inferAssetLicenseProvenance() defaults unknown or omitted generator/provider IDs to { license: 'UNSPECIFIED', commercialUseAllowed: true } while matching key.includes('lingbot') without distinguishing Apache-2.0 LingBot-World v1 from CC-BY-NC-SA-4.0 LingBot-World v2/Infinity or capturing Tencent Community License EU/UK/KR territorial exclusions on HY-World 1.5/2.0 and NVIDIA Cosmos attribution obligations. Following in-toto Statement v1.0 and SPDX v3.0.1's separation between declared evidence, concluded policy, and known unknowns: bind final asset SHA-256 subjects to exact model/checkpoint revisions and Facet PIPELINE_STACK.json evidence digests; resolve missing or conflicting evidence to unknown (not commercially verified under strict --commercial-only) rather than silently deriving commercialUseAllowed: true; and keep receipts strictly outside simulation identity so provenance updates never alter contentPackHash or stateHash.
- **For the pipeline:** Model exact model+version+checkpoint policy entries (including territorial and attribution obligations), treat missing/unknown provenance as unverified rather than commercially cleared under strict commercial gating, and store in-toto-shaped receipts outside contentPackHash.
- **Engine:** python · **Applies to:** sprites · **Base:** n/a · **Kind:** technique
- **Seed:** deterministic · **Runs:** 1 · **Tuning budget:** $0.00 · **VRAM:** 0
- **Variance:** Direct audit of live charter-worlds 63b2564 src/shared/schema.ts:100-163 cross-checked against in-toto Statement v1.0, SPDX v3.0.1, and Facet v0.12.3 PIPELINE_STACK.json.
- **Validated under:** Live <workspace>/charter-worlds/charter-worlds src/shared/schema.ts:100-163 + in-toto v1.0 & SPDX v3.0.1 specifications.
- **Output license:** commercial **yes** (license: MIT) — Enforces commercial-clean export verification across Apache-2.0, MIT, CC0, CC-BY, CC-BY-NC-SA, NVIDIA Cosmos, and territorially restricted weights.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| unknown_provenance_policy | missing or conflicting evidence -> reviewStatus: 'unreviewed' / unknown (never auto-derived commercialUseAllowed: true under strict commercial gate) policy | ● | Aligns with SPDX v3.0.1 known-unknown semantics and prevents untagged assets from passing --commercial-only. |


**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| An asset generated by a non-commercial or EU/UK/KR-excluded checkpoint without a recognized substring passes --commercial-only export as UNSPECIFIED with commercialUseAllowed: true, or Apache-2.0 LingBot-World v1 is misclassified identically to CC-BY-NC-SA-4.0 LingBot-World v2. | inferAssetLicenseProvenance() falls back to { license: 'UNSPECIFIED', commercialUseAllowed: true } and uses version-insensitive substring matching (key.includes('lingbot')). | Resolve exact versioned model/checkpoint IDs and digest-bound PIPELINE_STACK.json receipts, surface territorial/attribution requirements explicitly, and fail closed on unverified provenance in strict commercial exports. | unknown_provenance_policy |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | commercial-export-provenance-precision-and-hash-invariance | Version-exact policy resolution + 0 perturbation to contentPackHash/stateHash when receipts update | 0 unverified or territorially restricted assets silently cleared as commercialUseAllowed: true | ✓ | Provenance policy matrix (Apache-2.0 v1 vs CC-BY-NC-SA v2, Tencent EU/UK/KR territorial exclusion, unverified/missing receipt) + contentPackHash invariance check |

- **Best for:** Version-exact, digest-bound commercial provenance verification for 3DGS, standee, and anchor exports (production, fit 5)
- **Verify:** Primary-source verified directly against charter-worlds 63b2564 src/shared/schema.ts:100-163, in-toto Statement v1.0, and SPDX v3.0.1; awaiting external verdict sweep per readouts policy. [no external verdict — not checked]
- **Sources:** [charter-worlds/charter-worlds src/shared/schema.ts (L100-163)](https://github.com/charter-worlds/charter-worlds) — Defines isLicenseCommerciallyPermissive() and inferAssetLicenseProvenance() with UNSPECIFIED defaulting to commercialUseAllowed: true and substring matching on provider IDs. ; [in-toto Attestation Framework v1.0 Statement Specification](https://github.com/in-toto/attestation/blob/v1.0/spec/v1.0/statement.md) — Specifies digest-bound subject arrays and versioned predicate types for verifiable artifact generation provenance. ; [SPDX Specification v3.0.1 — Licensing Model](https://spdx.github.io/spdx-spec/v3.0.1/model/Licensing/Licensing/) — Separates declared license evidence from concluded licensing decisions and explicit unknowns (NoAssertion / Unspecified).

### "Royalty-free" ≠ "do anything" — the Mixamo case · `recommended` · ▸ reproduced
**Mixamo animations are royalty-free for use in commercial games when incorporated as rendered output, but the raw FBX/BVH files cannot be redistributed, and bulk-downloading for ML training is explicitly prohibited.**
Adobe's Mixamo service grants a broad royalty-free license for commercial use of character animations inside shipped products — you may sell a game containing Mixamo-driven characters. The license has two hard limits: you cannot distribute the raw animation files as a standalone asset (e.g., as part of an asset pack, template, or to end-users), and you explicitly cannot use the content to train machine-learning models. The phrase 'royalty-free' means no per-unit payment, not that any use is permitted. Studios that want to use Mixamo clips as ML training data — to fine-tune a motion generator or build a retargeting dataset — cannot do so legally.
- **For the pipeline:** Mixamo is safe for in-game character animation (royalty-free commercial incorporation). It is NOT safe as a source of ML training data for motion generation. Do not include Mixamo clips in any training pipeline, even if the output model's code is MIT-licensed.
- **Engine:** n/a · **Applies to:** licensing · **Kind:** principle
- **VRAM:** n/a
- **Output license:** commercial **conditional** (license: Adobe Mixamo Terms of Service / Creative Cloud EULA) — Commercial use allowed only when animations are incorporated into the shipped product. Raw-file redistribution and ML training are prohibited regardless of commercial intent.
- **Fit:** rig 5/5 · studio 5/5

**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| cease-and-desist for using Mixamo BVH files as a motion-generator training corpus | interpreted 'royalty-free commercial use' as permission for any downstream purpose | never use Mixamo files as ML training data; use only for in-game character animation as incorporated output | commercial_use |

- **Best for:** license-audit (-, fit -) ; in-game-animation (-, fit -)
- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed minimax-m3=confirmed] -> confirmed [confirmed by 3 of 3 juror(s) [confirmed]]
- **Sources:** [Mixamo FAQ — Licensing, Royalties, Ownership, EULA and TOS (Adobe Community)](https://community.adobe.com/t5/mixamo-discussions/mixamo-faq-licensing-royalties-ownership-eula-and-tos/td-p/13234775) (Adobe / Mixamo Team, 2023) — Animations may be used in commercial projects; raw file redistribution is prohibited; 'the only research application Mixamo content can't be used in is training machine-learning models.' ; [Mixamo License for Machine Learning Datasets (Adobe Community)](https://community.adobe.com/questions-696/mixamo-license-for-machine-learning-datasets-589715) (Adobe Support, 2022) — Bulk downloading Mixamo content to use for machine learning applications is explicitly not allowed under the license.

### Academic mocap datasets are non-commercial — AMASS, Human3.6M, HumanAct12 · `recommended` · ▸ reproduced
**AMASS, Human3.6M, and HumanAct12 are licensed for non-commercial scientific research only; using them — or any model trained on them — in a commercial game is a license violation.**
The three most widely-used academic motion-capture datasets all carry explicit non-commercial restrictions. AMASS (Max-Planck) prohibits commercial use and explicitly bans training ML models for commercial use. Human3.6M (IMAR Bucharest) limits access to academic institutions and prohibits commercial use. HumanAct12, co-authored with AMASS, inherits the same restriction. These datasets collectively underlie the vast majority of published text-to-motion and motion-diffusion research, making their non-commercial status a pipeline-wide concern, not a narrow edge case.
- **For the pipeline:** Treat any motion dataset that requires an academic-email access request, or that references Max Planck / IMAR licensing, as non-commercial until documented otherwise. Build a whitelist of confirmed-permissive datasets rather than a blacklist.
- **Engine:** n/a · **Applies to:** licensing · **Kind:** principle
- **VRAM:** n/a
- **Output license:** commercial **no** (license: AMASS Non-Commercial License (Max-Planck) / Human3.6M Academic License) — Non-commercial restriction applies to both direct use (training data) and to models whose weights were produced from these datasets.
- **Fit:** rig 5/5 · studio 5/5

**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| shipping a commercial title that used AMASS data in the motion pipeline | assumed academic-paper dataset availability implied permissive licensing | read every dataset's access agreement before incorporating into any pipeline step; require ps-license@tue.mpg.de commercial license for AMASS | commercial_use |

- **Best for:** license-audit (-, fit -) ; dataset-selection (-, fit -)
- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed minimax-m3=confirmed] -> confirmed [confirmed by 3 of 3 juror(s) [confirmed]]
- **Sources:** [AMASS Dataset License — Max-Planck-Gesellschaft](https://amass.is.tue.mpg.de/license.html) (MPI-IS / Max-Planck, 2023) — AMASS grants a non-exclusive, non-transferable right for non-commercial scientific research, education, or artistic projects only; 'this license also prohibits the use of the Dataset to train methods/algorithms/neural networks/etc. for commercial use of any kind.' ; [Human3.6M Dataset — License Overview (Encord summary citing official access terms)](https://encord.com/blog/15-best-free-pose-estimation-datasets/) (Encord / IMAR Bucharest, 2024) — Human3.6M licenses free of charge are limited to academic use only; the dataset may not be rented, leased, lent, sub-licensed, or transferred.

### Creative Commons license variants — which are shippable in a commercial game · `recommended` · ▸ reproduced
**CC0 and CC-BY are shippable in commercial games (with attribution for CC-BY); CC-BY-NC and CC-BY-ND are not — the NC variant explicitly prohibits commercial use and the ND variant blocks the derivatives any retargeting pipeline produces.**
Creative Commons offers a family of licenses with different commercial and derivative-work restrictions. CC0 (public domain dedication) waives all rights worldwide and permits any use including commercial without restriction. CC-BY 4.0 permits commercial use and adaptations, requiring only attribution. CC-BY-NC 4.0 explicitly prohibits use 'primarily intended for commercial advantage or monetary compensation' — a commercial Steam game is unambiguously commercial. CC-BY-ND 4.0 prohibits adapted or transformed works, which means retargeted or processed motion clips are technically derivative works and prohibited. CC-BY-SA requires derivatives to share the same license (copyleft), which is problematic for a shipped game binary. For motion data: only CC0 and CC-BY are safe for a commercial shipping pipeline.
- **For the pipeline:** When evaluating a motion dataset, map its CC variant to the above decision tree before ingesting. Treat CC-BY-NC, CC-BY-NC-SA, and CC-BY-ND as blockers. Treat CC0 and CC-BY as green with attribution tracking. Treat CC-BY-SA as needing legal review before use in shipped binary.
- **Engine:** n/a · **Applies to:** licensing · **Kind:** reference
- **VRAM:** n/a
- **Output license:** commercial **conditional** (license: Creative Commons License Suite (CC0, CC-BY, CC-BY-NC, CC-BY-ND, CC-BY-SA — each a distinct instrument)) — CC0: yes, unrestricted. CC-BY: yes with attribution. CC-BY-NC: no. CC-BY-ND: no (derivatives blocked). CC-BY-SA: requires legal review.
- **Fit:** rig 5/5 · studio 5/5
- **Best for:** license-audit (-, fit -) ; dataset-selection (-, fit -)
- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed minimax-m3=confirmed-with-fixes] -> confirmed [confirmed by 3 of 3 juror(s) [confirmed, confirmed-with-fixes]]
- **Sources:** [CC0 1.0 Universal — Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/) (Creative Commons, 2009) — CC0 dedicates the work to the public domain; you may copy, modify, distribute and perform the work, even for commercial purposes, all without asking permission. ; [CC BY 4.0 — Creative Commons](https://creativecommons.org/licenses/by/4.0/) (Creative Commons, 2013) — CC BY 4.0 permits copying, adapting, and commercial distribution of the material, provided appropriate credit is given. ; [CC BY-NC 4.0 — Creative Commons](https://creativecommons.org/licenses/by-nc/4.0/) (Creative Commons, 2013) — CC BY-NC 4.0 explicitly prohibits use for commercial purposes, defined as 'primarily intended for commercial advantage or monetary compensation.'

### Engine marketplace motion grants — incorporated-use only, no raw redistribution · `recommended` · ▸ reproduced
**Fab (Epic/Unreal) and Unity Asset Store animation clips are licensed for commercial use only when incorporated into a shipped product; raw file redistribution and ML training are not permitted under the standard marketplace EULA.**
The Fab Standard License (which replaced the Unreal Engine Marketplace EULA in October 2024) permits commercial use of animation assets in games, films, and VFX projects across any engine. The Unity Asset Store EULA similarly permits commercial game use when assets are embedded in a shipped product. Both platforms share two hard limits: (1) you cannot redistribute the raw asset files as a standalone product (asset packs, templates, direct file delivery to customers), and (2) Fab assets tagged with the NoAI meta tag must not be used for generative AI data collection — meaning ML training is contingent on the absence of that tag. Neither marketplace explicitly grants ML training rights as a default. For Unity, this means the animation BVH or FBX cannot be extracted and sold or distributed separately. For Fab, a Standard License grants the purchaser rights to use in their project, not to re-sell the files.
- **For the pipeline:** Marketplace motion clips are safe for in-game character animation as long as the clips are baked into the shipped game (not distributed as separate downloadable files). They are not safe as ML training data unless the specific asset has no NoAI tag and the publisher explicitly permits it — check per-asset. Do not use marketplace clips as a training corpus for a motion generator.
- **Engine:** n/a · **Applies to:** licensing · **Kind:** reference
- **VRAM:** n/a
- **Output license:** commercial **conditional** (license: Fab Standard License (Epic Games) / Unity Asset Store EULA) — Commercial use allowed for incorporated in-game use. Raw file redistribution and ML training are excluded from the grant. Verify per-asset NoAI tagging on Fab.
- **License correction (verifier):** ML training is not universally prohibited under the standard Fab EULA; only assets with the NoAI meta tag are restricted. Unity's EULA does not explicitly address ML training. Raw redistribution is prohibited on both platforms.
- **Fit:** rig 5/5 · studio 5/5
- **Best for:** license-audit (-, fit -) ; in-game-animation (-, fit -)
- **Verify:** cross-family jury [deepseek-v4-pro=confirmed-with-fixes glm-5.2=confirmed minimax-m3=confirmed] -> confirmed [license -> commercial_use=conditional] [confirmed by 3 of 3 juror(s) [confirmed, confirmed-with-fixes]]
- **Sources:** [Fab Standard License — Epic Games](https://www.fab.com/eula) (Epic Games / Fab, 2024) — The Fab Standard License permits commercial use of assets in games, animations, and VFX; the NoAI meta tag indicates an asset must not be used for generative AI data collection. ; [Unity Asset Store Terms of Service and EULA](https://unity.com/legal/as-terms) (Unity Technologies, 2024) — Asset Store assets may be used in commercial games when incorporated and embedded in the shipped product; redistribution, resale, or sublicensing of the raw asset files is prohibited. ; [Licenses and Pricing in Fab — Epic Developer Community Documentation](https://dev.epicgames.com/documentation/fab/licenses-and-pricing-in-fab) (Epic Games, 2024) — The NoAI meta tag on Fab assets indicates the asset must not be used for generative AI data collection, restricting ML training use on a per-asset basis.

### The SMPL / SMPL-X body-model poison — research-only even with clean motion data · `recommended` · ▸ reproduced
**The SMPL and SMPL-X body models from Max Planck are research-only; any pipeline that emits or depends on SMPL/SMPL-X parameters is non-commercial regardless of the motion data's license, unless a separate commercial license is obtained via Meshcapade.**
SMPL (Skinned Multi-Person Linear Model, Loper et al., SIGGRAPH Asia 2015) and SMPL-X are parametric body models distributed under a Max Planck non-commercial research license. Practically every academic motion-capture dataset that has been fit to a body model uses SMPL parameters as its representation — AMASS stores motions as SMPL-H/SMPL-X sequences. Text-to-motion models that output joint rotations in SMPL format, or any retargeting pipeline that fits to SMPL, therefore carry this license even if the upstream motion data were permissive. The license prohibits commercial products, commercial services, and training commercial ML models. Commercial licensing is available through Meshcapade.com.
- **For the pipeline:** Audit every motion source for SMPL/SMPL-X dependency. Any pipeline step that fits to or emits SMPL parameters requires a Meshcapade commercial license. Prefer pipelines that output directly to skeleton formats (BVH, joint angles in engine-native rig) without SMPL as an intermediate representation.
- **Engine:** n/a · **Applies to:** licensing · **Kind:** principle
- **VRAM:** n/a
- **Output license:** commercial **no** (license: SMPL / SMPL-X Non-Commercial Research License (Max Planck Innovation)) — Commercial licensing available through Meshcapade.com (smpl@max-planck-innovation.de). Without it, any pipeline step touching SMPL/SMPL-X parameters is non-commercial.
- **Fit:** rig 5/5 · studio 5/5

**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| shipped a motion retargeting pipeline that uses SMPL as an intermediate representation without a Meshcapade commercial license | motion data was permissively licensed but body model was overlooked as a separate license layer | obtain Meshcapade commercial license or rebuild pipeline to output BVH/joint angles without SMPL intermediate | commercial_use |

- **Best for:** license-audit (-, fit -) ; pipeline-design (-, fit -)
- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed minimax-m3=confirmed] -> confirmed [confirmed by 3 of 3 juror(s) [confirmed]]
- **Sources:** [SMPL Model License — Max-Planck-Gesellschaft](https://smpl.is.tue.mpg.de/modellicense.html) (MPI-IS / Max-Planck Innovation, 2023) — The SMPL body model is licensed for non-commercial scientific research, non-commercial education, or non-commercial artistic projects only; any commercial use is prohibited; commercial licensing is available via Meshcapade. ; [SMPL-X Model License — Max-Planck-Gesellschaft](https://smpl-x.is.tue.mpg.de/modellicense.html) (MPI-IS / Max-Planck Innovation, 2023) — SMPL-X permits use 'for the sole purpose of performing non-commercial scientific research, non-commercial education, or non-commercial artistic projects'; incorporation in a commercial product or service is explicitly prohibited.

### The non-commercial training-data poison rule (AMASS / HumanML3D) · `recommended` · ▸ reproduced
**A generative motion model trained on non-commercial data (AMASS/HumanML3D) propagates that restriction to its outputs, so an MIT code license on a text-to-motion repo does NOT make its generated clips shippable in a commercial game.**
Most published text-to-motion models — MDM, MotionDiffuse, MoMask, T2M-GPT, and their derivatives — were trained on HumanML3D, which is built from AMASS and HumanAct12, both non-commercial. AMASS explicitly prohibits training commercial ML models. Even when the repo's source code is MIT/Apache, the weights encode the non-commercial training data and are therefore non-commercial by the terms of the upstream license. The generated motion clips themselves are outputs of those weights and inherit the same restriction. 'Clean code' does not launder unclean training data. The only safe generated motion is from a model with fully documented clean-data provenance.
- **For the pipeline:** For every generated-motion source — API or local model — trace the TRAINING SET before trusting the output. If the paper cites HumanML3D as its benchmark/training corpus, default to non-shippable. Require a written statement of clean-data provenance from any commercial motion-gen vendor before shipping.
- **Engine:** n/a · **Applies to:** licensing · **Kind:** principle
- **VRAM:** n/a
- **Output license:** commercial **no** (license: n/a — doctrine (AMASS NC + HumanML3D NC)) — Applies to any model trained on AMASS-derived data. The code license is irrelevant to the output's commercial usability.
- **Fit:** rig 5/5 · studio 5/5

**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| shipped generated motion that infringes AMASS terms because the code repo had an MIT license | trusted the code license without checking training data provenance | trace training set; require documented clean-data provenance; default generated motion to non-shippable absent proof | commercial_use |

- **Best for:** license-audit (-, fit -) ; motion-generation-vetting (-, fit -)
- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed minimax-m3=confirmed] -> confirmed [confirmed by 3 of 3 juror(s) [confirmed]]
- **Sources:** [AMASS Dataset License — Max-Planck-Gesellschaft](https://amass.is.tue.mpg.de/license.html) (MPI-IS / Max-Planck, 2023) — The AMASS license explicitly prohibits using the dataset to train methods or neural networks for commercial use of any kind. ; [HumanML3D: A Large and Diverse 3D Human Motion-Language Dataset (GitHub README)](https://github.com/EricGuo5513/HumanML3D) (Eric Guo et al., 2022) — HumanML3D is composed from AMASS and HumanAct12, both released for academic research only and free for non-commercial purposes; the repo's MIT code license does not override the dataset's non-commercial terms. ; [AMASS: Unified Motion Capture Dataset — Dataset Overview](https://www.roboticscenter.ai/datasets/amass-motion-capture) (Robotics Center AI / Max-Planck summary, 2024) — AMASS serves as the default training corpus for motion generation models (MDM, MotionDiffuse, MoMask); all carry the upstream non-commercial restriction.

### The safe-harbor recipe for shippable motion · `recommended` · ▸ reproduced
**The only unambiguously shippable motion pipeline for a commercial game combines: own-capture or confirmed-permissive source data (CMU mocap, CC0, CC-BY), zero SMPL/SMPL-X intermediate representation, and documented chain-of-title records for every asset.**
Given the license restrictions on academic datasets (AMASS, Human3.6M), body models (SMPL, SMPL-X), Mixamo ML training, and most text-to-motion outputs, the safe-harbor path for a commercial studio has three components. First, motion source: own-studio mocap (performer releases + ownership of the capture) or datasets with confirmed permissive terms — the CMU Motion Capture Database is explicitly 'free for use in research and commercial projects worldwide' with no additional restrictions. Second, body representation: avoid SMPL parameters as an intermediate; output directly to BVH or engine-native joint angles (or obtain a Meshcapade commercial license). Third, provenance records: maintain a per-asset chain-of-title document (source dataset or performer release → processing steps → final game asset) sufficient to answer a legal inquiry or a due-diligence question from an acquirer.
- **For the pipeline:** Build a motion asset registry that records for each animation: (a) source dataset or performer release date, (b) license name and URL, (c) processing steps applied, (d) body model used (if any) and its license status, (e) whether it has been cleared for commercial shipping. Default any undocumented asset to 'blocked' until cleared. Perform a clean-source audit before each gold release.
- **Engine:** n/a · **Applies to:** all-motion · **Kind:** reference
- **VRAM:** n/a
- **Output license:** commercial **yes** (license: n/a — doctrine (CMU open + CC0 + own-capture)) — Applies when all three conditions are met: permissive source, no non-commercial body model, and documented chain of title. Any gap defaults the asset to non-shippable.
- **Fit:** rig 5/5 · studio 5/5

**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| failed IP due diligence before an acquisition or publishing deal because motion assets lack provenance records | no chain-of-title documentation maintained during development | establish motion asset registry at project start; retroactively audit and document existing assets; block undocumented assets from gold build | commercial_use |

- **Best for:** pipeline-design (-, fit -) ; release-readiness (-, fit -) ; legal-due-diligence (-, fit -)
- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed minimax-m3=confirmed] -> confirmed [confirmed by 3 of 3 juror(s) [confirmed]]
- **Sources:** [CMU Motion Capture Database — READMEFIRST (BVH conversion by Bruce Hahne)](https://github.com/una-dinosauria/cmu-mocap/blob/master/READMEFIRST.txt) (Carnegie Mellon University / Bruce Hahne, 2003) — CMU mocap data is 'free for use in research and commercial projects worldwide'; the BVH conversion places no additional restrictions; attribution to mocap.cs.cmu.edu and NSF EIA-0196217 is requested for publications. ; [CC0 1.0 Universal — Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/) (Creative Commons, 2009) — CC0 permits all uses including commercial with no restrictions. ; [SMPL Model License — Max-Planck-Gesellschaft (commercial licensing via Meshcapade)](https://smpl.is.tue.mpg.de/modellicense.html) (MPI-IS / Max-Planck Innovation, 2023) — Commercial licensing for SMPL is available through Meshcapade.com, providing the clean-body-model path for studios that require SMPL-based pipelines.

### Data license governs — not the code license · `recommended` · · community
**An MIT or Apache LICENSE file in a motion-gen repo covers the source code only; the trained weights and the dataset used to produce them are governed by their own separate instruments, which may be strictly non-commercial.**
Open-source code licenses (MIT, Apache 2.0, BSD) attach to software source text — algorithms, training scripts, inference code. They say nothing about the legality of the weights produced by running that code, nor about the dataset the code consumed. When a text-to-motion repo ships an MIT LICENSE, that license covers the Python files. The HumanML3D data it trained on is non-commercial (AMASS terms), and the SMPL parameters it emits are research-only (Max Planck terms). A commercial studio that ships generated clips from such a model has violated two separate instruments while correctly reading the code license. This confusion is the primary trap in the motion-generation space.
- **For the pipeline:** For every motion source — library, generative model, or dataset — evaluate THREE licenses independently: (1) the code/tool license, (2) the data/dataset license, (3) the body-model or output-representation license. Only when all three are green does the source become shippable.
- **Engine:** n/a · **Applies to:** licensing · **Kind:** principle
- **VRAM:** n/a
- **Output license:** commercial **conditional** (license: n/a — doctrine) — Conditional on all three license layers being permissive. The code being MIT is necessary but not sufficient.
- **Fit:** rig 5/5 · studio 5/5

**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| ship motion clips from a 'MIT-licensed' generative model and receive a cease-and-desist from Max Planck | confused the code license for the data and body-model license | audit all three license layers; treat non-MIT data/body-model as non-commercial regardless of code license | commercial_use |

- **Best for:** license-audit (-, fit -) ; due-diligence (-, fit -)
- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed minimax-m3=confirmed] -> confirmed [confirmed by 3 of 3 juror(s) [confirmed]]
- **Sources:** [Licensing Machine Learning Models — The Turing Way](https://book.the-turing-way.org/reproducible-research/licensing/licensing-ml/) (The Turing Way Community, 2024) — Different components of an ML system (data, source code, weights, applications) may have separate licenses; a permissive code license does not govern the dataset or the weights produced from it.

### Quarantine Public RTMW3D-x (cocktail14 / COCO-WholeBody / H36M) & MotionAGFormer Checkpoints; Isolate GEM-X via Cached Blender Boxes · `avoid` · ▸ reproduced
**Public RTMW3D-x (cocktail14) and MotionAGFormer checkpoints train directly on non-commercial COCO-WholeBody (SenseTime research-only), Human3.6M, InterHand2.6M (CC BY-NC 4.0), and MPI-INF-3DHP datasets and must be blocked pre-download, while NVlabs/GEM-X must run in an isolated venv bypassing yolox_humanart.onnx via known Blender boxes.**
Secondary summaries and community Hugging Face ONNX mirrors (Soykaf/RTMW3D-x alongside Tau-J/rtmlib and TaatiTeam/MotionAGFormer) label the RTMW3D-x + MotionAGFormer stack '100% Apache-2.0'. Direct inspection of OpenMMLab's upstream rtmw3d-x_8xb32_cocktail14-384x288.py and jin-s13/COCO-WholeBody's Terms of Use proves three independent non-commercial taints on RTMW3D-x: (1) CocoWholeBodyDataset (SenseTime Research annotations restricted 'ONLY for research and non-commercial use'), (2) H36MWholeBodyDataset (Human3.6M, academic/NC), and (3) InterHand3DDataset (InterHand2.6M, CC BY-NC 4.0), while MotionAGFormer trains on Human3.6M and MPI-INF-3DHP. Furthermore, NVlabs/GEM-X combines Apache-2.0 code with NVIDIA Open Model License weights, SAM 3D Body/DINOv3-derived body/ViTPose checkpoints (NVlabs/GEM-X#32), and an unresolved yolox_humanart.onnx detector. Enforce license_gate BEFORE download/adoption (not merely before inference): block RTMW3D-x, COCO-WholeBody, and MotionAGFormer NC checkpoints; run GEM-X inside an os_subprocess_only separate venv with per-component license receipts, feeding armature's known Blender-projected 2D boxes and camera intrinsics via GEM-X's lower-level motion-cache / cached-observation path so yolox_humanart.onnx is never invoked; use Apache-2.0 MediaPipe LiteRT or 17-keypoint COCO-2017 (CC BY 4.0) for zero-VRAM CPU tasks, and recorded .npz fixtures (zero downloads) in CI.
- **For the pipeline:** Run license_gate before any checkpoint download and again before inference; block COCO-WholeBody/H36M/InterHand2.6M checkpoints; isolate GEM-X, sam-3d-body, and naver/anny in external subprocess venvs; and bypass yolox_humanart.onnx using armature's own projected Blender 2D boxes.
- **Engine:** python · **Applies to:** animation · **Base:** n/a · **Kind:** model
- **Seed:** deterministic · **Runs:** 1 · **Tuning budget:** $0.00 · **VRAM:** 1-4
- **Variance:** Deterministic upstream training-config, dataset Terms of Use, and GitHub issue audit.
- **Validated under:** Upstream jin-s13/COCO-WholeBody README.md, open-mmlab/mmpose rtmw3d-x_8xb32_cocktail14-384x288.py, TaatiTeam/MotionAGFormer README.md, NVlabs/GEM-X#32, and facebookresearch/sam-3d-body LICENSE.
- **Output license:** commercial **no** (license: Apache-2.0 code / Non-Commercial COCO-WholeBody + H36M + CC-BY-NC-4.0 dataset-tainted weights) — RTMW3D-x cocktail14 and MotionAGFormer H36M/3DHP weights are barred for commercial use; even 2D CocoWholeBodyDataset (133-kp) weights carry SenseTime non-commercial annotation terms (use 17-kp COCO-2017 CC BY 4.0 or Apache-2.0 MediaPipe instead).
- **Fit:** rig 0/5 · studio 0/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| license_gate_timing | pre-download AND pre-inference (os_subprocess_only venv isolation; zero CI model downloads) policy | ● | Gating only before inference is too late once a banned checkpoint has been downloaded. |


**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| A '100% Apache-2.0 ONNX CPU mocap fallback' or 133-keypoint whole-body detector injects SenseTime COCO-WholeBody, Human3.6M, and CC-BY-NC-4.0 InterHand2.6M non-commercial taint into commercial assets. | Trusting Tau-J/rtmlib's GitHub Apache-2.0 LICENSE or Soykaf/RTMW3D-x's Hugging Face metadata without auditing jin-s13/COCO-WholeBody Clause 1 ('ONLY for research and non-commercial use') and rtmw3d-x_8xb32_cocktail14-384x288.py. | Block RTMW3D-x, COCO-WholeBody, and MotionAGFormer NC weights pre-download; run GEM-X in an isolated venv via cached Blender 2D boxes (bypassing yolox_humanart.onnx), and use Apache-2.0 MediaPipe LiteRT or 17-kp COCO-2017 (CC BY 4.0) for CPU tasks. | license_gate_timing |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | upstream-training-dataset-spdx-audit | COCO-WholeBody (SenseTime NC) + H36M + InterHand2.6M (CC BY-NC 4.0) confirmed in RTMW3D-x; GEM-X component lineage split across Apache-2.0 / NVIDIA OML / SAM-DINOv3 | Zero unquarantined non-commercial training datasets in production mocap weights | ✓ | Direct audit of jin-s13/COCO-WholeBody Terms of Use + open-mmlab/mmpose rtmw3d-x_8xb32_cocktail14-384x288.py + NVlabs/GEM-X#32 |

- **Best for:** Pre-download code-vs-weights dataset provenance gate for monocular 2D/3D pose lifters (avoid-nc-weights, fit 0)
- **Verify:** Primary-source verified directly against jin-s13/COCO-WholeBody README.md, open-mmlab/mmpose rtmw3d-x_8xb32_cocktail14-384x288.py, TaatiTeam/MotionAGFormer README.md, and NVlabs/GEM-X#32; awaiting external verdict sweep per readouts policy. [no external verdict — not checked]
- **Sources:** [jin-s13/COCO-WholeBody Terms of Use](https://github.com/jin-s13/COCO-WholeBody/blob/master/README.md) — Clause 1 restricts COCO-WholeBody annotations (SenseTime Research) strictly to research and non-commercial use without separate permission. ; [open-mmlab/mmpose rtmw3d-x_8xb32_cocktail14-384x288.py](https://github.com/open-mmlab/mmpose/blob/main/projects/rtmpose3d/configs/rtmw3d-x_8xb32_cocktail14-384x288.py) — Configures RTMW3D-X training directly over CocoWholeBodyDataset, H36MWholeBodyDataset (data/h36m/), InterHand3DDataset (data/interhand2.6m/), and UBody3dDataset. ; [TaatiTeam/MotionAGFormer README.md](https://github.com/TaatiTeam/MotionAGFormer/blob/master/README.md) — Documents that published MotionAGFormer-XS/S/B/L checkpoints train and evaluate on Human3.6M and MPI-INF-3DHP. ; [NVlabs/GEM-X Issue #32 — Checkpoint License & DINOv3/SAM-3D-Body Lineage](https://github.com/NVlabs/GEM-X/issues/32) — Documents component-level NVIDIA Open Model License vs Apache-2.0 and SAM 3D Body / DINOv3 lineage across GEM-X body and ViTPose checkpoints.

