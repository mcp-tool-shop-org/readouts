# Motion verification & QA
_The local verifier gate for motion: root/anchor stability, foot-contact (no slide), hand-to-weapon attachment + weapon length/tip continuity, no frame-to-frame face mutation, silhouette readability, canvas/size consistency; automatable temporal-consistency metrics._ · wave 23 · 2026-12-26 · [‹ catalog index](README.md)

31 recipes · 16 recommended · 8 measured-on-rig.

| ↓ | Recipe | Engine | Applies | Evidence | Comm | Rig | Studio | ✓ |
|---|--------|--------|---------|----------|------|-----|--------|---|
| 1 | All-Parts Deformed-Triangle Moller-Trumbore GLB Clip Scanner + Mandatory 4-Angle Proof Gate | python | animation | ▣ measured | ✅ yes | 5 | 5 | · |
| 1 | Anchor the cross-family vision jury with a bug-free reference image (kill false positives on dark/ornate characters) | n/a | all-motion | ▣ measured | ✅ yes | 5 | 5 | · |
| 1 | Contain External Zone IDs via Safe Filesystem Slugs + Symlink-Refusing Path Resolution & Separate Numeric, Visual, and Reconstruction Readiness States | python | both | ▣ measured | ✅ yes | 5 | 5 | · |
| 1 | Direct ai-edge-litert face_landmarker.task Conformance Gate & canonical_face_model.obj Face-Triplet UV Bijection | python | animation | ▸ reproduced | ✅ yes | 5 | 5 | · |
| 1 | Disable Entry Controls Until Boot/Lazy Controller Wiring Completes & Enforce Fail-Closed Canon Corpus Exit Codes | custom | both | ▣ measured | ✅ yes | 5 | 5 | · |
| 1 | Enforce 4-Tier SemanticMappingPolicy, Thin ContentPack Conformance Verification, Clean ExportResult.debug, & O_NOFOLLOW Exporter Containment | custom | both | ▣ measured | ✅ yes | 5 | 5 | · |
| 1 | Fix Non-Mutating Event Compaction with Monotonic Sequence Watermarks (Without Claiming Causal Replay) & Extract Pure Full-Round Batch Simulation CLI | custom | both | ▣ measured | ✅ yes | 5 | 5 | · |
| 1 | Upstream GLB Rig-Deformation Preflight (--check-rig-deformation in facet v0.12.3) | python | animation | ▣ measured | ✅ yes | 5 | 5 | · |
| 2 | Frame-to-frame face identity / no-mutation detector | python | verify | ▸ reproduced | ⚠ cond | 4 | 4 | ✓ |
| 2 | Frame-to-frame temporal LPIPS / SSIM consistency | python | verify | ▸ reproduced | ✅ yes | 5 | 5 | ✓ |
| 2 | Use Post-rAF canvas.toDataURL() Instead of element.screenshot() Under Strict style-src 'self' CSP on WebKit & Run Single-Frame AxeBuilder.setLegacyMode(true) | custom | both | ▣ measured | ✅ yes | 5 | 5 | · |
| 6 | FVD clip-level motion quality distribution check | python | verify | ▸ reproduced | ✅ yes | 4 | 3 | ✓ |
| 6 | Foot-contact / no-slide detector | python | verify | · community | ⚠ cond | 5 | 4 | ✓ |
| 6 | Root / foot-anchor canvas stability check | python | verify | · community | ✅ yes | 5 | 5 | ✓ |
| 6 | SigLIP2 / CLIP identity-to-reference across animation frames | python | verify | · community | ✅ yes | 5 | 5 | ✓ |
| 6 | Silhouette readability check (thumbnail-scale alpha legibility) | python | verify | · community | ✅ yes | 5 | 5 | ✓ |
| 6 | Weapon length/tip continuity detector | python | verify | · community | ✅ yes | 5 | 5 | ✓ |
| 9 | Animator Survival Kit — keys/extremes analog | comfy | all-motion | docs | check | 4 | 4 | · |
| 9 | Flicker fusion threshold — frame budget analog | comfy | all-motion | docs | check | 4 | 4 | · |
| 9 | GlitchBench — LMM game-glitch detection (Taesiri et al. 2023) | comfy | all-motion | paper | check | 4 | 4 | · |
| 9 | LLVM phi / SSA — cross-frame identity analog | comfy | all-motion | docs | check | 4 | 4 | · |
| 9 | LPIPS PerceptualSimilarity site | comfy | all-motion | docs | check | 4 | 4 | · |
| 9 | LPIPS arXiv — perceptual similarity gate | comfy | all-motion | paper | check | 4 | 4 | · |
| 9 | LPIPS perceptual metric literature (Zhang et al. 2018) | comfy | all-motion | paper | check | 4 | 4 | · |
| 9 | TLA stuttering steps — hit-stop analog | comfy | all-motion | docs | check | 4 | 4 | · |
| 9 | Twelve principles — pose-to-pose analog | comfy | all-motion | docs | check | 4 | 4 | · |
| 9 | Unity IK — foot lock analog | comfy | all-motion | docs | check | 4 | 4 | · |
| 9 | Unity Root Motion — feet-based root lock | comfy | all-motion | docs | check | 4 | 4 | · |
| 9 | Unity Transform rigid weapon-chain hold | docs | all-motion | docs | check | 4 | 4 | · |
| 10 | Optical-flow warping error for temporal coherence | python | verify | · community | ⚠ cond | 5 | 3 | ✓ |
| 15 | Cross-family vision-LLM QA jury (reasoning-stripped, refute-by-default) | custom | verify | · community | ✅ yes | 5 | 5 | · |

## Detail

### All-Parts Deformed-Triangle Moller-Trumbore GLB Clip Scanner + Mandatory 4-Angle Proof Gate · `recommended` · ▣ measured
**Scanning reloaded GLB linear-blend-skinned triangles with exact Moller-Trumbore intersection across all non-adjacent body and garment pairs plus 4-angle FRONT/BACK/LEFT/RIGHT proof sheets catches 68-309 intersecting triangle pairs missed by bone-capsule proxies and single-camera reviews.**
tools/armature_core/glb_clip_scanner.py (631 lines; ClipIntersectionReport, classify_joint_to_part, are_parts_anatomically_adjacent, _moller_trumbore_segments_vs_tris, exact_triangle_pairs_intersect) evaluates the actual deformed mesh after GLB reload across legs<->coat, arms/hands<->coat/torso, limbs<->limbs, wings<->legs/tail, serpent coils, and non-foot floor clearance. Auditing 36 clips across 17 GLBs caught 7 previously passed clips plus 2 polish controls (68-309 tri-pairs) while confirming 0-9 internal seam tris on Sprint 89 Spider v3 (4/4), Sprint 90 Wyrm v2 (3/3), and S91_R01_warden_jog_v11. Highlighting offending triangles in neon magenta/cyan across full-body FRONT, BACK, LEFT, and RIGHT views permanently replaces upper-body crops and single-angle previews.
- **For the pipeline:** Enforce reloaded-GLB All-Parts Moller-Trumbore scanning (0 external poke-through) and full-body 4-angle proof sheets as a mandatory pre-review gate on every animated GLB before Director Review Desk handoff.
- **Engine:** python · **Applies to:** animation · **Base:** n/a · **Kind:** eval
- **Seed:** deterministic · **Runs:** 36 · **Tuning budget:** $0.00 cloud spend; CPU scan on workstation · **VRAM:** 0
- **Variance:** Deterministic exact triangle test on reloaded GLB frames; 0 variance across identical inputs.
- **Validated under:** Windows 11 RTX 5090 workstation, armature feat/collision-aware-glb (c1abd15), 30/30 pytest passing, 36 clips across 17 GLBs, Director Review Desk ledger 96 reviews (2026-12-25T00:23:16Z).
- **Output license:** commercial **yes** (license: MIT) — First-party MIT Python module in mcp-tool-shop-org/armature using exact Moller-Trumbore ray/segment-triangle geometry.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| camera_angles | FRONT,BACK,LEFT,RIGHT 4 full-body views | ● | Never crop to upper body; back/side views expose thigh-through-coat and wing-through-ankle clipping. |
| external_poke_through_max | 0 tri-pairs | ● | Zero external poke-through allowed; tiny internal socket/seam contacts (0-5 tris) inspected visually across all 4 angles. |


**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| Previously PASS-rated clips show thighs poking through rear coat panels or wings slicing ankles on rotation. | Bone-capsule proxy checks and front/upper-body cropped previews miss deformed cloth/wing triangle interpenetration. | Run glb_clip_scanner.py on the reloaded GLB and inspect neon-highlighted 4-angle full-body sheets before review. | camera_angles |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | reloaded-glb-non-adjacent-tri-pairs | 9/9 flagged clips repaired from 68-309 tri-pairs to 0 external poke-through (S91_C01_v12: 3 seam tris; C02-C04_v12, WB03_v4, S88_W05/W06/R02/R03_v6: 0) and awarded 9/9 5/5 PASS | 0 external poke-through + 4-angle visual clean | ✓ | tools/armature_core/glb_clip_scanner.py + Director MP4 Review Desk |

- **Best for:** GLB self-intersection and garment clipping verification (release-gate, fit 5)
- **Verify:** Rig-measured across 36 clips / 17 GLBs and verified by 9/9 5/5 PASS Director sign-off after repairing every flagged clip. [no external verdict — not checked]
- **Sources:** [Fast, Minimum Storage Ray-Triangle Intersection (Moller & Trumbore, 1997)](https://doi.org/10.1080/10867651.1997.10487468) (Tomas Moller, Ben Trumbore, 1997) — Exact minimum-storage ray/segment-triangle intersection algorithm powering glb_clip_scanner.py. ; [Khronos glTF 2.0 Specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html) — Linear-blend skinning and animation serialization round-trip semantics audited on reloaded GLBs. ; [mcp-tool-shop-org/armature](https://github.com/mcp-tool-shop-org/armature) — Houses tools/armature_core/glb_clip_scanner.py (commit c1abd15, 30/30 pytest).

### Anchor the cross-family vision jury with a bug-free reference image (kill false positives on dark/ornate characters) · `recommended` · ▣ measured
**A refute-by-default cross-family vision jury with a defect taxonomy but NO bug-free reference image hallucinates defects ('melted', 'collapsed', 'detached', 'shards') on dark plate-armor + tattered-cloth + spiky-silhouette characters — failing even a CLEAN bind pose. The fix (grounded, not optional) is to give each check an explicit bug-free REFERENCE render so the jury compares against known-clean instead of free-associating.**
MEASURED ON RIG (2026-06-25, blackguard): the jury fails the CLEAN re-rigged bind pose (rest front 1/3, back 1/3) and the clean posed guard (side/back), flagging 'melted forearm', 'collapsed lower body', 'foot shards' that full-res inspection shows are NOT present (solid greaves, solid sabatons, clean creased elbow). The intended tattered cape/loincloth reads as 'torn' and the intentionally spiky pauldrons read as 'blobby protrusions'. minimax-m3 is the reliable juror here; kimi-k2.6 and the gemini canary over-refute the aesthetic. This is the PREDICTED failure mode of reference-less VLM visual-QA: GlitchBench (Taesiri et al.) shows VLM QA needs explicit defect categories AND a bug-free reference image to be reliable. FIX: (1) pass a known-clean reference render of the same character per check (the bind-pose render, jury-passed) so the prompt says 'compare to this clean reference; flag only NEW defects'; (2) tell the jury which features are intended (ragged cloth, spiked pauldrons, horns); (3) weight the jurors (minimax > kimi/gemini on ornate dark characters) or expand the roster; (4) keep the human full-res look as the final arbiter (the full-res law). Self-certification is still forbidden; the reference anchor makes the external verifier trustworthy.
- **For the pipeline:** Before batching 68 mostly-dark-armored characters through the jury, add the reference-anchor: store each character's jury-passed bind-pose render as its reference, and have _rigqa.py pass it alongside the test image with a 'flag only deviations from this clean reference' prompt + an intended-features note. Re-tune the consensus rule (canary stays advisory; consider minimax-weighted). Without this, the jury blocks clean assets and the batch stalls on false positives.
- **Engine:** n/a · **Applies to:** all-motion · **Kind:** technique
- **VRAM:** n/a (cloud jury, server-side)
- **Validated under:** ollama-cloud jury (minimax-m3 / kimi-k2.6 / gemini-3-flash canary), refute-by-default 2-of-3; blackguard clean hifi rig fails rest+guard on hallucinated defects contradicted by full-res inspection.
- **Output license:** commercial **yes** (license: n/a) — Verifier tooling; no license constraint.
- **Fit:** rig 5/5 · studio 5/5

**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| Jury fails a clean asset, flagging melted/collapsed/detached geometry not present at full-res | Reference-less refute-by-default VLM QA free-associates defects on dark/ornate/ragged characters; intended cloth and spikes read as damage | Pass a bug-free reference render per check + an intended-features note; weight reliable jurors; confirm any flag at full-res before acting | summary |

- **Best for:** vision-qa (-, fit -) ; verifier (-, fit -) ; batch-gate (-, fit -)
- **Verify:** no external verdict — not checked
- **Sources:** [GlitchBench: Can Large Multimodal Models Detect Video Game Glitches?](https://arxiv.org/abs/2312.05291) (Mohammad Reza Taesiri et al., 2024) — VLM visual-QA needs explicit defect categories and a bug-free reference image to be reliable; without a reference, models miss real defects and hallucinate false ones. ; [Prometheus / panel-of-LLM-judges robustness (cross-family verification)](https://arxiv.org/abs/2404.18796) (Verga et al. (PoLL), 2024) — A disjoint-family judge panel is less biased than a single judge; juror reliability varies, supporting reliability-weighting over flat consensus.

### Contain External Zone IDs via Safe Filesystem Slugs + Symlink-Refusing Path Resolution & Separate Numeric, Visual, and Reconstruction Readiness States · `recommended` · ▣ measured
**3D room compilers ingesting external authoring graphs must preserve source zone IDs in JSON metadata while generating independent collision-safe ASCII filesystem slugs verified under symlink/junction-refusing root containment, validating authored ZoneConnection edges and unsealed portals, and tracking numeric diagnostics, human visual review, and captured reconstruction as separate readiness states.**
Joining untrusted external zone IDs directly into output paths (slice_dir / room_a_id) creates a P0 path-traversal write vector when an imported JSON contains '..', drive prefixes, separators, or symlinks, while taking zones[0..1] blindly fabricates portals between unconnected rooms. Remediated and shipped in facet v0.13.0 (d5e21dc / 9ca2e99, tools/room_compiler.py): (1) preserve verbatim source zone IDs in manifest JSON while deriving deterministic ASCII slugs (_safe_filesystem_slug) disambiguated on collision; (2) guard every write through _resolve_contained_path(root_dir, *rel_parts), rejecting symlinks/NTFS junctions on root and intermediate components and verifying target.resolve().relative_to(root.resolve()); (3) unwrap ProjectBundle v1 or bare WorldProject via parse_world_forge_project_doc() (refusing .wfkit.json), require an authored ZoneConnection edge between selected rooms, and assert that sealed portal walls fail compilation; and (4) emit numeric_diagnostics, visual_acceptance, and captured_reconstruction as distinct readiness fields so geometric pass metrics are never conflated with human visual sign-off or COLMAP/3DGS capture proof.
- **For the pipeline:** Never join external graph IDs directly into Path objects; enforce slug + symlink/junction-aware relative_to() containment and keep geometric gates separate from visual and reconstruction proof states.
- **Engine:** python · **Applies to:** both · **Base:** n/a · **Kind:** technique
- **Seed:** deterministic · **Runs:** 1 · **Tuning budget:** $0.00 · **VRAM:** 0
- **Variance:** Deterministic pytest suite + OIDC release verification on facet v0.13.0.
- **Validated under:** mcp-tool-shop-org/facet v0.13.0 (commit 9ca2e99, merge d5e21dc, Release run 51857272807).
- **Output license:** commercial **yes** (license: MIT) — MIT-licensed Python in mcp-tool-shop-org/facet.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| output_path_containment | _safe_filesystem_slug(id) + _resolve_contained_path(root, *parts) refusing '..', '/', '\\', ':', symlinks, and NTFS junctions security-gate | ● | Tested against absolute paths, parent traversal, separator injection, slug collisions, and symlinks. |
| tri_state_readiness_ledger | separate numeric_diagnostics, visual_acceptance, and captured_reconstruction states in slice manifest schema | ● | Prevents diagnostic scripts from certifying human visual quality or 3DGS reconstruction fidelity. |


**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| Malicious or malformed zone.id ('../outside' or 'C:/...') redirects room-compiler GLB/manifest writes outside slice_dir. | Using raw imported zone IDs as filesystem path segments without slugification or resolved containment checks. | Map source IDs to independent safe slugs and validate every output path with _resolve_contained_path(). | output_path_containment |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | path-traversal-and-sealed-portal-rejection | 100% negative traversal/kit/sealed-portal cases rejected with explicit ANDON SystemExit; PyPI/npm v0.13.0 published clean | 0 uncontained writes + 0 unconnected portals compiled | ✓ | facet v0.13.0 test_room_compiler.py negative path/junction/kit/sealed-portal suite |

- **Best for:** Path-safe and topology-faithful World Forge -> Facet 3D room compilation (production, fit 5)
- **Verify:** Verified on live mcp-tool-shop-org/facet v0.13.0 (d5e21dc). [no external verdict — not checked]
- **Sources:** [mcp-tool-shop-org/facet v0.13.0 (PR #41, commits 9ca2e99 / d5e21dc)](https://github.com/mcp-tool-shop-org/facet/releases/tag/v0.13.0) — Adds _safe_filesystem_slug, _resolve_contained_path, parse_world_forge_project_doc, ZoneConnection adjacency checks, sealed-portal tests, and 3-state readiness manifests.

### Direct ai-edge-litert face_landmarker.task Conformance Gate & canonical_face_model.obj Face-Triplet UV Bijection · `recommended` · ▸ reproduced
**Unpacking face_landmarker.task (3,758,596 B, SHA-256 64184e229b263107bc2b804c6625db1341ff2bb731874b0bcc2fe6544e0bc9ff) into ai-edge-litert>=2.5.0 avoids mediapipe wheel/telemetry liabilities only when gated against an official-SDK reference fixture and paired with f v/vt face-triplet parsing on canonical_face_model.obj (where 0/468 pairs satisfy vi == ti).**
Direct inspection of Google's official FP16 face_landmarker.task bundle confirms 3,758,596 bytes, SHA-256 64184e229b263107bc2b804c6625db1341ff2bb731874b0bcc2fe6544e0bc9ff, and four uncompressed ZIP entries: face_detector.tflite (229,746 B), face_landmarks_detector.tflite (2,553,590 B), geometry_pipeline_metadata_landmarks.binarypb (19,376 B), and face_blendshapes.tflite (955,312 B). Running those TFLite FlatBuffers via ai-edge-litert>=2.5.0 (Apache-2.0, cp311-cp314 wheels; never onnxruntime, which does not execute .tflite) requires a reference-conformance test against pinned official MediaPipe SDK outputs covering BlazeFace NMS, ROI rotation/letterbox/unprojection, presence threshold, and the verbatim hash-pinned 146-index HUND table, while keeping Tensor 2 (Identity_2, mediapipe#6443) optional/experimental. Furthermore, direct parser audit of canonical_face_model.obj proves that 0 of 468 vertex/UV pairs satisfy v_i == vt_i (e.g. v 1 -> vt 441, v 2 -> vt 435), so UV decal/projection loaders must parse the 898 f v_a/vt_a v_b/vt_b v_c/vt_c triplets. Finally, temporal 1-Euro filters (Casiez et al. 2012) and JALI + Cohen-Massaro speech coarticulation must be calibrated on blink/plosive ground truth and judged via full-size renders/video rather than scalar metrics alone (Haque et al. 2025).
- **For the pipeline:** Pin face_landmarker.task SHA-256 in PIPELINE_STACK.json, require reference-conformance parity between direct ai-edge-litert and official SDK outputs before running rig/mocap experiments, build the 468-entry v <-> vt map strictly from OBJ f triplets, and verify speech/acting on full-size video.
- **Engine:** python · **Applies to:** animation · **Base:** n/a · **Kind:** eval
- **Seed:** deterministic · **Runs:** 1 · **Tuning budget:** $0.00 · **VRAM:** 0
- **Variance:** Deterministic SHA-256, ZIP entry byte-length, and 898-face OBJ parser audit.
- **Validated under:** Official storage.googleapis.com face_landmarker/float16/1/face_landmarker.task + upstream google-ai-edge/mediapipe canonical_face_model.obj.
- **Output license:** commercial **yes** (license: Apache-2.0) — ai-edge-litert and face_landmarker.task are both Apache-2.0; ship MediaPipe LICENSE and NOTICE alongside bundled checkpoints.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| face_landmarker_fp16_sha256 | 64184e229b263107bc2b804c6625db1341ff2bb731874b0bcc2fe6544e0bc9ff sha256 | ● | Exact 3,758,596-byte official Google FP16 face_landmarker.task bundle. |
| obj_uv_mapping_mode | parse_898_face_v_vt_triplets (assert 468 bijection) parser-rule | ● | 0 of 468 pairs in canonical_face_model.obj satisfy v_i == vt_i. |


**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| Facial UV projections, eye/lip masks, or texture decals projected via canonical_face_model.obj appear completely scrambled across the head. | Indexing vt[v_i] directly assumes 1:1 line order between v and vt in canonical_face_model.obj, whereas 0 of 468 pairs satisfy v_i == vt_i (v 1 maps to vt 441). | Parse all 898 'f v_a/vt_a v_b/vt_b v_c/vt_c' face records to construct the exact 468-pair v <-> vt bijection and assert 468 unique pairs. | obj_uv_mapping_mode |
| Direct TFLite runner drifts from MediaPipe landmark/blendshape accuracy on rotated, non-square, or multi-face frames, or fails to load in onnxruntime. | onnxruntime does not run .tflite FlatBuffers, and raw TFLite execution omits MediaPipe's BlazeFace NMS, roll-aligned 25% margin ROI letterbox/unprojection, and 146-landmark HUND pre-normalization. | Execute via ai-edge-litert>=2.5.0 and gate the preprocessing/postprocessing wrapper on a pinned official-SDK reference-conformance fixture before production use. | face_landmarker_fp16_sha256 |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | obj-v-vt-bijection-and-task-sha256 | 3,758,596 B task SHA-256 verified; 468/468 unique f-triplet (v, vt) bijection verified (0/468 identity matches) | Exact SHA-256 match + 468/468 bijective v<->vt coverage | ✓ | Direct Python audit of canonical_face_model.obj + official face_landmarker.task bundle |

- **Best for:** Conformance and UV-bijection QA gate for direct LiteRT 478-point facial pipelines (production, fit 5)
- **Verify:** Primary-source verified via direct SHA-256/zipfile inspection of face_landmarker.task and Python face-triplet audit of canonical_face_model.obj; awaiting external verdict sweep per readouts policy. [no external verdict — not checked]
- **Sources:** [Official Google MediaPipe Face Landmarker FP16 Task Bundle](https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task) — 3,758,596-byte uncompressed ZIP archive (SHA-256 64184e229b263107bc2b804c6625db1341ff2bb731874b0bcc2fe6544e0bc9ff) wrapping face_detector.tflite, face_landmarks_detector.tflite, geometry_pipeline_metadata_landmarks.binarypb, and face_blendshapes.tflite. ; [google-ai-edge/mediapipe canonical_face_model.obj](https://github.com/google-ai-edge/mediapipe/blob/master/mediapipe/modules/face_geometry/data/canonical_face_model.obj) — 468 v lines, 468 vt lines, and 898 f lines where 0/468 pairs satisfy v_i == vt_i, requiring f-triplet bijection parsing. ; [ai-edge-litert PyPI Package (Apache-2.0)](https://pypi.org/project/ai-edge-litert/) — Official Google LiteRT TFLite FlatBuffer runtime publishing prebuilt cp311-cp314 wheels under Apache-2.0. ; [1 Euro Filter: A Simple Speed-based Low-pass Filter for Noisy Input in Interactive Systems](https://gery.casiez.net/publications/CHI2012-casiez.pdf) (G. Casiez, N. Roussel, D. Vogel, 2012) — Establishes separate stationary-jitter (fc_min) vs high-speed lag (beta) calibration protocol for velocity-adaptive temporal filtering. ; [Evaluating Speech-Driven 3D Facial Animation Synthesis](https://doi.org/10.1111/cgf.70073) (K. A. Haque, M. Pavlou, Z. Yumak, 2025) — Shows objective 3D speech-animation metrics correlate inconsistently with human perceptual ratings, requiring visual/video review gates.

### Disable Entry Controls Until Boot/Lazy Controller Wiring Completes & Enforce Fail-Closed Canon Corpus Exit Codes · `recommended` · ▣ measured
**Interactive browser entry buttons rendered in static HTML must stay disabled until their click handler and optional lazy runtime controller finish registering (with Playwright secondary contexts calling bringToFront()), and upstream lore/canon validators must exit non-zero on dangling edges, depends_on drift, missing in-repo canon files, or unallowlisted provenance refs.**
In charter-worlds v1.0.0 GA (9317cf8, PR #58), fast Playwright runners occasionally clicked #boot-enter-btn before main.ts registered its click listener and optional lazy RPG controller. Keeping #boot-enter-btn disabled in src/player/index.html until src/player/main.ts finishes wiring — paired with page.bringToFront() across secondary Playwright contexts in test/e2e/studio-smoke.pw.ts — eliminated the startup flake and carried all 10/10 CI checks (Node 22/24, CodeQL actions/JS-TS/Python, Dependency Review, Chromium, Firefox, macOS WebKit) to a clean OIDC npm @latest=1.0.0 release (run 51873944725, shasum 8c18bc774965e7175dc315d3a13b7f6b385b30e6). In parallel, downstream canon-corpus validation (76cfdc2) hardened canon/schemas/validate.py to fail closed (exit 1) on dangling target_id edges, depends_on drift (unless repaired in place by --write-deps), missing in-repo canon/* files, and unallowlisted provenance references while verifying per-layer MIT/CC-BY-4.0 SPDX headers across 115/115 canon records (8/8 pytest tests in tests/test_validate.py).
- **For the pipeline:** Never ship clickable static boot overlays ahead of async module initialization, and never let corpus validators log warnings while exiting 0 ahead of downstream adapters.
- **Engine:** custom · **Applies to:** both · **Base:** n/a · **Kind:** qa_gate
- **Seed:** deterministic · **Runs:** 1 · **Tuning budget:** $0.00 · **VRAM:** 0
- **Variance:** 10/10 GitHub Actions checks green on charter-worlds PR #58 and 8/8 pytest + validate-canon CI green on downstream canon-corpus validation.
- **Validated under:** charter-worlds v1.0.0 GA (9317cf8, OIDC Release run 51873944725) and downstream canon-corpus validation (76cfdc2, CI run 51859934080).
- **Output license:** commercial **yes** (license: MIT) — MIT code across charter-worlds and canon-validator software/tools; CC-BY-4.0 for lore/schemas per root NOTICE.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| boot_button_initial_state | disabled in static HTML; enabled only after click listener + lazy controller init resolve state | ● | Prevents early Playwright or user clicks from dropping silently. |
| canon_validator_exit_policy | exit 1 on dangling target_id, depends_on drift, missing in-repo canon/* ref, or unallowlisted provenance ref exit_code | ● | Separates verified in-repo canon/* files from allowlisted historical provenance prefixes. |


**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| Playwright clicks #boot-enter-btn and times out waiting for the player canvas to leave the boot screen. | Static HTML rendered the button enabled before main.ts finished async controller setup and attached the click listener. | Mark #boot-enter-btn disabled in index.html, remove disabled only after listener and controller initialization complete, and call bringToFront() when switching secondary browser contexts. | boot_button_initial_state |
| Broken canon links or drifted depends_on graphs pass CI silently and crash downstream CanonAdapter ingestion. | Validator printed warnings and exited 0 instead of failing closed. | Return exit 1 on any unresolved target_id, depends_on drift (unless --write-deps fixed it), missing in-repo canon/* file, or unallowlisted external path. | canon_validator_exit_policy |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | cross-browser-ci-and-canon-corpus-validation | 10/10 charter-worlds CI checks green, npm @latest=1.0.0 live, 115/115 canon records & 8/8 pytest green | 100% CI checks green + 0 silent exit-0 validator defects | ✓ | charter-worlds PR #58 CI (10 checks) + OIDC Release run 51873944725 + validate-canon CI run 51859934080 |

- **Best for:** Deterministic Web Player startup gating and fail-closed canon validation CI (production, fit 5)
- **Verify:** Primary-source verified on charter-worlds v1.0.0 (9317cf8) and downstream canon-corpus validation (76cfdc2). [no external verdict — not checked]
- **Sources:** [charter-worlds/charter-worlds v1.0.0 GA (PR #58, commit 9317cf8)](https://github.com/charter-worlds/charter-worlds/releases/tag/v1.0.0) — Graduates charter-worlds to v1.0.0 GA (@latest on npm via OIDC run 51873944725) with deterministic #boot-enter-btn startup readiness and 10/10 green CI.

### Enforce 4-Tier SemanticMappingPolicy, Thin ContentPack Conformance Verification, Clean ExportResult.debug, & O_NOFOLLOW Exporter Containment · `recommended` · ▣ measured
**Game-world exporters should gate lossy semantic approximations behind an explicit 4-tier SemanticMappingPolicy, verify exported ContentPacks via a thin conformance check against the engine's canonical content-schema (keeping debug metadata off the ContentPack), and harden file-writing exporters with O_NOFOLLOW/lstat containment and format-specific control-character escaping.**
Shipped in @world-forge/export-ai-rpg, @world-forge/export-godot, @world-forge/export-unreal, and @world-forge/renderer-2d v5.4.0 (PR #112 dd5152e): @world-forge/export-ai-rpg introduces scoped 4-tier SemanticMappingPolicy (legacy default and strict fail-closed preset across 7 SEMANTIC_MAPPING_IDS, CLI --semantic-policy / --allow-approximation / --drop-approximation), adds @world-forge/export-ai-rpg/conformance (checkContentPackConformance, --conformance) verifying validateGameContent, loadContent, computeContentHash parity, and ALLOWED_PACK_KEYS cleanliness against @ai-rpg-engine/content-schema, moves profile:'debug' metadata off ContentPack onto ExportResult.debug / debug.json, and reconciles docs/c0-alignment/export-table.{md,json} with downstream ai-rpg-engine v4.2.0 bootContentPack + hazardBlocksEntry alignment. Sibling exporters add automatic .wfproject.json CLI unwrapping, .tres/.cfg control-character escaping, O_NOFOLLOW/lstat symlink & TOCTOU containment, strict on-disk Signature.files checks, and finite positive coordinate/dimension guards in renderer-2d — verified by 5/5 real-engine dogfood suites.
- **For the pipeline:** Never embed debug telemetry inside canonical ContentPack payloads or silently approximate authored constraints under strict mode; validate against the engine's own schema package and guard all filesystem exporters against symlinks and control-character injection.
- **Engine:** custom · **Applies to:** both · **Base:** n/a · **Kind:** qa_gate
- **Seed:** deterministic · **Runs:** 1 · **Tuning budget:** $0.00 · **VRAM:** 0
- **Variance:** 5/5 real-engine dogfood smoke suites (multi-target, multi-mode, unreal-smoke, ai-rpg-smoke incl. Engine.deserialize(), godot-smoke) green on dd5152e.
- **Validated under:** mcp-tool-shop-org/world-forge v5.4.0 (dd5152e, PR #112, OIDC run 51885516603).
- **Output license:** commercial **yes** (license: MIT) — MIT-licensed TypeScript exporter and renderer packages.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| semantic_mapping_and_conformance_gate | 4-tier SemanticMappingPolicy (legacy/strict across 7 SEMANTIC_MAPPING_IDS) + @world-forge/export-ai-rpg/conformance (--conformance) + ExportResult.debug separation gate | ● | Keeps ContentPack ALLOWED_PACK_KEYS clean and verifies computeContentHash parity. |
| exporter_io_hardening | O_NOFOLLOW/lstat symlink & TOCTOU containment + .tres/.cfg control-char escaping + strict on-disk Signature.files check guard | ● | Applies across Godot and Unreal export pipelines. |


**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| Exported debug builds fail downstream ALLOWED_PACK_KEYS validation or silently invert authored world semantics. | Debug metadata was written onto ContentPack itself and lossy approximations had no fail-closed strict preset. | Emit debug telemetry on ExportResult.debug / debug.json only and gate exports with --semantic-policy strict --conformance. | semantic_mapping_and_conformance_gate |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | real-engine-dogfood-matrix-and-conformance | 5/5 real-engine dogfood smoke suites pass + 4,330 Vitest pass + all 7 tarballs RESULT CLEAN | 5/5 real-engine suites pass + 0 ALLOWED_PACK_KEYS violations | ✓ | npm run dogfood (multi-target, multi-mode, unreal-smoke, ai-rpg-smoke incl. Engine.deserialize(), godot-smoke) |

- **Best for:** Fail-closed semantic policy export, ContentPack schema conformance, and symlink-safe engine emission (production, fit 5)
- **Verify:** Primary-source verified on world-forge v5.4.0 (dd5152e) and npm @world-forge/export-{ai-rpg,godot,unreal}@5.4.0. [no external verdict — not checked]
- **Sources:** [mcp-tool-shop-org/world-forge v5.4.0 (PR #112, commit dd5152e)](https://github.com/mcp-tool-shop-org/world-forge/releases/tag/v5.4.0) — Ships 4-tier SemanticMappingPolicy, @world-forge/export-ai-rpg/conformance, ExportResult.debug separation, and O_NOFOLLOW/control-char hardened Godot & Unreal exporters.

### Fix Non-Mutating Event Compaction with Monotonic Sequence Watermarks (Without Claiming Causal Replay) & Extract Pure Full-Round Batch Simulation CLI · `recommended` · ▣ measured
**Deterministic engines must never mutate live WorldStore state inside serialize(), must rebase event-log cursors on monotonic sequence IDs rather than raw array indices, must distinguish bounded snapshot continuity from event-sourced causal replay, and must drive batch balance experiments through the full world-round loop with zero synthetic fallback.**
Auditing packages/core/src/{engine,world}.ts (0f59a9b) alongside charter-worlds src/shared/snapshot-codec.ts (63bd5e6) surfaced four critical persistence and verification rules: (1) Engine.advanceOneRound() (:416-423) must capture round events via monotonic seq watermarks rather than slicing eventLog at pre-compaction logBefore after compactEventLog() shrinks the array; (2) Engine.serialize() (:462-463) must serialize a pure projection without mutating live idCounter or engine.hash(), while Engine.deserialize() restores retention settings and migrateModuleStates() (:346-369) indexes registered persistence namespace keys rather than mod.id; (3) CW1. portable browser saves use CompressionStream('gzip') capped at 64 KiB compressed / 512 KiB raw JSON, and bounded retention + rolling SHA-256 digests provide snapshot continuity and tamper evidence — never reconstruction of evicted events or event-sourced causal replay; and (4) packages/ollama/src/replay-producer.ts can fall back to synthetic data and omits the full CLI round driver, so v4.2.0 extracts a pure fail-closed full-round batch simulation API (@ai-rpg-engine/modules/simulation) exposed via ai-rpg-engine simulate|analyze|compare --json while deferring a separate @ai-rpg-engine/mcp npm package.
- **For the pipeline:** Keep keep-all event retention as the @ai-rpg-engine/core default so CLI/test traces stay intact while browser hosts opt into bounded eventLog/actionLog windows, enforce zero-RNG full-snapshot step migrators (FoundryVTT migrateData rule), and defer new workspace npm packages during minor releases unless v0.0.0 placeholder + OIDC Trusted Publishing are pre-provisioned.
- **Engine:** custom · **Applies to:** both · **Base:** n/a · **Kind:** workflow
- **Seed:** deterministic · **Runs:** 1 · **Tuning budget:** $0.00 · **VRAM:** 0
- **Variance:** Direct source verification across ai-rpg-engine@4.1.1 (0f59a9b) and charter-worlds@1.0.0-rc.2 (63bd5e6).
- **Validated under:** ai-rpg-engine v4.1.1 (0f59a9b) + charter-worlds v1.0.0-rc.2 (63bd5e6) CW1. gzip snapshot codec.
- **Output license:** commercial **yes** (license: MIT) — MIT-licensed runtime and verification harnesses.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| non_mutating_serialize_and_seq_cursors | never mutate WorldStore inside Engine.serialize(); track monotonic event seq watermarks across all cursor consumers and advanceOneRound() invariant | ● | Prevents saving from changing engine.hash() or dropping round events on compaction. |
| namespace_keyed_zero_rng_migration | resolve migrateModuleStates() by registered ctx.persistence namespace key (not mod.id) with zero PRNG draws during Engine.deserialize() invariant | ● | Covers character-profile, campaign-memory, item-chronicle, and player-rumor slices without desynchronizing WorldStore RNG. |


**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| Engine.advanceRound() returns [] on compaction ticks, calling Engine.serialize() alters engine.hash(), and 4 modules skip save migration. | advanceOneRound() slices post-compaction eventLog with pre-compaction length; serialize() runs compactEventLog() in-place; migrateModuleStates() looks up state.modules[mod.id] instead of persistence key. | Capture emitted round events before or via monotonic seq watermarks, keep serialize() strictly read-only, and map persistence keys explicitly in migrateModuleStates(). | non_mutating_serialize_and_seq_cursors |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | serialize-hash-invariance-and-compaction-round-event-preservation | 3 CRITICAL defects reproduced by source inspection at engine.ts:416-423,462-468 and world.ts:346-369,610-647 | engine.hash() before serialize() === after serialize(); 100% round events returned across compaction boundaries; 100% persisted namespaces migrated | ✓ | Vitest core compaction, serialize/deserialize invariance, and cross-version save-fixture suite |

- **Best for:** Zero-side-effect snapshot serialization, compaction-safe module cursors, and stateless CLI --json balance experiments (production, fit 5)
- **Verify:** Verified against live core/engine.ts, core/world.ts, ollama/replay-producer.ts, and charter-worlds snapshot-codec.ts. [no external verdict — not checked]
- **Sources:** [mcp-tool-shop-org/ai-rpg-engine packages/core/src/{engine,world}.ts (v4.1.1, 0f59a9b)](https://github.com/mcp-tool-shop-org/ai-rpg-engine/releases/tag/v4.1.1) — Verifies advanceOneRound post-compaction slice bug, in-place serialize compaction, and mod.id vs persistence-key mismatch.

### Upstream GLB Rig-Deformation Preflight (--check-rig-deformation in facet v0.12.3) · `recommended` · ▣ measured
**Running tools/charter_preflight.py --check-rig-deformation upstream catches world-space joint-pivot escape, Dual-Contouring double-wall skin-weight mismatch, armor-plate weight incoherence, and synthetic 45-degree hinge-bend LBS stretch before assets reach animation.**
tools/charter_preflight.py (2,880 lines; _check_rig_deformation L2169, CLI --check-rig-deformation L2768) in mcp-tool-shop-org/facet v0.12.3 turns the Sprint 90 FACET-DOGFOOD-01..07 skinning catches into a deterministic pre-handoff gate. It verifies world-space joint-pivot containment (--max-pivot-dist), back-to-back Dual-Contouring inner/outer wall weight agreement (--max-dc-weight-diff), rigid metallic armor plate weight coherence, and synthetic 45-degree hinge-bend linear-blend-skinning triangle-edge stretch (--max-lbs-stretch), paired with automatic rigid_armor_weights stage stamping in asset.extras.facet_stages.
- **For the pipeline:** Run facet's --check-rig-deformation preflight immediately after rigging/skinning and BEFORE downstream armature motion baking or glb_clip_scanner.py verification so bad pivots and hollow DC double-walls fail fast at authoring time.
- **Engine:** python · **Applies to:** animation · **Base:** n/a · **Kind:** eval
- **Seed:** deterministic · **Runs:** 1 · **Tuning budget:** $0.00 · **VRAM:** 0
- **Variance:** Deterministic synthetic 45-degree hinge-bend LBS and world-space pivot check.
- **Validated under:** mcp-tool-shop-org/facet v0.12.3 (fd7b708), T127 + 1,573 test suite.
- **Output license:** commercial **yes** (license: MIT) — First-party MIT preflight checker in mcp-tool-shop-org/facet.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| synthetic_hinge_bend_deg | 45 degrees | ● | Exercises LBS edge stretch without needing full mocap clips first. |


**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| Rigged GLBs look clean in T-pose/bind pose but explode with 2.9x-117x triangle stretch or floating torso pivots once animated. | Hollow TRELLIS.2 dual-contouring inner cavities or off-axis pivots go undetected until motion retargeting. | Gate every rigged GLB with tools/charter_preflight.py --check-rig-deformation before handoff to armature. | synthetic_hinge_bend_deg |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | preflight-t127-rig-deformation | Passing in CI and Release run 51748610727 | 0 ANDON failures | ✓ | facet v0.12.3 pytest suite (1,573 total / 1,516 hermetic) |

- **Best for:** Pre-animation GLB rig and skinning deformation verification (release-gate, fit 5)
- **Verify:** Primary-source verified in facet v0.12.3 (fd7b708); awaiting external verdict sweep per readouts policy. [no external verdict — not checked]
- **Sources:** [mcp-tool-shop-org/facet v0.12.3](https://github.com/mcp-tool-shop-org/facet/releases/tag/v0.12.3) — Implements tools/charter_preflight.py --check-rig-deformation (L2169, L2768). ; [Facet Handbook (GitHub Pages)](https://mcp-tool-shop-org.github.io/facet/) — Live Pagefind documentation for facet v0.12.3 preflight and CLI contracts.

### Frame-to-frame face identity / no-mutation detector · `recommended` · ▸ reproduced
**Computing ArcFace (or equivalent) embedding distance between a reference face crop and every animation frame detects frame-to-frame face mutation — AI polish steps that redraw or hallucinate facial features across frames.**
Crop the face region from a designated reference frame and from each animation frame. Extract a 512-d identity embedding with an ArcFace-family model. Compute cosine distance between each frame's embedding and the reference. Flag any frame exceeding a tuned identity-drift threshold. For painterly 2.5D sprites the face is stylized, so perceptual similarity (LPIPS on the face crop) may complement or replace embedding distance if ArcFace struggles with the art style. IMPORTANT: InsightFace pre-trained model weights (buffalo_l, etc.) are non-commercial by default — use the perceptual fallback or obtain commercial licensing.
- **For the pipeline:** Face mutation is a canonical AI artifact — the model redraws eyebrows, eye shape, or skin tone between frames. This check blocks a frame set from shipping until mutation frames are re-fixed or masked.
- **Engine:** python · **Applies to:** verify · **Kind:** eval
- **VRAM:** 2
- **Output license:** commercial **conditional** (license: Code: MIT (InsightFace repo). Model weights: non-commercial research only (InsightFace pre-trained weights); commercial license available via insightface.ai.) — InsightFace MODEL WEIGHTS (buffalo_l, antelopev2, etc.) are explicitly non-commercial for research purposes only. Commercial use of weights requires separate licensing from InsightFace (contact recognition-oss-pack@insightface.ai). The LPIPS-face-crop fallback avoids this restriction entirely and is recommended for commercial production.
- **Fit:** rig 4/5 · studio 4/5

**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | ArcFace cosine distance vs reference |  | cosine distance < 0.30 (lower = more similar; community heuristic for same-identity) | — | InsightFace python-package or manual ArcFace |
| metric | LPIPS face-crop distance (fallback for commercial; avoids weight license issue) |  | LPIPS < 0.10 between consecutive face crops | — | lpips python package (Zhang et al. 2018) |

- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed minimax-m3=confirmed] -> confirmed [confirmed by 3 of 3 juror(s) [confirmed]]
- **Sources:** [ArcFace: Additive Angular Margin Loss for Deep Face Recognition](https://arxiv.org/abs/1801.07698) (Jiankang Deng, Jia Guo, Jing Yang, Niannan Xue, Irene Kotsia, Stefanos Zafeiriou, 2019) — ArcFace produces 512-d angular-margin identity embeddings; cosine distance between embeddings of the same person is reliably low, making it a practical same-identity gate. ; [InsightFace — State-of-the-art 2D and 3D Face Analysis Project](https://github.com/deepinsight/insightface) (deepinsight, 2025) — InsightFace provides the buffalo_l ArcFace model for face embedding extraction; code is MIT-licensed but pre-trained weights are non-commercial research use only — commercial license required for product deployment. ; [InsightFace Enterprise Face Recognition Model Licensing](https://www.insightface.ai/services/models-commercial-licensing) (InsightFace, 2025) — Pre-trained InsightFace models (buffalo_l, antelopev2, etc.) require separate commercial licensing; available via recognition-oss-pack@insightface.ai.

### Frame-to-frame temporal LPIPS / SSIM consistency · `recommended` · ▸ reproduced
**Computing per-consecutive-frame LPIPS and SSIM across an animation sequence catches sudden large perceptual changes (AI redraws, flicker, inpainting artifacts) that are invisible in single-frame review.**
For each pair of consecutive frames in an animation clip, compute SSIM (Wang et al. 2004) and LPIPS (Zhang et al. 2018). Track the distribution over the clip. Frames with LPIPS spike above a threshold indicate an inpainting discontinuity or AI hallucination frame. SSIM drops below a threshold indicate global structure break. Plot the per-frame curves for visual debug. This is a temporal extension of the static-sprite LPIPS gate already used in sprites-knowledge for turnaround consistency.
- **For the pipeline:** Surfaces flicker frames and AI artifact frames that single-frame review misses. A failing frame halts the animation from entering the sprite-sheet assembler.
- **Engine:** python · **Applies to:** verify · **Kind:** eval
- **VRAM:** 1
- **Output license:** commercial **yes** (license: BSD / MIT (lpips, torchmetrics, scikit-image)) — LPIPS python package (BSD-3-Clause). scikit-image SSIM is BSD-3-Clause. No restrictive weights for the metric itself (uses pretrained AlexNet/VGG internally; commercially permissive).
- **License correction (verifier):** torchmetrics is Apache-2.0, not BSD/MIT; scikit-image is BSD-3-Clause, not MIT. LPIPS (lpips package) is BSD-2-Clause.
- **Fit:** rig 5/5 · studio 5/5

**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | per-frame LPIPS (consecutive pairs) |  | mean LPIPS < 0.10; no single frame > 0.20 | — | lpips python (pip install lpips) |
| metric | per-frame SSIM (consecutive pairs) |  | SSIM > 0.85 between consecutive frames | — | scikit-image structural_similarity |

- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed-with-fixes minimax-m3=confirmed] -> confirmed [license -> commercial_use=yes] [confirmed by 3 of 3 juror(s) [confirmed, confirmed-with-fixes]]
- **Sources:** [The Unreasonable Effectiveness of Deep Features as a Perceptual Metric](https://arxiv.org/abs/1801.03924) (Richard Zhang, Phillip Isola, Alexei A. Efros, Eli Shechtman, Oliver Wang, 2018) — LPIPS measures perceptual distance between image patches using deep CNN features; applied frame-to-frame it detects perceptual discontinuities that PSNR/SSIM miss. ; [Image quality assessment: From error visibility to structural similarity](https://ece.uwaterloo.ca/~z70wang/research/ssim/) (Zhou Wang, Alan C. Bovik, Hamid R. Sheikh, Eero P. Simoncelli, 2004) — SSIM captures luminance, contrast, and structural similarity between images; a drop in consecutive-frame SSIM flags global structural breaks in animation sequences.

### Use Post-rAF canvas.toDataURL() Instead of element.screenshot() Under Strict style-src 'self' CSP on WebKit & Run Single-Frame AxeBuilder.setLegacyMode(true) · `recommended` · ▣ measured
**In cross-browser Playwright suites enforcing zero CSP violations under style-src 'self', calling locator.screenshot() on WebKit fails because WKPage's inPagePrepareForScreenshots injects an inline <style>body {}</style> element, whereas an in-page post-requestAnimationFrame canvas.toDataURL('image/png') check verifies non-blank WebGL2 rendering cleanly across Chromium, Firefox llvmpipe, and macOS WebKit; pairing AxeBuilder.setLegacyMode(true) prevents transient about:blank tabs from stealing modal focus.**
During charter-worlds v1.0.0-rc.2 cross-browser E2E hardening (test/e2e/studio-smoke.pw.ts on Chromium, Ubuntu Firefox llvmpipe, and macOS WebKit), three subtle browser-engine traps surfaced and were resolved: (1) Playwright WebKit's element screenshot helper toggles an injected inline <style>body {}</style> tag when syncing animations, triggering a SecurityPolicyViolationEvent under strict Content-Security-Policy: style-src 'self' — replacing canvas.screenshot() with an in-page double-requestAnimationFrame canvas.toDataURL('image/png') PNG decode verifies non-blank WebGL2 splat rendering with 0 CSP violations across all three engines; (2) @axe-core/playwright's default finishRun() opens and closes a transient about:blank page on every scan (86 scans per run), sporadically stealing active focus from <dialog> focus-trap assertions — chaining .setLegacyMode(true) on single-frame pages executes axe.run() strictly in-page with zero extra tabs; and (3) on 390x844 mobile touch contexts (isMobile: true), transparent flex wrappers around virtual D-pads (.player-touch-pad, .player-touch-row) must set pointer-events: none (with pointer-events: auto only on buttons) while synthetic camera-drag helpers dispatch PointerEvents rather than page.mouse moves.
- **For the pipeline:** On strict-CSP WebGL apps, assert non-blank canvases via post-rAF canvas.toDataURL('image/png'), enable .setLegacyMode(true) on single-frame AxeBuilder runs, and set pointer-events: none on mobile HUD container rows.
- **Engine:** custom · **Applies to:** both · **Base:** n/a · **Kind:** technique
- **Seed:** deterministic · **Runs:** 1 · **Tuning budget:** $0.00 · **VRAM:** 0
- **Variance:** Verified across local Chromium + GitHub Actions Chromium, Ubuntu Firefox llvmpipe, and macOS WebKit runners.
- **Validated under:** charter-worlds v1.0.0-rc.2 (63bd5e6), CI run 51857302548 (e2e-browser-smoke chromium, e2e-firefox-smoke, e2e-webkit-smoke all green, 86 axe WCAG 2.1 AA audits, 0 CSP/console errors).
- **Output license:** commercial **yes** (license: MIT) — MIT test harness pattern.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| webkit_csp_safe_canvas_probe | await requestAnimationFrame(() => requestAnimationFrame(() => canvas.toDataURL('image/png'))) instead of locator.screenshot() pattern | ● | Avoids WKPage style-src-elem violation under strict style-src 'self' CSP. |
| single_frame_axe_legacy_mode | new AxeBuilder({ page }).withTags(['wcag2a','wcag2aa','wcag21a','wcag21aa']).setLegacyMode(true) pattern | ● | Prevents 80+ transient about:blank tabs from stealing modal focus during dialog focus-trap checks. |


**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| macOS WebKit Playwright smoke fails with a style-src-elem Content-Security-Policy violation during canvas.screenshot() even though the app injects zero inline styles. | Playwright WebKit's inPagePrepareForScreenshots injects <style>body {}</style> into document.head to flush animations. | Capture the rendered WebGL2 frame inside page.evaluate() after requestAnimationFrame via canvas.toDataURL('image/png') and inspect decoded pixel variance in Node. | webkit_csp_safe_canvas_probe |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | three-engine-e2e-csp-and-axe-pass-rate | 3/3 browser engines green, 86/86 axe WCAG 2.1 AA audits green, 13/13 modal focus traps green, 0 CSP violations | 3/3 engines green + 0 CSP/console/page errors + 0 axe violations | ✓ | Playwright Chromium + Firefox llvmpipe + macOS WebKit CI matrix (run 51857302548) |

- **Best for:** Zero-CSP-violation cross-browser WebGL2 canvas + WCAG 2.1 AA modal E2E verification across Chromium, Firefox, and WebKit (production, fit 5)
- **Verify:** Measured on GitHub Actions CI run 51857302548 across Chromium, Firefox, and macOS WebKit. [no external verdict — not checked]
- **Sources:** [charter-worlds/charter-worlds test/e2e/studio-smoke.pw.ts & src/player/player.css (v1.0.0-rc.2, 63bd5e6)](https://github.com/charter-worlds/charter-worlds/releases/tag/v1.0.0-rc.2) — Verifies WebGL2 rendering via post-rAF canvas.toDataURL, runs 86 AxeBuilder.setLegacyMode(true) WCAG 2.1 AA audits, and isolates mobile touch-pad pointer-events across Chromium, Firefox, and WebKit.

### FVD clip-level motion quality distribution check · `situational` · ▸ reproduced
**Fréchet Video Distance measures the distributional distance between a set of generated animation clips and a reference set in I3D feature space, capturing both visual quality and temporal coherence as a population-level metric.**
FVD (Unterthiner et al. 2018) uses a pre-trained I3D network to embed video clips, then computes Fréchet distance between the multivariate Gaussians of generated and reference clip sets. For studio use: build a small reference set of hand-approved 'gold' animation clips per character class (walk/attack/idle). FVD of new generation batches against the gold set flags distributional drift — systematic AI degradation across a batch run. FVD is a batch metric, not a per-clip gate; use per-frame LPIPS/SSIM for individual clip gating.
- **For the pipeline:** FVD catches systematic pipeline degradation (e.g., a ComfyUI sampler change that degrades temporal quality across all outputs) that per-clip checks might miss. Run at the end of a full batch generation to validate the generation run before review.
- **Engine:** python · **Applies to:** verify · **Kind:** eval
- **VRAM:** 4
- **Output license:** commercial **yes** (license: Apache-2.0 (Google Research FVD implementation)) — Google Research FVD implementation is Apache-2.0. I3D weights (Kinetics pre-trained) used in FVD are from DeepMind; the kinetics-i3d weights on GitHub are Apache-2.0. Verify current license at the repo before production use.
- **Fit:** rig 4/5 · studio 3/5

**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | FVD (lower = better; 0 = identical distributions) |  | FVD vs gold-set < 50 (to-be-calibrated on studio character set; community FVD thresholds are dataset-specific) | — | google-research/frechet_video_distance |

- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed minimax-m3=confirmed] -> confirmed [confirmed by 3 of 3 juror(s) [confirmed]]
- **Sources:** [Towards Accurate Generative Models of Video: A New Metric & Challenges](https://arxiv.org/abs/1812.01717) (Thomas Unterthiner, Sjoerd van Steenkiste, Karol Kurach, Raphael Marinier, Marcin Michalski, Sylvain Gelly, 2018) — FVD uses I3D features to measure distributional distance between sets of real and generated videos; achieved 74.9–81% agreement with human quality judgments across 3,000 models, outperforming PSNR/SSIM/FID. ; [frechet_video_distance — Google Research implementation](https://github.com/google-research/google-research/tree/master/frechet_video_distance) (Google Research, 2024) — Reference Apache-2.0 implementation of FVD using I3D embeddings.

### Foot-contact / no-slide detector · `recommended` · · community
**Tracking the foot pixel cluster between the contact frame and the next frame detects foot-slide — the contact-pose foot should not translate horizontally while the ground contact is held.**
Identify contact frames by heuristic (lowest non-transparent pixel cluster centroid touches the canvas bottom band) or from the animation manifest. Between consecutive contact-region frames, compute the horizontal displacement of the foot-pixel centroid using optical flow (RAFT) or direct pixel-cluster centroid delta. If the foot centroid translates more than a threshold while contact is held, flag as slide. For 8-direction sprites, apply per-direction horizontal-axis separately.
- **For the pipeline:** Foot-slide is immediately visible on the ground plane and breaks physical believability. This gate must pass before walk-cycle frames are composited into the sprite sheet.
- **Engine:** python · **Applies to:** verify · **Kind:** eval
- **VRAM:** 2
- **Output license:** commercial **conditional** (license: Apache-2.0 (RAFT code); see commercial_notes for model weights) — RAFT code is BSD/MIT licensed on GitHub. The pre-trained RAFT weights (princeton-vl/RAFT) have no explicit commercial restriction in their repo (BSD-3-Clause), but always verify the current license before commercial deployment. Centroid-only approach avoids weights entirely.
- **License correction (verifier):** RAFT code (princeton-vl/RAFT) is MIT-licensed, not Apache-2.0. Correct claimed_license to 'MIT (RAFT code)'; weights remain research-use so commercial_use stays conditional.; RAFT code license is BSD-3-Clause (princeton-vl/RAFT), not Apache-2.0 as claimed.; RAFT code license is BSD-3-Clause, not Apache-2.0; the weights are under the same permissive license, so commercial use is yes, not conditional.
- **Fit:** rig 5/5 · studio 4/5

**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | foot-centroid-horizontal-delta (px) between held-contact frames |  | < 2 px horizontal drift during contact hold | — | custom python; optional RAFT flow for sub-pixel precision |

- **Verify:** cross-family jury [deepseek-v4-pro=confirmed-with-fixes glm-5.2=confirmed-with-fixes minimax-m3=confirmed-with-fixes] -> confirmed [license -> commercial_use=conditional] [confirmed by 3 of 3 juror(s) [confirmed-with-fixes]]
- **Sources:** [RAFT: Recurrent All-Pairs Field Transforms for Optical Flow](https://arxiv.org/abs/2003.12039) (Zachary Teed, Jia Deng, 2020) — RAFT computes dense pixel-level optical flow with state-of-the-art accuracy; the flow field can track the displacement of the foot pixel cluster between frames to measure slide.

### Root / foot-anchor canvas stability check · `recommended` · · community
**Comparing the foot-anchor pixel coordinate (or bounding-box bottom-center) across every frame of an animation detects root/anchor jitter — frames where the character 'floats' relative to the canvas grid.**
Parse each frame's alpha channel bounding box. The bottom-center Y of the bounding box (or an explicit anchor pixel marked in the sprite manifest) should be constant across all frames of an idle/walk cycle. Record the per-frame Y value; flag any frame where the anchor drifts beyond a 1–2 pixel tolerance. Extend to canvas-size consistency: all frames must share identical W×H pixel dimensions and the same foot-anchor definition from the export manifest.
- **For the pipeline:** A jitter-failing sprite will bob or teleport in-engine, breaking the ground plane illusion. This check runs before canvas assembly and catches AI-inpainting artifacts that shift the character up or down.
- **Engine:** python · **Applies to:** verify · **Kind:** eval
- **VRAM:** n/a
- **Output license:** commercial **yes** (license: n/a (method)) — Pure NumPy/OpenCV alpha-channel bounding box logic; no external weights.
- **Fit:** rig 5/5 · studio 5/5

**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| AI polish step that crops or pads alpha unevenly |  |  |  |
| Per-frame canvas size mismatch from export pipeline |  |  |  |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | anchor-Y-jitter (px max deviation from median) |  | ≤ 1 px for idle; ≤ 2 px for walk/run | — | custom python (numpy alpha bbox) |

- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed minimax-m3=confirmed] -> confirmed [confirmed by 3 of 3 juror(s) [confirmed]]
- **Sources:** [NumPy nonzero / where for alpha-channel bounding box](https://numpy.org/doc/stable/reference/generated/numpy.nonzero.html) (NumPy contributors, 2025) — np.nonzero on the alpha channel returns row/col indices of non-transparent pixels; min/max give the bounding box and thus the foot-anchor row.

### SigLIP2 / CLIP identity-to-reference across animation frames · `recommended` · · community
**Computing SigLIP2 or CLIP image-embedding cosine similarity between each animation frame and a canonical reference image of the character detects gradual identity drift — AI repaint steps that slowly shift the character's visual identity across frames or views.**
Embed the approved reference sprite (front-facing, rest pose) and each animation frame with SigLIP2 (arXiv:2502.14786) or CLIP. Compute cosine similarity between each frame embedding and the reference. Track the per-frame similarity curve — a drop signals identity drift in that frame. This is a temporal extension of the static-sprite turnaround consistency gate used in the sibling sprites-knowledge KB (which uses SigLIP2/CLIP for 8-direction turnaround consistency). The motion-verify lane applies the same pattern temporally across animation frames rather than across directions.
- **For the pipeline:** Identity drift is subtle and often missed in frame-by-frame review but shows as character 'aging' or 'shape-shifting' in playback. This gate surfaces drifting frames before they enter the sprite sheet.
- **Engine:** python · **Applies to:** verify · **Kind:** eval
- **VRAM:** 2
- **Output license:** commercial **yes** (license: Apache-2.0 (open_clip / transformers SigLIP2 implementation)) — SigLIP2 weights released by Google with Apache-2.0 license via HuggingFace. CLIP (OpenAI) weights are MIT-licensed. Both are commercially permissive.
- **Fit:** rig 5/5 · studio 5/5

**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | SigLIP2 cosine similarity to reference (higher = more similar) |  | cosine similarity > 0.85 for all frames vs reference | — | transformers SigLIP2 or open_clip |

- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed minimax-m3=confirmed-with-fixes] -> confirmed [confirmed by 3 of 3 juror(s) [confirmed, confirmed-with-fixes]]
- **Sources:** [SigLIP 2: Multilingual Vision-Language Encoders with Improved Semantic Understanding, Localization, and Dense Features](https://arxiv.org/abs/2502.14786) (Michael Tschannen, Alexey Gritsenko, Xiao Wang, Muhammad Ferjad Naeem, Ibrahim Alabdulmohsin, Nikhil Parthasarathy, Talfan Evans, Lucas Beyer, Ye Xia, Basil Mustafa, Olivier Hénaff, Jeremiah Harmsen, Andreas Steiner, Xiaohua Zhai, 2025) — SigLIP 2 improves on SigLIP with captioning-based pretraining and self-supervised losses; outperforms SigLIP on zero-shot classification, image-text retrieval, and visual representation at all model scales — making its image embeddings strong identity-similarity signals.

### Silhouette readability check (thumbnail-scale alpha legibility) · `recommended` · · community
**Downscaling the sprite to 64×64 and 32×32 and measuring the alpha-channel convex-hull compactness and silhouette continuity catches unreadable or fragmented silhouettes before the sprite reaches the engine.**
Load each frame's RGBA. Extract the alpha mask. Compute the contour and convex hull of the alpha region. Measure: (1) solidity = contour-area / convex-hull-area — a low value indicates a fragmented or spiky silhouette; (2) bounding-box fill ratio; (3) at thumbnail scale (32px height), check that the alpha silhouette remains a single connected component with no isolated islands. Flag frames where silhouette breaks into disconnected components at thumbnail scale or where solidity drops below a tuned threshold. This catches AI inpainting that introduces hair/weapon fragments outside the main alpha region.
- **For the pipeline:** Unreadable silhouettes are a design axiom in the JRPG tradition — characters must be instantly readable in 8-direction combat. A failed frame at thumbnail scale will be indistinguishable from environment clutter in-game.
- **Engine:** python · **Applies to:** verify · **Kind:** eval
- **VRAM:** n/a
- **Output license:** commercial **yes** (license: n/a (method using OpenCV)) — Pure OpenCV alpha-channel contour analysis; no restrictive weights.
- **Fit:** rig 5/5 · studio 5/5

**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | alpha-silhouette solidity (contour area / convex hull area) |  | solidity > 0.75; single connected component at 32px-height thumbnail | — | custom python (cv2 contourArea + convexHull) |

- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed minimax-m3=confirmed] -> confirmed [confirmed by 3 of 3 juror(s) [confirmed]]
- **Sources:** [OpenCV structural analysis and shape descriptors — convexHull, contourArea](https://docs.opencv.org/4.x/d3/dc0/group__imgproc__shape.html) (OpenCV contributors, 2025) — cv2.convexHull + cv2.contourArea give solidity = filled-area / hull-area; a measure of silhouette compactness and fragmentation directly applicable to sprite alpha-channel readability. ; [The Power of Silhouette: Designing Readable Characters In Motion](https://binus.ac.id/bandung/dkv/2025/11/04/the-power-of-silhouette-designing-readable-characters-in-motion/) (BINUS DKV, 2025) — Strong silhouettes that read clearly at a glance are a foundational design principle for game characters; used here to justify the thumbnail-scale silhouette gate.

### Weapon length/tip continuity detector · `recommended` · · community
**Segmenting the weapon per frame/view and checking its pixel length and tip-vector variance is the primary automatable gate for the #1 motion defect: per-view weapon drift and detachment.**
For each frame and each 8-direction view, isolate the weapon via color-range or instance segmentation, then measure grip-to-tip pixel distance and the tip vector angle (via contour moments). Compute variance of length and angle across the full animation and turnaround set. A variance spike beyond a tuned threshold is a hard fail. The rig's bone chain should guarantee rigidity by construction — a fail therefore indicates that the AI polish or composite step broke rigidity and must be re-run.
- **For the pipeline:** Hard-fail gate for any weapon-bearing character before sprite-sheet export. A fail blocks shipping and triggers re-inpainting or recompositing — not a warning, a stop.
- **Engine:** python · **Applies to:** verify · **Kind:** eval
- **VRAM:** n/a
- **Output license:** commercial **yes** (license: n/a (method)) — Method uses OpenCV contour/moment analysis only. No restrictive weights involved.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| length_variance_pct |  % | ○ | Tune on reference set |
| tip_angle_delta_deg |  degrees | ○ |  |


**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| AI inpainting that redraws the weapon free-hand across views |  |  |  |
| Composite that clips the weapon tip outside canvas on some views |  |  |  |
| Perspective foreshortening on 3/4 views producing legitimate apparent shortening — threshold should account for known-good foreshortening per-view-slot |  |  |  |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | weapon-length-variance (px, % of mean length) |  | < 5% length variance across views/frames; tip-angle delta < 8° | — | custom python (cv2 contour + moments) |

- **Verify:** cross-family jury [deepseek-v4-pro=confirmed-with-fixes glm-5.2=confirmed minimax-m3=confirmed] -> confirmed [confirmed by 3 of 3 juror(s) [confirmed, confirmed-with-fixes]]
- **Sources:** [OpenCV contour and moments documentation](https://docs.opencv.org/4.x/dd/d49/tutorial_py_contour_features.html) (OpenCV contributors, 2025) — cv2.moments() on a segmented region yields pixel area, centroid, and orientation; combined with bounding-rect or min-enclosing-rect, gives grip-to-tip length and angle per frame.

### Animator Survival Kit — keys/extremes analog · `situational` · docs
**Analog: storytelling keys and contact extremes before straight-ahead fills. Holds for authored battle keyposes.**
Analog: storytelling keys and contact extremes before straight-ahead fills. Holds for authored battle keyposes.
- **For the pipeline:** STUDY-006 Verifier-verified. Spine: motion truth → polish → sheet → verify.
- **Engine:** comfy · **Applies to:** all-motion · **Kind:** technique
- **Output license:** commercial **check** (license: see-source) — STUDY-016 reopen; verified=0 until ACCEPT.
- **Fit:** rig 4/5 · studio 4/5
- **Verify:** STUDY-016 from STUDY-006 Verifier ✅; default verified=0 [no external verdict — not checked]
- **Sources:** [Animator Survival Kit — keys/extremes analog](https://archive.org/details/TheAnimatorsSurvivalKitRichardWilliams) — Analog: storytelling keys and contact extremes before straight-ahead fills. Holds for authored battle keyposes.

### Flicker fusion threshold — frame budget analog · `situational` · docs
**Analog: below ~48-60 Hz flicker/jerk is visible. Holds for JRPG frame-budget / hit-stop readability.**
Analog: below ~48-60 Hz flicker/jerk is visible. Holds for JRPG frame-budget / hit-stop readability.
- **For the pipeline:** STUDY-006 Verifier-verified. Spine: motion truth → polish → sheet → verify.
- **Engine:** comfy · **Applies to:** all-motion · **Kind:** technique
- **Output license:** commercial **check** (license: see-source) — STUDY-016 reopen; verified=0 until ACCEPT.
- **Fit:** rig 4/5 · studio 4/5
- **Verify:** STUDY-016 from STUDY-006 Verifier ✅; default verified=0 [no external verdict — not checked]
- **Sources:** [Flicker fusion threshold — frame budget analog](https://en.wikipedia.org/wiki/Flicker_fusion_threshold) — Analog: below ~48-60 Hz flicker/jerk is visible. Holds for JRPG frame-budget / hit-stop readability.

### GlitchBench — LMM game-glitch detection (Taesiri et al. 2023) · `situational` · paper
**LMM game-glitch detection; jury/defect taxonomy — STUDY-058 deepen peer**
STUDY-058 Scholar deepen.
- **For the pipeline:** STUDY-058 Verifier ✅.
- **Engine:** comfy · **Applies to:** all-motion · **Base:** general · **Kind:** technique
- **Output license:** commercial **check** (license: see-source) — STUDY-058 leftover minus prism deepen; verified=0
- **Fit:** rig 4/5 · studio 4/5
- **Verify:** STUDY-058 deepen [no external verdict — not checked]
- **Sources:** [GlitchBench](https://arxiv.org/abs/2312.05291) — LMM game-glitch detection; jury/defect taxonomy.

### LLVM phi / SSA — cross-frame identity analog · `situational` · docs
**Analog: one identity value chosen per predecessor edge at a merge. Holds for cross-frame face/identity as single-assignment.**
Analog: one identity value chosen per predecessor edge at a merge. Holds for cross-frame face/identity as single-assignment.
- **For the pipeline:** STUDY-006 Verifier-verified. Spine: motion truth → polish → sheet → verify.
- **Engine:** comfy · **Applies to:** all-motion · **Kind:** technique
- **Output license:** commercial **check** (license: see-source) — STUDY-016 reopen; verified=0 until ACCEPT.
- **Fit:** rig 4/5 · studio 4/5
- **Verify:** STUDY-016 from STUDY-006 Verifier ✅; default verified=0 [no external verdict — not checked]
- **Sources:** [LLVM phi / SSA — cross-frame identity analog](https://llvm.org/docs/LangRef.html#phi-instruction) — Analog: one identity value chosen per predecessor edge at a merge. Holds for cross-frame face/identity as single-assignment.

### LPIPS PerceptualSimilarity site · `situational` · docs
**Zhang et al. PerceptualSimilarity project page for LPIPS.**
Zhang et al. PerceptualSimilarity project page for LPIPS.
- **For the pipeline:** STUDY-006 Verifier-verified. Spine: motion truth → polish → sheet → verify.
- **Engine:** comfy · **Applies to:** all-motion · **Kind:** technique
- **Output license:** commercial **check** (license: see-source) — STUDY-016 reopen; verified=0 until ACCEPT.
- **Fit:** rig 4/5 · studio 4/5
- **Verify:** STUDY-016 from STUDY-006 Verifier ✅; default verified=0 [no external verdict — not checked]
- **Sources:** [LPIPS PerceptualSimilarity site](https://richzhang.github.io/PerceptualSimilarity/) — Zhang et al. PerceptualSimilarity project page for LPIPS.

### LPIPS arXiv — perceptual similarity gate · `situational` · paper
**Analog: deep-feature distance as perceptual similarity. Holds for frame-to-frame temporal LPIPS/SSIM gates.**
Analog: deep-feature distance as perceptual similarity. Holds for frame-to-frame temporal LPIPS/SSIM gates.
- **For the pipeline:** STUDY-006 Verifier-verified. Spine: motion truth → polish → sheet → verify.
- **Engine:** comfy · **Applies to:** all-motion · **Kind:** technique
- **Output license:** commercial **check** (license: see-source) — STUDY-016 reopen; verified=0 until ACCEPT.
- **Fit:** rig 4/5 · studio 4/5
- **Verify:** STUDY-016 from STUDY-006 Verifier ✅; default verified=0 [no external verdict — not checked]
- **Sources:** [LPIPS arXiv — perceptual similarity gate](https://arxiv.org/abs/1801.03924) — Analog: deep-feature distance as perceptual similarity. Holds for frame-to-frame temporal LPIPS/SSIM gates.

### LPIPS perceptual metric literature (Zhang et al. 2018) · `situational` · paper
**LPIPS deep-feature perceptual distance — admission-gate literature; not a flip of 33/117/486.**
STUDY-037 Scholar deepen.
- **For the pipeline:** STUDY-037 Verifier ✅.
- **Engine:** comfy · **Applies to:** all-motion · **Base:** general · **Kind:** technique
- **Output license:** commercial **check** (license: see-source) — STUDY-037 leftover craft deepen; verified=0
- **Fit:** rig 4/5 · studio 4/5
- **Verify:** STUDY-037 deepen; empty ACCEPT. [no external verdict — not checked]
- **Sources:** [LPIPS](https://arxiv.org/abs/1801.03924) — Deep features as perceptual metric.

### TLA stuttering steps — hit-stop analog · `situational` · docs
**Analog: steps that leave relevant vars unchanged are allowed. Partial hold for hit-stop / freeze frames.**
Analog: steps that leave relevant vars unchanged are allowed. Partial hold for hit-stop / freeze frames.
- **For the pipeline:** STUDY-006 Verifier-verified. Spine: motion truth → polish → sheet → verify.
- **Engine:** comfy · **Applies to:** all-motion · **Kind:** technique
- **Output license:** commercial **check** (license: see-source) — STUDY-016 reopen; verified=0 until ACCEPT.
- **Fit:** rig 4/5 · studio 4/5
- **Verify:** STUDY-016 from STUDY-006 Verifier ✅; default verified=0 [no external verdict — not checked]
- **Sources:** [TLA stuttering steps — hit-stop analog](https://lamport.azurewebsites.net/tla/rhtml/stuttering-step.html) — Analog: steps that leave relevant vars unchanged are allowed. Partial hold for hit-stop / freeze frames.

### Twelve principles — pose-to-pose analog · `situational` · docs
**Analog: pose-to-pose + anticipation to action to follow-through before inbetweens. Holds for keypose-first combat craft.**
Analog: pose-to-pose + anticipation to action to follow-through before inbetweens. Holds for keypose-first combat craft.
- **For the pipeline:** STUDY-006 Verifier-verified. Spine: motion truth → polish → sheet → verify.
- **Engine:** comfy · **Applies to:** all-motion · **Kind:** technique
- **Output license:** commercial **check** (license: see-source) — STUDY-016 reopen; verified=0 until ACCEPT.
- **Fit:** rig 4/5 · studio 4/5
- **Verify:** STUDY-016 from STUDY-006 Verifier ✅; default verified=0 [no external verdict — not checked]
- **Sources:** [Twelve principles — pose-to-pose analog](https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation) — Analog: pose-to-pose + anticipation to action to follow-through before inbetweens. Holds for keypose-first combat craft.

### Unity IK — foot lock analog · `situational` · docs
**Analog: foot IK + Bake Into Pose / feet-based root lock kill slide. Holds for foot-contact and root/anchor stability gates.**
Analog: foot IK + Bake Into Pose / feet-based root lock kill slide. Holds for foot-contact and root/anchor stability gates.
- **For the pipeline:** STUDY-006 Verifier-verified. Spine: motion truth → polish → sheet → verify.
- **Engine:** comfy · **Applies to:** all-motion · **Kind:** technique
- **Output license:** commercial **check** (license: see-source) — STUDY-016 reopen; verified=0 until ACCEPT.
- **Fit:** rig 4/5 · studio 4/5
- **Verify:** STUDY-016 from STUDY-006 Verifier ✅; default verified=0 [no external verdict — not checked]
- **Sources:** [Unity IK — foot lock analog](https://docs.unity3d.com/Manual/InverseKinematics.html) — Analog: foot IK + Bake Into Pose / feet-based root lock kill slide. Holds for foot-contact and root/anchor stability gates.

### Unity Root Motion — feet-based root lock · `situational` · docs
**Analog: Bake Into Pose / feet-based root lock kill slide. Holds for root/anchor stability gates.**
Analog: Bake Into Pose / feet-based root lock kill slide. Holds for root/anchor stability gates.
- **For the pipeline:** STUDY-006 Verifier-verified. Spine: motion truth → polish → sheet → verify.
- **Engine:** comfy · **Applies to:** all-motion · **Kind:** technique
- **Output license:** commercial **check** (license: see-source) — STUDY-016 reopen; verified=0 until ACCEPT.
- **Fit:** rig 4/5 · studio 4/5
- **Verify:** STUDY-016 from STUDY-006 Verifier ✅; default verified=0 [no external verdict — not checked]
- **Sources:** [Unity Root Motion — feet-based root lock](https://docs.unity3d.com/Manual/RootMotion.html) — Analog: Bake Into Pose / feet-based root lock kill slide. Holds for root/anchor stability gates.

### Unity Transform rigid weapon-chain hold · `situational` · docs
**Child inherits parent; tip rigidly offset from grip — hold for hand→weapon_grip→weapon_tip checks**
STUDY-037 Analogist Verifier ✅ hold-with-limit.
- **For the pipeline:** STUDY-037 Verifier ✅.
- **Engine:** docs · **Applies to:** all-motion · **Base:** general · **Kind:** technique
- **Output license:** commercial **check** (license: see-source) — STUDY-037 leftover craft deepen; verified=0
- **Fit:** rig 4/5 · studio 4/5
- **Verify:** STUDY-037 deepen; empty ACCEPT. [no external verdict — not checked]
- **Sources:** [Unity Transform](https://docs.unity3d.com/Manual/class-Transform.html) — Parent-child rigid transform hierarchy.

### Optical-flow warping error for temporal coherence · `situational` · · community
**Warping frame N to frame N+1 using estimated optical flow and measuring the pixel-level residual error detects temporal incoherence — AI flicker, ghosting, and motion discontinuities not caught by LPIPS alone.**
Estimate optical flow between frame pairs using RAFT. Warp frame N to frame N+1 using backward warping with the flow field and an occlusion mask. Compute per-pixel L1 residual between the warped prediction and the actual frame N+1. Report mean warping error across the clip. Note: warping error has known limitations — ground-truth video naturally has non-zero warping error due to flow estimation noise and legitimate inter-frame change (Relational Warping Error/RWE subtracts a reference ground-truth baseline to compensate). Treat as a relative comparison metric, not an absolute pass/fail criterion.
- **For the pipeline:** Warping error exceeding baseline provides a motion-coherence signal that complements frame-to-frame LPIPS. Spikes on specific frames pinpoint AI artifact frames for targeted re-fix.
- **Engine:** python · **Applies to:** verify · **Kind:** eval
- **VRAM:** 3
- **Output license:** commercial **conditional** (license: BSD-3-Clause (RAFT code, princeton-vl/RAFT); check current repo for weight license) — RAFT code is BSD-3-Clause. Pre-trained weights from princeton-vl/RAFT GitHub are BSD-3-Clause as of 2024; verify before commercial release. Alternative: use torchvision's built-in RAFT which inherits PyTorch BSD license.
- **License correction (verifier):** RAFT code is MIT-licensed at princeton-vl/RAFT, not BSD-3-Clause. Update claimed_license to 'MIT (RAFT code); weights research-use, check repo for current terms'.
- **Fit:** rig 5/5 · studio 3/5

**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | mean per-pixel warping error (L1, normalized 0–1) |  | relative: flag frames with warping error > 2× clip median | — | custom python: RAFT flow + backward warp + L1 residual |

- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed minimax-m3=confirmed-with-fixes] -> confirmed [license -> commercial_use=conditional] [confirmed by 3 of 3 juror(s) [confirmed, confirmed-with-fixes]]
- **Sources:** [RAFT: Recurrent All-Pairs Field Transforms for Optical Flow](https://arxiv.org/abs/2003.12039) (Zachary Teed, Jia Deng, 2020) — RAFT produces accurate dense optical flow; used as the flow estimator for backward warping in temporal coherence measurement.

### Cross-family vision-LLM QA jury (reasoning-stripped, refute-by-default) · `avoid` · · community
**A jury of 3 non-same-family cloud vision models — with reasoning hidden from other jurors, a strict refute-by-default posture, and 2-model consensus required to pass — catches defects that automated metrics miss, including contextual weapon drift, pose implausibility, and face mutation that survives embedding checks.**
This is a codified version of the studio's existing _concept_vision_qa.py pattern: route each animation clip or suspicious-frame set to a jury of 3 non-Qwen cloud vision models (e.g., Gemini-2.5-Pro as hyper-strict canary, MiniMax-M3, Kimi Vision). Each model receives the frame set plus a defect checklist (weapon drift, foot slide, face mutation, silhouette break, anchor jitter) with instructions to refute by default — assume defective unless evidence is clear. Reasoning is not shown to other jurors. 2-of-3 PASS required for the frame set to proceed. Gemini's solo flag is treated as a soft warning requiring human review even if 2-of-3 pass. Reference: Hidden Clones (arXiv:2603.17111) demonstrates that same-family VLM ensembles produce correlated errors; cross-family is load-bearing for this pattern.
- **For the pipeline:** The QA jury is the final gate before sprite-sheet assembly. Automated metrics pass first; the jury catches semantic defects. This pattern is already proven in the studio's concept pipeline (_concept_vision_qa.py) — the motion-verify lane extends it to animation frame sets.
- **Engine:** custom · **Applies to:** verify · **Kind:** eval
- **VRAM:** 0
- **Output license:** commercial **yes** (license: n/a (cloud API calls; no local weights)) — All three cloud vision APIs (Gemini, MiniMax, Kimi) are commercially available. Check current API ToS for game-asset production use cases.
- **Fit:** rig 5/5 · studio 5/5

**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| Same-family model ensemble produces correlated misses (all miss the same defect) — cross-family is load-bearing |  |  |  |
| Models hallucinate defects on stylized painterly art more than photorealistic; refute-by-default posture must be balanced with art-style context in the prompt |  |  |  |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| qualitative | jury-consensus (2-of-3 PASS) |  | 2-of-3 cloud vision models PASS the defect checklist | — | _concept_vision_qa.py pattern extended to animation frame sets |

- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed-with-fixes minimax-m3=refuted] -> confirmed; not-found x1 [refuted by 1 of 3 juror(s) [confirmed, confirmed-with-fixes, refuted]]
- **Sources:** [Hidden Clones: Exposing and Fixing Family Bias in Vision-Language Model Ensembles](https://arxiv.org/abs/2603.17111) (Anonymous (under review), 2026) — VLM ensembles built from same-family models (sharing architecture, training data, pre-training) produce correlated errors; cross-family diversity is necessary for ensemble gains — directly motivates using non-same-family models in the QA jury. ; [VideoGameQA-Bench: Evaluating Vision-Language Models for Video Game Quality Assurance](https://arxiv.org/abs/2505.15952) (Mrigank Pawagi et al. (asgaardlab), 2025) — VLMs can generate useful bug reports for >50% of glitches in video game QA tasks (GPT-4o: 54% image, 52% video); benchmarks game-asset visual defect detection, validating VLM-as-QA-judge applicability for game production. ; [LLM Juries for Evaluation — Comet blog](https://www.comet.com/site/blog/llm-juries-for-evaluation/) (Comet ML, 2025) — An LLM jury uses multiple models from distinct families; consensus reduces single-model bias and improves evaluation reliability over single-judge approaches.

