# Motion architecture & contracts
_The rig-truth-first doctrine: motion truth -> AI polish -> sprite-sheet export; per-character animation contracts/manifests (views, frame counts, loop flags, anchors, layers); the 3-lane production model; one shared motion cage rendered per-direction, NOT 80 independent images._ · wave 23 · 2026-12-26 · [‹ catalog index](README.md)

21 recipes · 21 recommended · 8 measured-on-rig.

| ↓ | Recipe | Engine | Applies | Evidence | Comm | Rig | Studio | ✓ |
|---|--------|--------|---------|----------|------|-----|--------|---|
| 1 | Bind All 8 Vertices of Groom Cards to Root Midpoint & Guard Godot 4.7 KTX2 sRGB Compensation Behind Opt-In Flag | godot4 | both | ▣ measured | ✅ yes | 5 | 5 | · |
| 1 | Boot ContentPacks via ModuleBootContext in @ai-rpg-engine/modules/host, Break Upward Barrel Cycles with Zero-Dep Leaf Files, & Enforce Shared Edge/Hazard Gates | custom | both | ▣ measured | ✅ yes | 5 | 5 | · |
| 1 | Controlled 4-Arm Wan 2.2 Proxy Relaxation A/B (With Action/Identity Vetoes) + Capability-Negotiated MCP 2026-07-28 Symbolic Handles | comfyui | animation | ▸ reproduced | ✅ yes | 5 | 5 | · |
| 1 | Convert OpenXR Face Tracking <-> 383-D GNM Expressions & Consume quad_uvs_udim (1001-1007) for Single-Atlas glTF/KTX2 | custom | both | primary-source-confirmed | ✅ yes | 5 | 5 | · |
| 1 | Deliver Facet/Armature 3D Assets to Charter Worlds Web Player as Calibrated 8-Dir RGBA WebP Standees (Keep WebGL2 depth:false Core <= 27.5 KiB; Native GLB for Godot/glTF) | blender | sprites | ▸ reproduced | ✅ yes | 5 | 5 | · |
| 1 | Four-Record Cross-Morphology semantic_binding_v1 Architecture (Canon / Binding / Rig-Controls / Performance) | python | both | ▸ reproduced | ✅ yes | 5 | 5 | · |
| 1 | Lazy-Load Modals & Exporters for 65.9% Vite Entry Reduction and Enforce Multi-Tab wf-autosave Collision & 3-Slot Recovery | custom | both | ▣ measured | ✅ yes | 5 | 5 | · |
| 1 | Promote Heterogeneous B-Masked glTF Anisotropy to Spatial ShaderMaterial in Godot 4.7 & Emit Hermetic UE 5.5 Interchange Descriptors | custom | both | ▣ measured | ✅ yes | 5 | 5 | · |
| 1 | Ship One-Call bootContentPack Host, Shared Directed edgeGates, 0-SCC -87.4% Browser Subpaths, Fixed-Point v2 Districts, Headless Simulation CLI, & Opt-In C2 Combat | custom | both | ▣ measured | ✅ yes | 5 | 5 | · |
| 1 | Ship Zero-Dep Wire Envelopes & Pure-TS SHA-256 Revisions in Schema and Layer Opt-In Bounded LRU --workspace Tools in MCP | custom | both | ▣ measured | ✅ yes | 5 | 5 | · |
| 1 | Unwrap Producer-Serialized World Forge ProjectBundle v1 (.wfproject.json), Refuse .wfkit.json Kits, & Gate Asset-Bearing Room Deletions on 3-Way Re-Import | custom | both | ▣ measured | ✅ yes | 5 | 5 | · |
| 2 | 5-Site Synchronized MCP Version Gate, --self-check [--json], & Pure Tag-Push Immutable Releases | python | both | ▣ measured | ✅ yes | 5 | 5 | · |
| 2 | Godot 4 consumption pattern (AnimatedSprite2D + Skeleton2D / Spine runtime) | n/a | godot4-integration | ▸ reproduced | ✅ yes | 5 | 5 | ✓ |
| 2 | Motion cage rendered per direction (8-view orthographic batch) | blender | rig-proxy-lane | ▸ reproduced | ✅ yes | 5 | 5 | ✓ |
| 2 | Per-character animation contract (manifest) | n/a | all-motion | ▸ reproduced | ✅ yes | 5 | 5 | ✓ |
| 2 | Sprite-sheet packing and atlas layout (JSON-hash / row-per-animation) | n/a | all-motion | ▸ reproduced | ✅ yes | 5 | 5 | ✓ |
| 2 | UE5 Paper2D consumption pattern (Sprites + Flipbooks) | n/a | ue5-integration | ▸ reproduced | ⚠ cond | 4 | 4 | ✓ |
| 6 | 3-lane production model (rig-proxy / AI-polish / manual-keyframe) | n/a | all-motion | · community | ✅ yes | 5 | 5 | ✓ |
| 6 | 8-direction consistency strategy (5 unique + 3 mirrored) | n/a | all-motion | · community | ✅ yes | 5 | 5 | ✓ |
| 6 | JRPG frame budget table (idle/walk/attack/hurt/death) | n/a | all-motion | · community | ✅ yes | 5 | 5 | ✓ |
| 6 | Layer separation strategy (body / weapon / shadow / fx) | n/a | all-motion | · community | ✅ yes | 5 | 5 | ✓ |

## Detail

### Bind All 8 Vertices of Groom Cards to Root Midpoint & Guard Godot 4.7 KTX2 sRGB Compensation Behind Opt-In Flag · `recommended` · ▣ measured
**Binding all 8 vertices of each 3-segment GroomBreakupCards ribbon to its root midpoint eliminates per-vertex joint-split card stretching under multi-morphology skeletal animation, and gating Godot 4.7 inverse sRGB compensation for pre-linearized KTX2 color maps behind an opt-in flag preserves stock import fidelity while restoring visual parity on KTX2 runtime GLBs.**
Landed in mcp-tool-shop-org/facet PR #48 (51fe791) and facet v0.14.0 (7600660, tools/runtime_lod_pack.py & tools/godot/facet_gltf_pbr_2027_extension.gd): (1) P4.1 (MIXED — <=3.50 worst-case bound held fixed): Locking all 8 vertices of each 3-segment GroomBreakupCards ribbon to its root midpoint cut groom-card edge stretch from 13.2975 to exact 1.0000 across all 4 animated 60 Hz runtime KTX2 deliverables (warden_hero 19.01 MB / 68 tracks + FACE_PMBANK_v1 1,200 B; arachnid_8leg 16.77 MB / 26 tracks + ARACHNID_PMBANK_v1 1,052 B; obsidian_jackal 14.55 MB / 25 tracks + QUADRUPED_PMBANK_v1 1,280 B; drell_knight 9.57 MB / 21 tracks; 0 NaN/Inf across 16 sampled frames/clip). Body stretch held p95=1.1737-1.4453 (p99=1.7970-2.9291), while <0.5% topological Dual-Contouring crevice bridge micro-edges measured 8.0955-18.3625 (failing <=3.50, disclosed unaltered alongside Slice 4 high-poly HeroBody max=57.195); and (2) P5.1 (CONFIRMED): Live Godot 4.7-stable (5b4e0cb0f) Vulkan rendered a 1600x900 30 fps 120-frame H.264 .mp4 (3,462,782 B, SHA-256 126d0760...) with a 360x360 Warden 60Hz JALI Speech PiP inset, a 4x4 temporal phase sheet (85ca03e4...), and a 3-arm KTX2 sRGB honesty sheet (3aabc926...) contrasting lossless PNG Arm A, stock uncompensated KTX2 Arm B, and opt-in compensate_ktx2_srgb=true Arm C (13 compensated sRGB textures on warden_hero, 3 on obsidian_jackal; default remains false).
- **For the pipeline:** Always transfer skin weights onto groom breakup cards by root midpoint rather than per-vertex nearest surface, keep Godot 4.7 KTX2 sRGB compensation opt-in and explicitly labeled in proof banners, and audit p95/p99 alongside worst-case crevice bridge stretch.
- **Engine:** godot4 · **Applies to:** both · **Base:** n/a · **Kind:** workflow
- **Seed:** deterministic · **Runs:** 1 · **Tuning budget:** $0.00 · **VRAM:** 4
- **Variance:** Live Godot 4.7-stable Vulkan 4-character 120-frame .mp4 + 3-arm KTX2 sRGB honesty sheet + T138 hermetic Godot tests.
- **Validated under:** Godot 4.7-stable (5b4e0cb0f) Vulkan + mcp-tool-shop-org/facet PR #48 (51fe791) / v0.14.0 (7600660).
- **Output license:** commercial **yes** (license: MIT) — MIT GDScript GLTFDocumentExtension and Python runtime packer.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| groom_card_root_lock_and_ktx2_optin | 8-vertex GroomBreakupCards root-midpoint skin lock (stretch=1.0000); FacetGltfPbr2027Extension.compensate_ktx2_srgb=false default (opt-in linear_to_srgb LUT on FORMAT_RGB8/RGBA8 KTX2 color roles only) contract | ● | Leaves linear normal, ORM, anisotropy, iridescence, and roughness KTX2 maps untouched. |


**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| Fur/hair breakup cards stretch 10x+ across hip/shoulder joints during locomotion, or Godot 4.7 KTX2 characters render overly dark compared to lossless PNG masters. | Per-vertex nearest-surface weight transfer binds card roots and tips to different limbs, and stock Godot 4.7 modules/ktx pre-linearizes KHR_DF_TRANSFER_SRGB UASTC textures into 8-bit FORMAT_RGBA8. | Bind all 8 vertices of each breakup card to its root midpoint in transfer_skin_weights_to_attachment_meshes, and opt into compensate_ktx2_srgb=true (or use <25 MB lossless PNG runtime masters) in Godot 4.7. | groom_card_root_lock_and_ktx2_optin |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | e79-p4-p51-animated-godot47-vulkan-and-ktx2-honesty | 4 animated KTX2 GLBs <25 MB (19.01/16.77/14.55/9.57 MB), 68/26/25/21 tracks, 0 NaN/Inf, groom stretch 1.0000, body p95 1.1737-1.4453 (P4.1 MIXED: <0.5% crevice edges 8.0955-18.3625 >3.50); 1600x900 30 fps .mp4 (3,462,782 B) | 0 NaN/Inf, clip_count>=1, duration>=1.0 s, 1280x720+ 30 fps >=90f MP4, unaltered MIXED reporting | ✓ | Live Godot 4.7-stable Vulkan 120-frame 4-character showcase + 3-arm KTX2 sRGB honesty sheet + T138 |

- **Best for:** Drive <25 MB animated multi-morphology + JALI KTX2 characters in Godot 4.7 Vulkan without groom-card stretch or silent sRGB distortion (production, fit 5)
- **Verify:** Primary-source audit against <workspace>/facet E79 report, Amendment 2, and tools/godot/facet_gltf_pbr_2027_extension.gd at 7600660. [no external verdict — not checked]
- **Sources:** [mcp-tool-shop-org/facet PR #48 (E79 Slice 5, commit 51fe791)](https://github.com/mcp-tool-shop-org/facet/pull/48) — Implements 8-vertex card-root skin transfer, opt-in Godot 4.7 compensate_ktx2_srgb, and live Vulkan 4-character dogfood.

### Boot ContentPacks via ModuleBootContext in @ai-rpg-engine/modules/host, Break Upward Barrel Cycles with Zero-Dep Leaf Files, & Enforce Shared Edge/Hazard Gates · `recommended` · ▣ measured
**A canonical ContentPack host must pass a context-rich ModuleBootContext (preserving applyContentPack for overlays and verifying pristine manifest.contentHash pre-hydration), sever upward value imports into cyclic world/strategy modules so ESM subpath exports actually tree-shake in browser hosts, and enforce directed exit conditions plus hazard passability through one shared movement helper rather than player-only move handlers.**
Cross-examining ai-rpg-engine v4.1.1 (0f59a9b) exposed three architectural traps that naive host/subpath specs miss: (1) zero-arg () => EngineModule factories cannot instantiate parameterized modules (createDialogueCore(dialogues), createProgressionCore({ trees })) or shared buildCombatStack wrappers, and deprecating applyContentPack() breaks overlay workflows — so @ai-rpg-engine/modules/host exposes bootContentPack(pack, options) with ModuleBootContext, pre-hydration FIPS 180-4 contentHash check, BUILTIN_INTENT_PROFILES resolution, and Engine-scoped encounter/hazard/quest registries (fixing intake.ts:909-918 rollback leaks into process-global Map<gameId, ...>); (2) packages/modules/package.json already sets sideEffects: false, yet Charter Worlds pulls a 443 kB lazy RPG chunk because traversal-core.ts:8,10, dialogue-core.ts:18, trade-core.ts:54, and crafting-recipes.ts:27 import upward into a 38-file (1,042 KB) 4-way cycle (move-advisor <-> opportunity-resolution <-> player-leverage <-> world-tick), requiring extraction of zero-dep state-keys.ts + combat-role-data.ts alongside named subpath exports; and (3) enforcing gates only in traversal-core's move verb leaves bypasses in combat-core disengageHandler (:557-577), npc-agency zone-change, and followerProfile while leaving hazardBlocksEntry() (hazard-interpreter.ts:198-220) with zero callers.
- **For the pipeline:** Keep condition-eval.ts in @ai-rpg-engine/modules (never dragging module namespaces into @ai-rpg-engine/core), route all entity zone transitions through one shared movement/gating primitive over ZoneState.edgeGates + entryGate + hazardBlocksEntry(), preserve legacy neighbors-only tick-0 state hashes when no authored edge conditions exist, and measure real Vite/Rollup chunk sizes in CI.
- **Engine:** custom · **Applies to:** both · **Base:** n/a · **Kind:** workflow
- **Seed:** deterministic · **Runs:** 1 · **Tuning budget:** $0.00 · **VRAM:** 0
- **Variance:** Static TypeScript AST/import-graph trace and exact path:line verification across 31 packages + templates/starter at tag v4.1.1 (0f59a9b).
- **Validated under:** ai-rpg-engine v4.1.1 (0f59a9b), world-forge v5.3.0 (f3b4eb0), charter-worlds v1.0.0-rc.2 (63bd5e6).
- **Output license:** commercial **yes** (license: MIT) — MIT-licensed TypeScript across ai-rpg-engine, world-forge, and charter-worlds.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| cycle_breaker_leaf_extractions | extract zero-dependency state-keys.ts (~3 KB) and combat-role-data.ts (~4 KB) before adding named ESM subpath exports architecture | ● | Severs the 5 upward value imports dragging basic exploration modules into the 38-file 1,042 KB world-tick/leverage cycle. |
| shared_zone_transition_gate | enforce ZoneState.edgeGates + ZoneState.entryGate + hazardBlocksEntry() across player move, combat disengage, NPC zone-change, and follower movement guard | ● | Closes non-player movement bypasses while preserving tick-0 stateHash on legacy neighbors-only worlds. |


**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| Adding named exports subpaths to @ai-rpg-engine/modules with sideEffects: false fails to reduce browser player bundle size below ~443 kB. | crafting-recipes.ts:27, traversal-core.ts:8,10, dialogue-core.ts:18, and trade-core.ts:54 hold value imports into world-tick, move-advisor, and player-leverage, which form a 38-file 4-way cyclic cluster. | Extract shared string constants (HEAT_KEY, district/rumor keys) into zero-dependency state-keys.ts and pure role data into combat-role-data.ts so leaf subpaths carry zero upward imports. | cycle_breaker_leaf_extractions |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | upward-supercluster-imports-from-exploration-leaf-modules | 5 upward cycle-entering imports identified in v4.1.1 across 38-file (1,042 KB) cluster | 0 upward imports from leaf exploration subpaths into world-tick/move-advisor/opportunity-resolution/player-leverage | ✓ | Static import-graph audit of packages/modules/src/*.ts (0f59a9b -> v4.2.0 target) |

- **Best for:** Canonical standalone ContentPack boot and <60 kB browser module tree-shaking across CLI, Sidecar, World Forge, and Charter Worlds (production, fit 5)
- **Verify:** Verified against live ai-rpg-engine v4.1.1 (0f59a9b) source before v4.2.0 dogfood-swarm execution. [no external verdict — not checked]
- **Sources:** [mcp-tool-shop-org/ai-rpg-engine packages/content-schema/src/intake.ts & packages/modules/src/traversal-core.ts (v4.1.1, 0f59a9b)](https://github.com/mcp-tool-shop-org/ai-rpg-engine/releases/tag/v4.1.1) — Verifies tick-0 unconditional placement, dropped per-edge exit conditions, uncalled hazardBlocksEntry(), and 38-file upward module cycle.

### Controlled 4-Arm Wan 2.2 Proxy Relaxation A/B (With Action/Identity Vetoes) + Capability-Negotiated MCP 2026-07-28 Symbolic Handles · `recommended` · ▸ reproduced
**Diffusion proxy video must be evaluated as a vetoable motion proposal across controlled 4-arm relaxation experiments (known camera intrinsics remove calibration ambiguity, not diffusion body-scale/identity drift), while MCP 2026-07-28 tools negotiate tasks (Beta) and ui (Stable) extensions over ~1,200-token symbolic handles.**
Relaxing Wan 2.2 control conditioning (--keypose-stride / --extremity-relax on WanAnimateToVideo or moderated high-noise-only depth on Wan2.2-VACE-Fun-A14B across the 4n + 1 49/81/121-frame lattice) is a falsifiable hypothesis rather than guaranteed ground truth: known Blender camera intrinsics K remove camera-calibration ambiguity, NOT diffusion-altered character proportions, depth, or action timing (VideoPhy, Bansal et al. 2024; armature E14). Evaluate proxy relaxation across 4 controlled arms (A: rough block; B: unrelaxed proxy lift; C: relaxed pose sticks; D: MoE soft-depth taper) with pre-registered seeds and spend ceilings; veto fluidity gains and fall back to the rough block whenever action-event timing, contact precision, or costume identity degrades. Require BOTH full-size 4-angle stills (FRONT/BACK/LEFT/RIGHT + glb_clip_scanner.py reloaded-GLB All-Parts triangle scan) and motion video playback (per E14). On the agent surface, ship armature-mocap-mcp last using explicit MCP 2026-07-28 protocol-version capability negotiation (io.modelcontextprotocol/tasks is Beta; io.modelcontextprotocol/ui MCP Apps is Stable — always include complete non-UI structuredContent/text fallbacks), report READY/NOT_READY evidence in mocap_health_check, and declare NAMED_COMPENSATORS on every file-writing tool.
- **For the pipeline:** Gate Wan 2.2 proxy relaxation on 4-arm A/B action-timing and identity vetoes with rough-block fallback on uncertain windows, mandate glb_clip_scanner.py + 4-angle stills + motion video on every compile, declare NAMED_COMPENSATORS on writers, and negotiate MCP 2026-07-28 tasks (Beta) / ui (Stable) capabilities cleanly.
- **Engine:** comfyui · **Applies to:** animation · **Base:** n/a · **Kind:** workflow
- **Seed:** deterministic · **Runs:** 1 · **Tuning budget:** $0.00 · **VRAM:** 8-24
- **Variance:** Deterministic specification audit cross-checked against MCP 2026-07-28 changelog & Extensions Registry, VideoPhy (arXiv:2406.03520), Gopalakrishnan et al. 2019 (NPSS), and armature E14 + Sprint 91 contracts.
- **Validated under:** Wan 2.2 Apache-2.0 4n+1 lattice (49/81/121 frames) + MCP 2026-07-28 stateless specification & extension registry.
- **Output license:** commercial **yes** (license: Apache-2.0) — Wan 2.2 (Apache-2.0), MCP 2026-07-28 (MIT/Apache-2.0). Optional LTX-2.x requires >=$10M revenue-cap & AI-disclosure receipt; HunyuanVideo 1.5 remains excluded on EU/UK/KR regional restrictions.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| mcp_extension_capability_negotiation | io.modelcontextprotocol/tasks (Beta) + io.modelcontextprotocol/ui (Stable) with mandatory non-UI structuredContent fallback protocol | ● | Stable spec status does not guarantee universal host rendering across CLI or IDE MCP clients. |
| mandatory_dailies_and_zero_clip_gate | glb_clip_scanner.py reloaded-GLB scan + 4-angle (FRONT/BACK/LEFT/RIGHT) full-size stills + synchronized motion video gate | ● | E14 proved motion and stills expose different failures; Sprint 91 proved single-angle previews hide 68-309 clipping triangles. |


**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| Relaxed Wan 2.2 proxy video looks smoother than the rough block (better LDLJ) while missing the intended sword strike beat, altering limb proportions, or drifting off character canon. | Treating diffusion output as physical ground truth and auto-approving on smoothness metrics (LDLJ rewards over-smoothing, and known render camera K does not lock diffusion body scale). | Run 4-arm controlled A/B checks measuring action-event timing, end-effector paths, contacts, and character identity; veto corrupted segments back to the rough block and keep LDLJ/NPSS strictly diagnostic. | mandatory_dailies_and_zero_clip_gate |
| CLI or headless MCP host drops ui://armature/proc-inspector responses or fails tasks/get calls when extension capabilities were assumed rather than negotiated. | Assuming every MCP 2026-07-28 client implements Beta tasks or Stable ui iframe rendering without checking _meta['io.modelcontextprotocol/clientCapabilities']. | Inspect clientCapabilities per request, fall back cleanly to synchronous/handle responses and complete non-UI structuredContent + text summaries, and declare NAMED_COMPENSATORS on all file writers. | mcp_extension_capability_negotiation |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | controlled-4arm-proxy-veto-and-reloaded-glb-zero-clip | Tokenizer-measured ~1,200 symbolic tokens vs >110k raw frame tokens; 0 external non-adjacent deformed-triangle intersections; non-UI MCP fallback verified | 0 action-timing/identity regressions, 0 external poke-through triangles across FRONT/BACK/LEFT/RIGHT + motion video | ✓ | 4-arm proxy A/B + glb_clip_scanner.py reloaded-GLB audit + tokenizer-measured ProceduralMotionSpec payload |

- **Best for:** Falsifiable Wan 2.2 proxy motion-proposal pipeline and capability-negotiated MCP 2026-07-28 symbolic handles (production, fit 5)
- **Verify:** Primary-source verified against MCP 2026-07-28 changelog & Extensions Registry, VideoPhy (arXiv:2406.03520), Gopalakrishnan et al. 2019, and armature Sprint 91 / E14 rules; awaiting external verdict sweep per readouts policy. [no external verdict — not checked]
- **Sources:** [Model Context Protocol 2026-07-28 Specification Changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog) — Defines stateless session architecture, JSON Schema 2020-12 structuredContent validation, server/discover, and explicit handle passing. ; [Model Context Protocol Extensions Overview (Tasks Beta & MCP Apps Stable)](https://modelcontextprotocol.io/extensions/overview) — Specifies Beta vs Stable extension lifecycle and per-request _meta['io.modelcontextprotocol/clientCapabilities'] negotiation. ; [VideoPhy: Evaluating Physical Commonsense for Video Generation](https://arxiv.org/abs/2406.03520) (H. Bansal et al., 2024) — Demonstrates that video-diffusion visual appeal diverges from physical plausibility and semantic action adherence, requiring separate evaluation. ; [A Neural Temporal Model for Human Motion Prediction (NPSS)](https://arxiv.org/abs/1809.03036) (A. Gopalakrishnan, A. Mali, D. Kifer, C. L. Giles, A. G. Ororbia, 2019) — Introduces Normalized Power Spectrum Similarity (NPSS) frequency-domain diagnostic for rhythmic motion evaluation.

### Convert OpenXR Face Tracking <-> 383-D GNM Expressions & Consume quad_uvs_udim (1001-1007) for Single-Atlas glTF/KTX2 · `recommended` · primary-source-confirmed
**GNM v4.0 shares its 383-D expression space 1:1 between GNM Head and GNM Body with bidirectional OpenXR XR_ANDROID_face_tracking conversion, while requiring separate handling for Body's 100-D residual face identity slice and mandatory quad_uvs_udim / triangle_uvs_udim (1001-1007) consumption to avoid overlapping legacy [0,1]^2 UVs in single-atlas glTF/KTX2 pipelines.**
Primary-source scout (ho-20261226-1597e8) of google/GNM gnm/shape/conversion/README.md and README_BODY.md: (1) Expression interop: GNM Body shares all 383 expression dims 1:1 with GNM Head (100 L eye + 100 R eye + 150 lower face + 32 tongue + 1 pupil), and gnm.shape.conversion.openxr converts bidirectionally between OpenXR XR_ANDROID_face_tracking weights and 383-D PCA via LiteRT pca_to_openxr, regularized least-squares openxr_to_pca, and EyeLookConverter; (2) Identity basis boundary: GNM Head's 253-D standalone identity vector cannot plug directly into GNM Body's 100-D residual face_000..099 slice (which is residual to skel_* + body_*); and (3) Mandatory UDIM 1001-1007 layout: GNM Body maps 6 components across 7 Mari/OpenUSD UDIM tiles (1001 skin 31,750 v / 31,748 quads; 1002/1004 L/R eye interior 385 v; 1003/1005 L/R cornea 386 v; 1006 teeth/gums 2,880 v; 1007 tongue 933 v). Legacy quad_uvs / triangle_uvs overlap inside [0,1]^2 across components; single-atlas glTF/KTX2 pipelines in facet must read quad_uvs_udim / triangle_uvs_udim and repack or split per-tile materials.
- **For the pipeline:** Transfer 383-D expressions (or OpenXR weights) freely between GNM Head and GNM Body, never feed Head's 253-D identity vector into Body's residual face_* slice, and always consume quad_uvs_udim / triangle_uvs_udim (1001-1007) when ingesting GNM Body into facet.
- **Engine:** custom · **Applies to:** both · **Base:** gnm-v4 · **Kind:** workflow
- **Seed:** deterministic · **Runs:** 1 · **Tuning budget:** $0.00 · **VRAM:** 0
- **Variance:** Primary-source inspection of google/GNM conversion/README.md, README_BODY.md, and arXiv:2607.23687.
- **Validated under:** google/GNM 3.0.0 & gnm-v4 (2026-12-26).
- **Output license:** commercial **yes** (license: Apache-2.0) — Apache-2.0 conversion tooling and weights.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| gnm_udim_1001_1007_and_openxr_contract | 7 UDIM tiles: 1001 skin (31,750v), 1002/1004 L/R eye interior (385v), 1003/1005 L/R cornea (386v), 1006 teeth/gums (2,880v), 1007 tongue (933v); consume quad_uvs_udim/triangle_uvs_udim; 383-D expr = 100L+100R+150lower+32tongue+1pupil contract | ● | Never plug GNM Head 253-D identity into GNM Body 100-D residual face_* slice. |


**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| Teeth, tongue, sclera, and cornea textures overwrite body skin texels in single-atlas glTF/KTX2 bakes, or transferred GNM Head identity vectors distort GNM Body faces. | Reading overlapping legacy [0,1]^2 quad_uvs/triangle_uvs instead of quad_uvs_udim/triangle_uvs_udim, or passing 253-D GNM Head identity into GNM Body's 100-D residual face_* basis. | Always ingest quad_uvs_udim/triangle_uvs_udim (1001-1007) with per-tile material splitting or atlas repacking, and share only 383-D expression vectors across Head and Body. | gnm_udim_1001_1007_and_openxr_contract |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| audit | gnm-v4-openxr-and-udim-contract-audit | OpenXR LiteRT/RLS bidirectional 383-D conversion, 253-D vs 100-D identity separation, and 7-tile 1001-1007 UDIM vertex counts confirmed | Zero UV overlap assumptions and explicit identity/expression compatibility boundary | ✓ | Primary-source conversion/README.md and README_BODY.md inspection |

- **Best for:** Bridge OpenXR face tracking to GNM 383-D expressions and prevent UV overlap when ingesting GNM UDIMs into glTF (production, fit 5)
- **Verify:** Primary-source R&D scout ho-20261226-1597e8 against google/GNM conversion/README.md and README_BODY.md. [no external verdict — not checked]
- **Sources:** [google/GNM gnm/shape/conversion/README.md](https://github.com/google/GNM/blob/main/gnm/shape/conversion/README.md) — Documents bidirectional OpenXR XR_ANDROID_face_tracking <-> 383-D PCA conversion via LiteRT pca_to_openxr, RLS openxr_to_pca, and EyeLookConverter. ; [GNM Head: A Generative aNthropometric Model of the human head (arXiv:2607.23687)](https://arxiv.org/abs/2607.23687) — Foundational anthropometric head model paper for GNM Head.

### Deliver Facet/Armature 3D Assets to Charter Worlds Web Player as Calibrated 8-Dir RGBA WebP Standees (Keep WebGL2 depth:false Core <= 27.5 KiB; Native GLB for Godot/glTF) · `recommended` · ▸ reproduced
**Charter Worlds' WebGL2 3DGS player runs with depth: false and 4,096-bucket standee slice interleaving at 26.71 KiB gz9 (814 B below the 27.50 KiB gate), so Facet/Armature 3D characters and props should ship to the Web Player as azimuth-calibrated 8-direction RGBA WebP standees (0 B browser GLB/.pmbank tax) while packaging validated .glb files for proven native targets (Godot 4, glTF/Blender).**
Live charter-worlds v1.0.0-rc.1 (63b2564) initializes WebGL2 in src/client/splat-renderer.ts (L528-534, 608-610) with { depth: false } and gl.disable(gl.DEPTH_TEST), interleaving y-billboard standees across 4,096 CPU view-depth buckets inside a 27,346 B (26.71 KiB gz9) core bundle capped at 28,160 B (27.50 KiB). Writing Gaussian mean center depth across entire EWA splat quads to hardware-occlude skinned GLB meshes creates semi-transparent halo/intersection artifacts and breaks KHR_materials_transmission ordering, while porting armature's five distinct FP16/CRC32 .pmbank binary codecs (1,584 B humanoid, 1,052 B arachnid, 1,280 B quadruped, 1,184 B serpent, 1,408 B winged) or falling back to len(raw)//4 fabricates ABI receipts. Instead: (1) validate the Facet GLB (rejecting external URIs and recording charter_preflight.py + pipeline_stack_audit.py --manifest hashes under additive cw_schema_version = '1.0' MeshAssetRef fields); (2) render 8-direction orthographic RGBA views via armature render_turnaround.py in a shell:false isolated subprocess requiring Armature's explicit success sentinel and manifest SHA-256s; (3) calibrate the 8-frame camera azimuth permutation against Charter's atan2(-dx, -dz) - facingYaw selector using an asymmetric front-marked fixture and derive true worldHeightMeters/worldWidthMeters from preflight extents rather than human defaults; and (4) encode WebP standees for the Web Player (0 B GLB download) while packaging standard .glb clips (gltf_multiclip_baker.py) for Godot 4 and glTF/Blender.
- **For the pipeline:** Do not bump cw_schema_version from '1.0', do not enable naive Gaussian-center hardware depth testing in splat-renderer.ts, and do not port .pmbank binary ABIs into browser JS; calibrate Armature's 8-direction turnaround permutation on an asymmetric fixture and serve WebP standees on Web + standard .glb on proven native targets.
- **Engine:** blender · **Applies to:** sprites · **Base:** n/a · **Kind:** workflow
- **Seed:** deterministic · **Runs:** 1 · **Tuning budget:** $0.00 · **VRAM:** 0-8
- **Variance:** Deterministic source inspection across charter-worlds 63b2564, facet v0.12.3, and armature v0.11.0.
- **Validated under:** Live <workspace>/charter-worlds/charter-worlds src/client/splat-renderer.ts:525-615, src/shared/glb-writer.ts:22, src/server/engine-exporter.ts:171-173, and dist/player bundle budget.
- **Output license:** commercial **yes** (license: MIT) — MIT pipeline code across charter-worlds, facet, and armature.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| standee_azimuth_permutation_calibration | derive 8-view turn_0..turn_7 permutation on an asymmetric front-marked fixture against toCameraYaw = atan2(-dx, -dz) - facingYaw permutation | ● | Armature camera azimuth order and source-mesh forward axis do not automatically match Charter's relativeYaw layer index. |
| additive_contract_version_preservation | keep CW_SCHEMA_VERSION = '1.0' and WalkWorldProject 1.x jitless passthrough; omit unused GLBs from Web Player exports contract | ● | Prevents breaking existing v0.9-v1.0.0-rc.1 readers and avoids blowing the 28,160 B gz9 core player budget. |


**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| Enabling gl.DEPTH_TEST with Gaussian center depth to composite skinned GLBs inside splat-renderer.ts creates ragged cutout halos around splats, breaks glass transmission, and overflows the 27.50 KiB player budget. | Each 2D EWA Gaussian quad covers an anisotropic footprint around its mean; assigning center depth across the whole quad turns soft alpha fringes into hard depth occluders in a renderer explicitly built with depth: false. | Keep 4,096-bucket standee interleaving primary for the Web Player, omit GLBs from Web exports, and study order-independent or stochastic hybrid 3DGS/mesh occlusion in an isolated R&D spike. | additive_contract_version_preservation |
| Imported 8-direction Armature turnaround standee faces backward or mirrors left/right when orbited in Charter Worlds, or silently ingests a partial Blender render. | Assuming turn_0..turn_7 matches atan2(-dx, -dz) - facingYaw without an asymmetric calibration fixture, or checking Blender exit code 0 without verifying Armature's success sentinel and manifest SHA-256s. | Require Armature's success sentinel + manifest hash verification in a shell:false runner and lock the 8-view permutation via an asymmetric front/left-marked calibration fixture across WebGL2 and Canvas2D. | standee_azimuth_permutation_calibration |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | webgl2-player-core-budget-and-8dir-bearing-accuracy | Core player remains <= 27,346 B gz9 (<= 28,160 B ceiling), 0 B GLB downloaded on Web Player, 8/8 cardinal+diagonal bearings select calibrated view | <= 28,160 B gz9 core player + 8/8 bearing match + 0 external GLB URIs | ✓ | dist/player gzip -9 byte gate + 8-bearing asymmetric turnaround camera-orbit assertion |

- **Best for:** Zero-Web-bloat 3D character/prop delivery from Facet and Armature into Charter Worlds Web Player and Godot/glTF exports (production, fit 5)
- **Verify:** Primary-source verified directly against charter-worlds 63b2564 splat-renderer.ts, glb-writer.ts, engine-exporter.ts, facet v0.12.3, and armature v0.11.0; awaiting external verdict sweep per readouts policy. [no external verdict — not checked]
- **Sources:** [charter-worlds/charter-worlds src/client/splat-renderer.ts & src/shared/glb-writer.ts](https://github.com/charter-worlds/charter-worlds) — Initializes WebGL2 with depth: false and gl.disable(gl.DEPTH_TEST) for 4,096-bucket standee interleaving, and freezes CW_SCHEMA_VERSION = '1.0' for additive spatial markers. ; [mcp-tool-shop-org/armature render_turnaround.py & gltf_multiclip_baker.py](https://github.com/mcp-tool-shop-org/armature) — Emits orthographic shared-scale RGBA turnarounds with alpha/distinct-view gates, success sentinels, and manifest hashes alongside standard glTF animation clips.

### Four-Record Cross-Morphology semantic_binding_v1 Architecture (Canon / Binding / Rig-Controls / Performance) · `recommended` · ▸ reproduced
**Decoupling Canon, persistent (mesh, prim, tri, uvw) Semantic Binding, Rig/Control Mapping, and Performance Profile allows MediaPipe 478 to serve as the human adapter while generalizing retopology, UVs, camera planning, assembly sockets, diagnostics, and LODs across monsters, robots, and props.**
Instead of hardwiring a 478-point human facial schema into core 3D meshing tools, semantic_binding_v1 defines a versioned, hash-pinned surface-binding sidecar storing Points, Curves, Regions, Frames, Axes, and Controls bound persistently to (mesh, primitive, triangle_index, barycentric_uvw) plus local rest frames (Sumner & Popovic 2004). It tracks provenance distinctly (detected, derived, imported, manual, unresolved) alongside explicit absent/not_applicable/unobserved/unknown states and manual/import recovery for stylized domains (Cheng et al. 2024). Four adapter families share the exact same binding schema: (1) Human/Near-Human (MediaPipe 478 + muscle-line morphs + weighted TMJ jaw + split eyeball spheres + VRM 1.0 adapter), (2) Monster/Creature (custom eye/mouth/mandible/beak/tentacle packs + QUADB01/SERPB01/WINGB01 skeletal/morph controls), (3) Robot/Mech (SDFormat-style rigid parent/child frames, revolute hinges, prismatic sliders, pistons, optical sensors, emissive intensities; zero soft-tissue morphs), and (4) Prop/Vehicle/Architecture (grip, holster, wheel-axle, door, and modular socket frames). Beyond animation, semantic_binding_v1 drives pre-rig adaptive retopology, seam-safe UVs and focal texel density, semantic camera planning, cross-class clearance/collision diagnostics, and control-preserving LOD decimation.
- **For the pipeline:** Implement semantic_binding_v1 and prove generalization across 1 humanoid hero, 1 creature manual pack, 1 rigid robot hinge, and 1 prop grip/socket before expanding human facial morph tiers from 6 to 32/60.
- **Engine:** python · **Applies to:** both · **Base:** n/a · **Kind:** pipeline
- **Seed:** deterministic · **Runs:** 1 · **Tuning budget:** $0.00 · **VRAM:** 0
- **Variance:** Deterministic schema and specification synthesis verified against facet v0.12.3 (fd7b708), Sumner & Popovic 2004, SDFormat kinematics, and VRM 1.0.
- **Validated under:** facet v0.12.3 (fd7b708) pure-Python GLB pipeline + armature v0.11.0 imported_sites / multimorph_mocap contracts.
- **Output license:** commercial **yes** (license: Apache-2.0) — Pure Apache-2.0 / MIT schema and specifications (SDFormat Apache-2.0, VRM 1.0 MIT/CC-BY, MediaPipe Apache-2.0).
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| surface_anchor_representation | (mesh, primitive, triangle_index, barycentric_uvw) + rest_frame contract | ● | Survives pose deformation and primitive splits unlike raw world-space XYZ landmark lists. |
| provenance_enum | detected / derived / imported / manual / unresolved enum | ● | Never collapse detector raycasts or imported manual sites into undifferentiated MEASURED anatomy. |


**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| Stylized chibi heroes, helmeted guards, or multi-eyed creatures either halt facial rigging completely or receive hallucinated human mouth morphs across armor visors and snouts. | Assuming 'zero manual annotation' from a real-human selfie detector across stylized proportions (StylizedFacePoint domain shift) or non-humanoid morphologies without applicability screening and manual/import fallback. | Run archetype applicability screening first, support supplied head ROIs and manual/imported semantic_binding_v1 packs, and route robots/props to rigid frame/axis controls. | provenance_enum |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | cross-morphology-schema-coverage | 4 decoupled records + 6 typed primitives (points, curves, regions, frames, axes, controls) | Zero human-only required fields in core semantic_binding_v1 schema | ✓ | Stage 3 generalization gate across 4 asset families (humanoid, creature, robot hinge, prop socket) |

- **Best for:** Unified persistent surface-binding contract for humanoids, creatures, robots, and props (production, fit 5)
- **Verify:** Primary-source verified against Sumner & Popovic 2004, Cheng et al. 2024, SDFormat kinematics spec, VRM 1.0 spec, and facet v0.12.3; awaiting external verdict sweep per readouts policy. [no external verdict — not checked]
- **Sources:** [Deformation Transfer for Triangle Meshes](https://people.csail.mit.edu/sumner/research/deftransfer/) (R. W. Sumner, J. Popovic, 2004) — Establishes triangle-level correspondence rather than raw marker XYZ lists as the durable deformation-transfer substrate. ; [StylizedFacePoint: Annotated Dataset and Landmark Detection for Stylized Faces](https://doi.org/10.1145/3664647.3680984) (Z. Cheng, Y. Ma, Y. Pan, 2024) — Demonstrates domain shift of real-human facial detectors on stylized character geometry, motivating calibrated automation plus manual/import recovery. ; [SDFormat Specification — Model Kinematics](https://sdformat.org/tutorials/specification/spec_model_kinematics/) — Defines typed parent/child links, explicit frames, joint axes, and limits appropriate for rigid robots, mechs, vehicles, and props. ; [VRM Consortium VRMC_vrm-1.0 Specification](https://github.com/vrm-c/vrm-specification/tree/master/specification/VRMC_vrm-1.0) — Reference adapter pattern mapping domain-specific humanoid bones, gaze, and expressions onto standard glTF 2.0 primitives.

### Lazy-Load Modals & Exporters for 65.9% Vite Entry Reduction and Enforce Multi-Tab wf-autosave Collision & 3-Slot Recovery · `recommended` · ▣ measured
**Splitting runtime modal layers and exporter imports drops complex browser studio editors below Vite's 500 kB chunk ceiling (-65.9%), while ADR-0001 multi-tab wf-autosave collision detection, 3-slot recovery history, and raw-rescue export prevent silent work loss across browser tabs.**
Shipped in @world-forge/editor@5.4.0 (PR #112 dd5152e): lazy-loading ModalLayer.tsx and exporter entry points cut the main Vite bundle by 65.9% (1,333.79 kB -> 454.87 kB, 117.52 kB gzip; all chunks < 500 kB, zero Vite warnings). Paired with HTML5 AssetPanel -> Canvas drag-and-drop (application/x-wf-asset, Ctrl+Z undoable), live ScenePreview thumbnails + MissingAssetNotice repair prompts, pointer-free keyboard authoring (+ New Zone, + New Spawn, numeric X/Y/W/H grid inputs, prefers-reduced-motion), mounted LAYOUT_TEMPLATES / DIALOGUE_TEMPLATES / batchPlaceEntities, and hardened multi-tab persistence (docs/adr/0001-browser-persistence-and-recovery-contract.md, 3-slot recovery history restoration, cross-tab wf-autosave collision detection & takeover, raw-rescue download, resetWorkspaceForProjectSwitch). Verified across 50/50 Playwright Chromium E2E specs and shipcheck audit (28/28).
- **For the pipeline:** Code-split runtime modal/exporter trees rather than static type imports, pair keyboard-first spatial forms with canvas interaction, and codify cross-tab storage collision and recovery rules in an explicit ADR.
- **Engine:** custom · **Applies to:** both · **Base:** n/a · **Kind:** workflow
- **Seed:** deterministic · **Runs:** 1 · **Tuning budget:** $0.00 · **VRAM:** 0
- **Variance:** 50/50 Playwright Chromium E2E specs (1280x720) + 4,330 Vitest + 28/28 shipcheck audit green.
- **Validated under:** mcp-tool-shop-org/world-forge @world-forge/editor@5.4.0 (dd5152e, PR #112).
- **Output license:** commercial **yes** (license: MIT) — MIT-licensed React/Vite browser studio editor.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| vite_chunk_budget | 454.87 kB main entry (117.52 kB gzip, -65.9% from 1,333.79 kB); all chunks < 500 kB via lazy ModalLayer + exporters kilobytes | ● | Zero Vite chunk-size warnings. |
| persistence_recovery_contract | ADR-0001: 3-slot recovery history, cross-tab wf-autosave collision detection & takeover, raw-rescue download, resetWorkspaceForProjectSwitch contract | ● | Prevents silent loss or stale cross-project state leakage. |


**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| Opening the editor in two tabs silently overwrites autosave state or leaks old project modals across switches. | Unversioned localStorage writes without cross-tab ownership checks or centralized project-switch state resets. | Implement cross-tab wf-autosave collision detection with explicit takeover, 3-slot history restore, raw-rescue download, and resetWorkspaceForProjectSwitch. | persistence_recovery_contract |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | vite-bundle-size-and-playwright-e2e-suite | 454.87 kB main chunk (-65.9%, 117.52 kB gzip, 0 warnings); 50/50 Playwright E2E specs pass | <500 kB all chunks + 100% Playwright E2E pass | ✓ | Vite production build + npm run test:e2e (Playwright Chromium 1280x720) |

- **Best for:** Sub-500 kB Vite studio editor delivery with pointer-free authoring and multi-tab recovery safety (production, fit 5)
- **Verify:** Primary-source verified on world-forge PR #112 (dd5152e) and @world-forge/editor@5.4.0. [no external verdict — not checked]
- **Sources:** [mcp-tool-shop-org/world-forge PR #112 (commit dd5152e)](https://github.com/mcp-tool-shop-org/world-forge/pull/112) — Achieves 65.9% Vite entry reduction (1,333.79 kB -> 454.87 kB), 50/50 Playwright E2E, pointer-free authoring, and ADR-0001 multi-tab persistence.

### Promote Heterogeneous B-Masked glTF Anisotropy to Spatial ShaderMaterial in Godot 4.7 & Emit Hermetic UE 5.5 Interchange Descriptors · `recommended` · ▣ measured
**Because Godot 4.7 StandardMaterial3D ignores Khronos anisotropyTexture channel B, diffuseTransmissionTexture Alpha, and KHR_materials_transmission, a GLTFDocumentExtension must promote heterogeneous B-masked materials to spatial ShaderMaterial, extract Alpha into RGB backlight_texture, and document a non-refractive transparent-cornea fallback while keeping UE 5.5 Interchange manifests hermetically decoupled when UE is absent.**
Landed in mcp-tool-shop-org/facet PR #47 (cfc65c4, E78 + Amendments 1-2, tools/godot/facet_gltf_pbr_2027_extension.gd & tools/unreal/facet_interchange_2027_pipeline.py): (1) P4.1 (MIXED): Stock Godot 4.7-stable (5b4e0cb0f) GLTFDocument activates 0 extensions (metallic_specular=0.50). FacetGltfPbr2027Extension detects heterogeneous anisotropyTexture.b maps and promotes those surfaces (retaining hardware skinning & blend shapes: 79 bones / 42 max blend shapes / 32 on HeadSkin) to a spatial ShaderMaterial evaluating ANISOTROPY = clamp(aniso_strength * af.b, 0.0, 1.0) per fragment. On a live 512x256 Vulkan 3-arm two-region B=1|B=0 shared-material discriminator, ShaderMaterial yields +0.134642 (1.5241x) on B=1 vs +0.005322 (1.0205x) on B=0, eliminating Amendment 1's rejected scalar mean-B leak (+0.021563 on B=0). Extracts diffuseTransmissionTexture Alpha into RGB backlight_texture (thick-skull R=0.0196), calibrates empirical subsurf_scatter_strength=0.0063 (withdrawing Amendment 1's scene-meter blur wording), maps corneal transmission to a non-refractive transparent-cornea fallback with clearcoat highlight, and separates pure IOR=1.40/specularFactor=1.00 (0.347222) from warden_hero M_Face IOR=1.40/specularFactor=0.88 (0.305556); and (2) P4.2 (CONFIRMED): Compiles deterministic facet.unreal_interchange.v1 manifests (warden_hero 16 mats, arachnid_8leg 2 mats, 0 schema errors, live_unreal_editor_executed: false).
- **For the pipeline:** Never approximate shared-atlas anisotropyTexture.b with a scalar mean in Godot 4; promote heterogeneous B-masked surfaces to spatial ShaderMaterial, extract RGBA Alpha for backlight_texture, and label non-refractive cornea fallbacks explicitly.
- **Engine:** custom · **Applies to:** both · **Base:** n/a · **Kind:** workflow
- **Seed:** deterministic · **Runs:** 1 · **Tuning budget:** $0.00 · **VRAM:** 4
- **Variance:** Live Godot 4.7-stable Vulkan 3-arm discriminator + 3-showcase Godot renders + hermetic T137 UE 5.5 descriptor tests.
- **Validated under:** Godot 4.7-stable (5b4e0cb0f) Vulkan + mcp-tool-shop-org/facet PR #47 (cfc65c4).
- **Output license:** commercial **yes** (license: MIT) — MIT GDScript GLTFDocumentExtension and Python UE 5.5 Interchange compiler.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| godot47_extension_mapping | per-fragment ShaderMaterial for heterogeneous B-masked anisotropy; Alpha->RGB backlight_texture; non-refractive TRANSPARENCY_ALPHA (0.04) + clearcoat cornea fallback; empirical subsurf_scatter_strength=0.0063 mapping | ● | Retains hardware skinning (79 bones) and 42 max blend shapes. |


**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| Godot 4.7 imports glTF 2.0 corneas as opaque white spheres, thick facial skulls glow orange under backlight, or anisotropy bleeds onto non-hair domains. | Stock GLTFDocument ignores KHR_materials_transmission, StandardMaterial3D.backlight_texture reads RGB instead of Khronos Alpha, and anisotropy_flowmap ignores channel B. | Register tools/godot/facet_gltf_pbr_2027_extension.gd with Alpha-to-RGB backlight extraction, transparent-cornea fallback + clearcoat, and per-fragment B-masked ShaderMaterial promotion. | godot47_extension_mapping |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | e78-p4-godot47-3arm-vulkan-and-ue55-interchange | ShaderMaterial B=1 +0.134642 (1.5241x) vs B=0 +0.005322 (1.0205x) vs scalar leak +0.021563; 79b/42m intact; 0.347222 IOR-only vs 0.305556 warden M_Face (P4.1 MIXED); UE 5.5 0 schema errors (live_unreal_editor_executed: false) | Per-fragment B isolation, 0 Vulkan/GDScript errors, bone/morph preservation, honest UE 5.5 boundary | ✓ | Live Godot 4.7-stable Vulkan 3-arm two-region B=1/B=0 discriminator + T137 hermetic UE 5.5 tests |

- **Best for:** Activate Khronos glTF 2.0 PBR extensions cleanly in Godot 4.7 Vulkan and compile UE 5.5 Interchange descriptors (production, fit 5)
- **Verify:** Primary-source audit against <workspace>/facet E78 report and Amendments 1-2 at cfc65c4. [no external verdict — not checked]
- **Sources:** [mcp-tool-shop-org/facet PR #47 (E78 Slice 4, commit cfc65c4)](https://github.com/mcp-tool-shop-org/facet/pull/47) — Implements tools/godot/facet_gltf_pbr_2027_extension.gd and tools/unreal/facet_interchange_2027_pipeline.py with live Godot 4.7 Vulkan 3-arm discriminator.

### Ship One-Call bootContentPack Host, Shared Directed edgeGates, 0-SCC -87.4% Browser Subpaths, Fixed-Point v2 Districts, Headless Simulation CLI, & Opt-In C2 Combat · `recommended` · ▣ measured
**Consolidating ContentPack runtime bootstrapping inside @ai-rpg-engine/modules/host, eliminating value-import SCCs for named ESM subpaths, routing all traversal/disengage/follower movement through shared directed edgeGates, quantifying district hysteresis in q1e6 fixed-point, and projecting opt-in C2 timeline/telegraph/break combat across UI/audio/sidecar achieves -87.4% browser bundle size and 9,379/9,379 deterministic tests across 32 packages.**
Shipped in mcp-tool-shop-org/ai-rpg-engine v4.2.0 (PR #63 da48e51, Release v4.2.0, Pages run 51906857895, swarm-1798242907-3316 closing 709 findings across 23 waves): (1) @ai-rpg-engine/modules/host bootContentPack(pack, options) + pre-hydration contentHash verification + extractSessionContent/consumedKeys + non-deprecated applyContentPack() + unified content-boot.ts; (2) directed ZoneState.edgeGates + checkEdgeGateSelfLocks + shared movement-gate.ts across traversal-core, combat-core disengageHandler, npc-agency/world-tick, and followerProfile + dynamic world-spawns.ts; (3) opt-in districtDynamicsVersion: 2 (q1e6 pressureQ/wearQ + Schmitt-trigger dwellRounds inside world.modules['district-core']) fixing seed 58 drift/oscillation; (4) 0 value-import SCCs in packages/modules (2->0, cutting 4-module Rollup browser bundle -87.4% from 1,759.5 KB to 222.4 KB), 18 named ESM subpaths, WorldStore.rngFor(domain), BROWSER_HOST_RETENTION (3,037 B <= 64 KiB gzipped / 37,794 B <= 512 KiB raw over 320 rounds), and @ai-rpg-engine/pack-registry/browser; (5) pure zero-I/O @ai-rpg-engine/modules/simulation + ai-rpg-engine simulate|analyze|compare CLI + @ai-rpg-engine/ollama bridge (32-package OIDC boundary preserved); and (6) opt-in CombatStackConfig.c2 (q1e6 previewCombatTimeline, TelegraphedIntent countdown + tag-lock interrupts, shield/Break stun; 5 new combat.* events -> 173 ENGINE_EVENT_TYPES) projected across terminal-ui, soundpack-core (26 core entries), presentation, audio-director (mergeTimingZeroDuck), and sidecar (capabilities.combatTimeline + GDScript sidecar_client.gd).
- **For the pipeline:** Break cyclic leaf imports before measuring bundler tree-shaking, keep one canonical ContentPack host and movement-gate helper across player/AI/disengage/follower paths, and verify cross-language determinism with headless Godot digest vectors.
- **Engine:** custom · **Applies to:** both · **Base:** n/a · **Kind:** workflow
- **Seed:** deterministic · **Runs:** 1 · **Tuning budget:** $0.00 · **VRAM:** 0
- **Variance:** 9,379/9,379 Vitest across 442 test files + 32/32 isolated packed-tarball consumer proofs + Godot 4.7 DIGEST_VECTORS_OK count=31.
- **Validated under:** mcp-tool-shop-org/ai-rpg-engine v4.2.0 (PR #63 da48e51, Release v4.2.0, swarm-1798242907-3316).
- **Output license:** commercial **yes** (license: MIT) — MIT-licensed 32-package TypeScript monorepo + GDScript sidecar client.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| browser_bundle_and_retention_budget | 0 value-import SCCs, 18 named subpaths, 222.4 KB 4-module Rollup bundle (-87.4%), BROWSER_HOST_RETENTION 3,037 B gzip / 37,794 B raw over 320 rounds budget | ● | Fits inside Charter Worlds 64 KiB gzip / 512 KiB raw snapshot caps. |
| c2_and_district_v2_opt_in | CombatStackConfig.c2 (173 total ENGINE_EVENT_TYPES) + districtDynamicsVersion: 2 (q1e6 pressureQ/wearQ + Schmitt-trigger dwellRounds) config | ● | Preserves backward-compatible default digest parity across existing v4.1.x packs. |


**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| Named ESM subpath exports fail to shrink browser Rollup bundles despite sideEffects:false. | Upward value imports formed 2 strongly connected module cycles pulling the whole runtime graph into the bundle. | Eliminate all packages/modules value-import SCCs (2->0) via leaf modules and verify with real Rollup browser bundle measurements. | browser_bundle_and_retention_budget |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | ai-rpg-engine-v420-full-swarm-and-godot-digest-parity | 9,379/9,379 Vitest, 709 findings closed, 95/95 docs-integrity, 24/24 shipcheck, 32/32 tarball proofs, 0 audit/CodeQL alerts, Godot 4.7 DIGEST_VECTORS_OK count=31 | 100% tests/tarball/docs/shipcheck pass + 0 CRITICAL/HIGH/CodeQL + 31/31 Godot digest vectors | ✓ | Vitest (442 files) + 32 packed-tarball proofs + docs-integrity + shipcheck + CodeQL + Godot 4.7 digest vectors |

- **Best for:** Tree-shakable browser/Node deterministic RPG runtime with directed gating, fixed-point districts, and opt-in C2 combat (production, fit 5)
- **Verify:** Primary-source verified on ai-rpg-engine PR #63 (da48e51) and Release v4.2.0. [no external verdict — not checked]
- **Sources:** [mcp-tool-shop-org/ai-rpg-engine v4.2.0 (PR #63, commit da48e51)](https://github.com/mcp-tool-shop-org/ai-rpg-engine/releases/tag/v4.2.0) — Ships all 6 v4.2.0 pillars, 709 closed dogfood-swarm findings, 9,379/9,379 Vitest tests, -87.4% browser bundle, and Godot 4.7 31-vector digest parity.

### Ship Zero-Dep Wire Envelopes & Pure-TS SHA-256 Revisions in Schema and Layer Opt-In Bounded LRU --workspace Tools in MCP · `recommended` · ▣ measured
**Wire envelope parsing, synchronous SHA-256 revision hashing, diffing, slicing, and transactional edits belong in a zero-dependency schema package (no UI-store or node:* imports), while stateful MCP workflows should remain an opt-in bounded in-memory LRU mode beside a default stateless read-only server with Zod v4 outputSchema and truthful static tool annotations.**
Shipped in @world-forge/schema@5.4.0 and @world-forge/mcp@5.4.0 (PR #112 dd5152e, OIDC run 51885516603): @world-forge/schema provides ProjectBundle v1 (.wfproject.json) and KitBundleCore v1 (.wfkit.json) envelopes (classifyWorldForgeEnvelope, unwrapWorldProjectEnvelope, hasWorldProjectEvidence), synchronous pure-TypeScript UTF-8 SHA-256 computeWorldRevision(project) ('sha256:<64-hex>', zero node:* imports), diffWorldProjects(before, after), transactional applyWorldOperations(project, ops, { expectedRevision, validate }), and cursor-paginated getWorldSlice(project, query). @world-forge/mcp preserves its 7 default stateless read-only tools and adds opt-in --workspace (6 bounded in-memory session tools: open_world, get_world_slice, apply_world_operations, diff_workspace, export_workspace, close_workspace; max 16 LRU workspaces, zero disk/subprocess/network I/O) with Zod v4 outputSchema, typed structuredContent, maxToolInputElements caps, and truthful static MCP annotations across all 13 tools.
- **For the pipeline:** Never drag Zustand editor stores or node:crypto into shared wire-schema packages, and keep stateful MCP sessions opt-in, LRU-bounded, revision-checked (expectedRevision), and truthfully annotated.
- **Engine:** custom · **Applies to:** both · **Base:** n/a · **Kind:** workflow
- **Seed:** deterministic · **Runs:** 1 · **Tuning budget:** $0.00 · **VRAM:** 0
- **Variance:** 4,330 Vitest tests + tsc --build --force passing across all 7 workspace packages in PR #112.
- **Validated under:** mcp-tool-shop-org/world-forge v5.4.0 (dd5152e, PR #112, OIDC run 51885516603).
- **Output license:** commercial **yes** (license: MIT) — MIT-licensed TypeScript packages published under @world-forge/*@5.4.0.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| revision_and_concurrency_contract | pure-TS UTF-8 SHA-256 computeWorldRevision ('sha256:<64-hex>') + applyWorldOperations expectedRevision guard contract | ● | Rejects stale concurrent edits deterministically across browser and Node runtimes. |
| workspace_mcp_bounds | opt-in --workspace: 6 session tools, max 16 in-memory LRU workspaces, zero disk/subprocess/network I/O, Zod v4 outputSchema across all 13 tools bounds | ● | Preserves default 7-tool stateless zero-I/O surface while bounding stateful memory usage. |


**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| Downstream browser consumers fail to bundle shared envelope helpers or drag in editor UI state. | Envelope serializers lived inside @world-forge/editor and imported Zustand stores or node:crypto. | Keep ProjectBundle/KitBundleCore classification, pure-TS SHA-256 hashing, diffing, and transactional ops inside zero-dep @world-forge/schema. | revision_and_concurrency_contract |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | workspace-vitest-and-oidc-pack-verification | 4,330 Vitest tests pass; all 7 @world-forge/*@5.4.0 packages live on npm @latest with RESULT CLEAN tarballs | 100% Vitest pass + 0 node:* imports in schema + clean OIDC publish | ✓ | npm run verify + node scripts/check-pack.mjs + OIDC Release run 51885516603 |

- **Best for:** Browser/Node-portable revisioned world editing and bounded stateful MCP sessions (production, fit 5)
- **Verify:** Primary-source verified on world-forge v5.4.0 (dd5152e) and live npm @world-forge/{schema,mcp}@5.4.0. [no external verdict — not checked]
- **Sources:** [mcp-tool-shop-org/world-forge v5.4.0 (PR #112, commit dd5152e)](https://github.com/mcp-tool-shop-org/world-forge/releases/tag/v5.4.0) — Ships @world-forge/schema@5.4.0 zero-dep wire envelopes/pure-TS SHA-256 revisions and @world-forge/mcp@5.4.0 opt-in --workspace LRU tools with Zod v4 outputSchema.

### Unwrap Producer-Serialized World Forge ProjectBundle v1 (.wfproject.json), Refuse .wfkit.json Kits, & Gate Asset-Bearing Room Deletions on 3-Way Re-Import · `recommended` · ▣ measured
**Downstream World Forge consumers must test against real serializeProject() ProjectBundle v1 envelopes ({ bundleVersion: 1, name, project }) as well as bare WorldProject JSON, deliberately refuse .wfkit.json KitBundle payloads, preserve consumer-authored rooms during 3-way re-import, and require explicit deletion confirmation before dropping upstream-removed rooms that hold local 3DGS splats, anchors, or overrides.**
World Forge Studio's serializeProject() (packages/editor/src/projects/bundle.ts) wraps WorldProject inside { bundleVersion: 1, name, description, exportedAt, project }, whereas hand-authored unit-test fixtures often pass bare WorldProject objects — causing naive top-level wf.zones readers to fail with 'zero zones' on real .wfproject.json exports while naive fresh.rooms.map(...) re-importers silently wipe rooms added downstream. Validated in charter-worlds v1.0.0-rc.2 (63bd5e6, src/shared/wf-importer.ts + fixtures/chapel-threshold-v5.3.wfproject.json): (1) unwrap ProjectBundle v1 (validating bundleVersion === 1, non-empty name, and object project) alongside bare WorldProject while rejecting KitBundle payloads (modes + presetRefs/guideHints) with 422 WF_KIT_NOT_PROJECT; (2) record honest worldForgeVersion (wf.schemaVersion?.trim() || 'unversioned', never fabricating '5.2.0') plus envelope, bundleVersion, and sourceRoomIds provenance; (3) map playerTemplate.startingEquipment, hard flag:<id> ZoneConnection/ZoneExit/entryGate predicates, TransitionEntity[] exits, hazardDefinitions, and spawnCondition='never' exclusions with full FidelityReport drop accounting; and (4) during mergeWorldForgeReimport(), reject mismatched upstream project IDs (409 WF_SOURCE_MISMATCH unless allowSourceMismatch: true), retain Studio-only rooms + exits/buildings/hubs, preserve artPresetId + artDirectionPrompt, and return 409 WF_REIMPORT_DELETION_CONFIRM_REQUIRED listing droppedRoomsWithAssets whenever an upstream-deleted room holds anchors, splats, locked overrides, or Studio-edited occupants.
- **For the pipeline:** Generate consumer golden fixtures directly via World Forge's serializeProject() + validateProject(), refuse .wfkit.json on project-import endpoints, map closed WfImportErrorCode values to constant HTTP messages (0 raw err.message exposure for CodeQL), and never claim blanket 'zero-clobber' without Studio-room preservation and blocking asset-deletion confirmation.
- **Engine:** custom · **Applies to:** both · **Base:** n/a · **Kind:** workflow
- **Seed:** deterministic · **Runs:** 1 · **Tuning budget:** $0.00 · **VRAM:** 0
- **Variance:** Deterministic Vitest (431/431) + 3-browser Playwright E2E smoke across Chromium, Firefox, and macOS WebKit.
- **Validated under:** charter-worlds v1.0.0-rc.2 (63bd5e6), PR #57 CI run 51857302548 + CodeQL run 51857302686 + Release run 51858827567.
- **Output license:** commercial **yes** (license: MIT) — MIT-licensed TypeScript across world-forge and charter-worlds.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| envelope_discriminant_policy | accept ProjectBundle v1 (bundleVersion === 1) + bare WorldProject; refuse KitBundle (422 WF_KIT_NOT_PROJECT) and bundleVersion !== 1 (422 WF_UNSUPPORTED_BUNDLE_VERSION) contract | ● | Prevents starter kits or future breaking envelopes from silently normalizing into empty worlds. |
| reimport_deletion_gate | preserve rooms absent from sourceRoomIds as Studio-only rooms; emit 409 WF_REIMPORT_DELETION_CONFIRM_REQUIRED when upstream-deleted rooms carry anchors, splats, locked overrides, or edited cast guard | ● | Separates consumer-created rooms from upstream-deleted rooms using importedFrom.sourceRoomIds. |


**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| Importing a .wfproject.json saved from World Forge Studio fails with 'World Forge project contains zero zones' even though unit tests pass. | Unit tests fed a bare hand-authored WorldProject while serializeProject() wraps the payload under { bundleVersion: 1, ..., project }. | Unwrap ProjectBundle.project via unwrapWorldForgeEnvelope() and check in a producer-generated serializeProject() golden tested end-to-end over HTTP POST /api/import/world-forge. | envelope_discriminant_policy |
| Re-importing an updated World Forge layout silently deletes interior or side rooms authored directly in Charter Worlds Studio along with their baked .spz splats. | Rebuilding mergedRooms exclusively via fresh.rooms.map(...) without appending existing rooms absent from the upstream project. | Track importedFrom.sourceRoomIds, preserve Studio-authored rooms and their connecting exits/buildings/hubs, and require confirmDropRoomAssets: true before deleting upstream-removed rooms with local assets. | reimport_deletion_gate |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | wf53-golden-http-roundtrip-and-3way-merge-safety | 431/431 Vitest pass, 93.97% stmt / 80.01% branch coverage on wf-importer.ts, 0 CodeQL stack-trace-exposure alerts | 100% golden ProjectBundle roundtrip + 0 silent room/splat deletions + 0 CodeQL alerts | ✓ | test/wf-importer.test.ts + HTTP /api/import/world-forge & /reimport integration suite + CodeQL |

- **Best for:** Loss-safe .wfproject.json import and 3-way iterative re-import from World Forge 5.3+ into Charter Worlds (production, fit 5)
- **Verify:** Verified on live charter-worlds v1.0.0-rc.2 (63bd5e6) and world-forge v5.3.0 (f3b4eb0) serializeProject() golden. [no external verdict — not checked]
- **Sources:** [charter-worlds/charter-worlds v1.0.0-rc.2 (PR #57, commit 63bd5e6)](https://github.com/charter-worlds/charter-worlds/releases/tag/v1.0.0-rc.2) — Implements unwrapWorldForgeEnvelope(), WF_KIT_NOT_PROJECT, WF_SOURCE_MISMATCH, WF_REIMPORT_DELETION_CONFIRM_REQUIRED, Studio-room preservation, and World Forge 5.3 serializeProject() golden tests. ; [mcp-tool-shop-org/world-forge packages/editor/src/projects/bundle.ts (v5.3.0)](https://github.com/mcp-tool-shop-org/world-forge) — Defines ProjectBundle (PROJECT_BUNDLE_VERSION = 1) and serializeProject() wrapping WorldProject under top-level project.

### 5-Site Synchronized MCP Version Gate, --self-check [--json], & Pure Tag-Push Immutable Releases · `recommended` · ▣ measured
**Synchronizing all 5 version sites with --version/--self-check [--json] probes and triggering release.yml strictly via pure annotated tag push avoids GitHub Immutable Releases HTTP 422 lockouts that desync npx wrappers from signed binaries.**
During facet v0.12.2 release, creating a manual GitHub Release stub ahead of release.yml locked tag_name: v0.12.2 under GitHub Immutable Releases (HTTP 422: tag_name was used by an immutable release), preventing release.yml from un-drafting the Cosign-signed linux-x64 and win-x64 launcher binaries even though PyPI, npm, and the Official MCP Registry succeeded. Advancing all five synchronized version declarations (pyproject.toml, package.json, bin/facet.js, server.json, tools/record_mcp.py) to v0.12.3 via PR #39 and pushing tag v0.12.3 cleanly aligned @mcptoolshop/facet@0.12.3 (npx), facet-mcp==0.12.3, Official MCP Registry 0.12.3, GitHub Pages, and all 10 Cosign-signed immutable GitHub Release assets (Release run 51748610727). Both facet-mcp and facet-measure expose --version and --self-check [--json] for deterministic post-install verification.
- **For the pipeline:** Never pre-create manual GitHub Release stubs on repositories with org-wide Immutable Releases enabled; let draft-first release.yml create, sign, upload, and un-draft the release from a pure tag push, and gate version parity across all manifests in unit tests.
- **Engine:** python · **Applies to:** both · **Base:** n/a · **Kind:** workflow
- **Seed:** deterministic · **Runs:** 2 · **Tuning budget:** $0.00 · **VRAM:** 0
- **Variance:** Observed failure on v0.12.2 manual stub vs 100% clean alignment on v0.12.3 pure tag push.
- **Validated under:** mcp-tool-shop-org/facet PR #39 + Release run 51748610727 (2026-12-25T07:44:10Z).
- **Output license:** commercial **yes** (license: MIT) — Operational release engineering pattern for dual Python/npm/MCP Registry studio tools.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| synchronized_version_sites | 5 (pyproject.toml, package.json, bin/facet.js, server.json, tools/record_mcp.py) files | ● | Checked by tests/test_t27_packaging_shape.py and release.yml. |


**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| npm npx wrapper 404s downloading GitHub Release binary after release.yml fails with HTTP 422: tag_name was used by an immutable release. | A manual GitHub Release stub was created before release.yml could create and upload assets to its draft release. | Never pre-create manual GitHub Releases; bump all synchronized version sites to the next patch and trigger release.yml via a clean annotated tag push. | synchronized_version_sites |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | multi-channel-release-parity | facet-mcp==0.12.3, @mcptoolshop/facet@0.12.3, MCP Registry 0.12.3, 10 Cosign-signed immutable assets, Pages HTTP 200 | 5/5 channels aligned 1:1 | ✓ | GitHub Actions Release 51748610727 + live PyPI/npm/Pages probe |

- **Best for:** Multi-channel PyPI/npm/MCP Registry immutable release alignment (release-gate, fit 5)
- **Verify:** Primary-source verified via facet v0.12.3 CHANGELOG and Release run 51748610727; awaiting external verdict sweep per readouts policy. [no external verdict — not checked]
- **Sources:** [mcp-tool-shop-org/facet Release Run 51748610727](https://github.com/mcp-tool-shop-org/facet/actions/runs/51748610727) — Clean pure tag-push release aligning PyPI, npm, MCP Registry, and immutable GitHub Release binaries for v0.12.3. ; [@mcptoolshop/facet on npm](https://www.npmjs.com/package/@mcptoolshop/facet) — Live npm wrapper aligned to v0.12.3.

### Godot 4 consumption pattern (AnimatedSprite2D + Skeleton2D / Spine runtime) · `recommended` · ▸ reproduced
**Godot 4 offers two paths for consuming character animation — flat sprite-sheet via AnimatedSprite2D/SpriteFrames for pure frame-flip, and Skeleton2D/Bone2D or Spine-Godot extension for rig-driven deformation — and the pipeline must target one explicitly per character.**
Path A (frame-flip, recommended for this studio): AnimatedSprite2D node + SpriteFrames resource. Import atlas PNG, set hframes/vframes, assign frames per animation name, set loop mode (LOOP_LINEAR for idle/walk, LOOP_NONE for attack/hurt/death), set FPS per animation. call play('walk') at runtime. Signals: animation_finished for oneshots, frame_changed for hitbox/event sync. AnimationPlayer can drive the same Sprite2D frame property for events (hitbox enable on frame N). Path B (rig-driven): Skeleton2D + Bone2D hierarchy inside Godot 4 natively, or Spine-Godot GDExtension for characters animated in Spine. Spine exports.skel/.spine-json +.atlas +.png; the spine-godot extension loads these as SpineSkeletonDataResource on a SpineSprite node with multi-track animation mixing. Path A is correct for the studio's Blender-rendered painterly 2.5D sprite output. Path B is suitable if a Spine rig intermediate is used for AI-polish-lane idle animations.
- **For the pipeline:** The studio's primary output (Blender 8-view renders → AI-repainted PNGs) maps directly to Path A. Only add Path B (Spine runtime) if the idle/breath animations are built in Spine rather than rendered frame-by-frame — adding the Spine GDExtension dependency for only one animation type is not worth it.
- **Engine:** n/a · **Applies to:** godot4-integration · **Kind:** workflow
- **VRAM:** n/a
- **Output license:** commercial **yes** (license: Godot 4 — MIT; Spine-Godot GDExtension — Spine EULA (runtime royalty-free for shipped games, per Esoteric Software terms)) — Godot 4 MIT — fully commercial. Spine runtime: Spine EULA allows commercial use of the runtime in shipped games; a Spine editor license is required to author content.
- **Fit:** rig 5/5 · studio 5/5
- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed minimax-m3=confirmed] -> confirmed [confirmed by 3 of 3 juror(s) [confirmed]]
- **Sources:** [SpriteFrames — Godot Engine (stable) documentation](https://docs.godotengine.org/en/stable/classes/class_spriteframes.html) (Godot Engine contributors, 2025) — Godot 4 SpriteFrames provides set_animation_loop_mode() (LOOP_NONE/LOOP_LINEAR/LOOP_PINGPONG) and set_animation_speed() per named animation, covering the full manifest loop-flag and FPS contract. ; [spine-godot Runtime Documentation — Esoteric Software](https://esotericsoftware.com/spine-godot) (Esoteric Software, 2025) — The spine-godot GDExtension imports.skel/.spine-json +.atlas files as SpineSkeletonDataResource, enabling multi-track animation mixing, bone manipulation, and skin swapping for Spine-authored characters inside Godot 4. ; [Skeleton2D — Godot Engine (stable) documentation](https://docs.godotengine.org/en/stable/classes/class_skeleton2d.html) (Godot Engine contributors, 2025) — Godot 4 Skeleton2D holds Bone2D hierarchies and exposes set_bone_local_pose_override() and SkeletonModificationStack2D for IK-driven 2D rig animation as a native alternative to Spine.

### Motion cage rendered per direction (8-view orthographic batch) · `recommended` · ▸ reproduced
**Rendering the animated 3D proxy from 8 fixed orthographic camera angles in a single Blender batch pass guarantees consistent silhouette, proportions, and weapon position across all directions without re-generating 80 independent images.**
In Blender, parent the 3D proxy mesh to a root object. Set one orthographic camera facing the character's front. Animate the root object rotating 0°→315° in 8 keyframes (45° steps) and set Render Animation — Blender renders one frame per direction per animation pose. All 8 views share identical lighting, scale, and geometry so weapon tip, foot contact, and head position are spatially consistent by construction. This is categorically different from generating 8 separate AI images, which drift in proportions and costume detail between directions. Output: per-direction PNG sequences, one sequence per animation.
- **For the pipeline:** This is the studio-proven path for rigid-weapon consistency (TRELLIS.2-4B mesh → 8-view Blender render). The open gap is repaint to painterly, which is handled by the AI-polish lane (ControlNet/Qwen-Image-Edit), not by re-generating from scratch.
- **Engine:** blender · **Applies to:** rig-proxy-lane · **Kind:** technique
- **VRAM:** n/a
- **Output license:** commercial **yes** (license: Blender Foundation — GPL (Blender itself); output files have no license restriction) — Blender GPL applies to the application, not to rendered output. Rendered sprite images are fully owned by the studio.
- **Fit:** rig 5/5 · studio 5/5
- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed minimax-m3=confirmed] -> confirmed [confirmed by 3 of 3 juror(s) [confirmed]]
- **Sources:** [Creating a game sprite: Rendering — GameFromScratch](https://gamefromscratch.com/creating-game-sprite-rendering/) (GameFromScratch editorial, 2023) — Blender orthographic camera renders 3D models to 2D sprites by rotating the model in front of a fixed camera — the standard workflow for 8-direction turnaround production. ; [Pixelblog 55 — Top Down Character Animation](https://www.slynyrd.com/blog/2025/3/24/pixelblog-55-top-down-character-animation) (Raymond Slynyrd, 2025) — Arranging all 8 direction sprites in a circle and syncing motion is the quality-gate step — shared motion-cage source geometry makes this comparison trivially consistent.

### Per-character animation contract (manifest) · `recommended` · ▸ reproduced
**A small per-character YAML/JSON manifest (views, animations+frame-counts+loop flags, anchors, layers) converts 'make a cool animation' into a verifiable pipeline target with zero ambiguity.**
Author one manifest per character specifying: 8 views (N, NE, E, SE, S, SW, W, NW); animations with frame count + loop flag — idle(6,loop), walk(8,loop), run(8,loop), attack_slash(10,oneshot), attack_cast(12,oneshot), hurt(4,oneshot), death(12,oneshot), block(6,loop); anchors — root/head/left_hand/right_hand/weapon_grip/weapon_tip/front_foot/back_foot; layers — body/weapon/shadow/fx. Every downstream stage (rig, Blender render, AI repaint, sheet pack, engine import, QA) targets the same spec. The verifier script checks rendered frame counts and presence of each anchor export against the manifest.
- **For the pipeline:** Without this contract the studio generates arbitrary frame counts per pass and cannot automate QA. One manifest per character unlocks motion-verify automation and makes resumable pipeline runs safe (skip complete = spec-complete).
- **Engine:** n/a · **Applies to:** all-motion · **Kind:** technique
- **VRAM:** n/a
- **Output license:** commercial **yes** (license: n/a) — Authoring convention; no license dependency.
- **Fit:** rig 5/5 · studio 5/5
- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed minimax-m3=confirmed] -> confirmed [confirmed by 3 of 3 juror(s) [confirmed]]
- **Sources:** [AnimatedSprite2D — Godot Engine (stable) documentation](https://docs.godotengine.org/en/stable/classes/class_animatedsprite2d.html) (Godot Engine contributors, 2025) — Godot 4 AnimatedSprite2D consumes per-animation names, frame sequences, loop modes, and speed-FPS from a SpriteFrames resource — all fields the manifest must specify. ; [SpriteFrames — Godot Engine (stable) documentation](https://docs.godotengine.org/en/stable/classes/class_spriteframes.html) (Godot Engine contributors, 2025) — SpriteFrames exposes set_animation_loop_mode() (LOOP_NONE / LOOP_LINEAR / LOOP_PINGPONG) and set_animation_speed() per named animation, confirming the per-animation loop-flag + FPS contract fields.

### Sprite-sheet packing and atlas layout (JSON-hash / row-per-animation) · `recommended` · ▸ reproduced
**Packing per-direction animation frames into a consistent atlas layout (one row per animation, direction-named keys, JSON-hash metadata) is what lets Godot 4 AnimatedSprite2D and UE5 Paper2D consume sprites without bespoke importer code.**
The standard layout: each animation-direction combination occupies one horizontal strip in the atlas PNG (e.g., idle_S row, walk_S row, attack_S row, then repeat for SW, W, NW, N, mirrored directions). The accompanying JSON-hash metadata file maps sprite name keys (e.g., 'walk_S_03') to atlas coordinates (x, y, w, h), plus trim offsets and pivot points. Godot 4 imports via SpriteFrames panel (hframes × vframes grid or individual frame add). UE5 Paper2D imports via JSON-formatted sprite sheet auto-importing sprites and auto-generating flipbooks. TexturePacker (commercial) and free alternatives (FreeTexturePacker, ToolBuddy) produce both layouts from a folder of PNGs.
- **For the pipeline:** Use a single atlas per character per direction-group (e.g., all combat animations for South direction in one atlas). Separate body/weapon/shadow atlases if layer-compositing is needed at runtime (see layer-separation recipe). Consistent naming walk_S_00..walk_S_07 enables Godot auto-slice and UE5 alphabetical-order flipbook auto-generation.
- **Engine:** n/a · **Applies to:** all-motion · **Kind:** technique
- **VRAM:** n/a
- **Output license:** commercial **yes** (license: n/a (output convention); TexturePacker is commercial with free tier) — Atlas layout convention; no IP restrictions. TexturePacker paid license required for commercial use of the app itself beyond free tier.
- **Fit:** rig 5/5 · studio 5/5
- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed minimax-m3=confirmed] -> confirmed [confirmed by 3 of 3 juror(s) [confirmed]]
- **Sources:** [Paper 2D Flipbooks in Unreal Engine — Epic Developer Community](https://dev.epicgames.com/documentation/unreal-engine/paper-2d-flipbooks-in-unreal-engine) (Epic Games, 2025) — UE5 Paper2D can import JSON-formatted sprite sheet descriptions to auto-generate sprites and flipbooks; alphabetical naming order determines frame sequence in auto-generated flipbooks. ; [TexturePacker Documentation](https://www.codeandweb.com/texturepacker/documentation) (CodeAndWeb GmbH, 2025) — TexturePacker outputs JSON Hash and JSON Array atlas metadata alongside atlas PNG, with sprite name keys mapping to x/y/w/h trim data — the format consumed natively by Godot and UE5. ; [2D sprite animation — Godot Engine (stable) documentation](https://docs.godotengine.org/en/stable/tutorials/2d/2d_sprite_animation.html) (Godot Engine contributors, 2025) — Godot 4 AnimatedSprite2D imports sprite sheets by specifying hframes and vframes grid dimensions; frames are assigned to named SpriteFrames animations per the loop flag and FPS set per animation.

### UE5 Paper2D consumption pattern (Sprites + Flipbooks) · `recommended` · ▸ reproduced
**UE5 Paper2D consumes 2D character animation as Sprite assets extracted from an atlas PNG plus Flipbook assets that sequence those sprites at a specified FPS — the output format the studio's atlas-pack step must produce.**
Enable the Paper2D plugin (Edit → Plugins). Import the atlas PNG; use the Sprite Editor to extract individual frames (or use JSON sprite sheet import for automatic extraction). Create Flipbook assets either manually (add sprites, set duration per keyframe, set overall FPS) or via right-click → Create Flipbook on selected sprites in alphabetical order. Attach a Flipbook Component to the character Blueprint; set Source Flipbook, Play Rate, and Sprite Color. Switch flipbooks at runtime (SetFlipbook()) to transition between idle, walk, attack states. Paper2D does not have a built-in state machine — a separate Animation Blueprint or simple Enum switch drives flipbook selection.
- **For the pipeline:** UE5 Paper2D is lower-level than Godot's AnimatedSprite2D (no per-animation loop mode — loop is set on the Flipbook asset itself). The studio must produce one Flipbook asset per animation-direction combination (e.g., walk_S, walk_SW…). JSON sprite sheet import from the atlas pack step saves manual sprite extraction.
- **Engine:** n/a · **Applies to:** ue5-integration · **Kind:** workflow
- **VRAM:** n/a
- **Output license:** commercial **conditional** (license: Unreal Engine — Epic Games EULA (royalty on commercial games above $1M revenue threshold)) — UE5 standard EULA: 5% royalty on gross revenue above $1M USD lifetime per product. Royalty-free until that threshold. Paper2D plugin itself has no additional restriction.
- **Fit:** rig 4/5 · studio 4/5
- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed minimax-m3=confirmed] -> confirmed [confirmed by 3 of 3 juror(s) [confirmed]]
- **Sources:** [Paper 2D Overview in Unreal Engine — Epic Developer Community](https://dev.epicgames.com/documentation/unreal-engine/paper-2d-overview-in-unreal-engine) (Epic Games, 2025) — UE5 Paper2D is the engine's gameplay and animation system for 2D/2.5D hybrid projects, consuming sprites extracted from atlas textures and assembled into Flipbook animations added to character Blueprints. ; [Paper 2D Flipbooks in Unreal Engine — Epic Developer Community](https://dev.epicgames.com/documentation/unreal-engine/paper-2d-flipbooks-in-unreal-engine) (Epic Games, 2025) — UE5 Paper2D Flipbooks sequence keyframe sprites at a FPS rate; JSON-formatted sprite sheets auto-generate sprites and flipbooks on import, with alphabetical frame naming controlling sequence order.

### 3-lane production model (rig-proxy / AI-polish / manual-keyframe) · `recommended` · · community
**Separating motion generation into three lanes — rig/proxy for combat, AI for life/idle, manual for hit frames — matches tool strength to animation type and avoids over-applying diffusion where it drifts.**
Lane A (rig/proxy): combat animations where weapon rigidity and hitbox accuracy are required — drive via 3D proxy/mesh (TRELLIS.2-4B or Step1X-3D), render 8 views in Blender with orthographic camera, get rigid weapon across frames. Lane B (AI-polish): idle breathing, blink, cloth-flutter, ambient wind — low-motion passes where diffusion inbetweening or ControlNet-guided repaint poses no continuity risk. Lane C (manual keyframe): anticipation + impact frames in attack animations where feel > automated smoothness — a human artist places the 2-4 hit frames directly. The Spine spine-json intermediate is the handoff format between all three lanes.
- **For the pipeline:** Using diffusion on Lane A animations (combat) produces weapon drift and face mutation; the studio weapon-drift finding (canon) confirms this. Lane C is non-negotiable for combat juiciness — automated motion always produces mushy hits.
- **Engine:** n/a · **Applies to:** all-motion · **Kind:** pipeline
- **VRAM:** n/a
- **Output license:** commercial **yes** (license: n/a) — Production workflow doctrine; no license dependency.
- **Fit:** rig 5/5 · studio 5/5
- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed minimax-m3=confirmed-with-fixes] -> confirmed [confirmed by 3 of 3 juror(s) [confirmed, confirmed-with-fixes]]
- **Sources:** [Sprite animation frames — how many do you actually need?](https://www.sprite-ai.art/blog/sprite-animation-frames) (Sprite-AI editorial, 2025) — Variable-timing combat animations (slow wind-up, fast strike, slow recovery) are what give hits impact — uniform-rate AI output flattens this arc. ; [2D skeletons — Godot Engine (stable) documentation](https://docs.godotengine.org/en/stable/tutorials/animation/2d_skeletons.html) (Godot Engine contributors, 2025) — Godot 4 Skeleton2D/Bone2D supports skeletal rig-driven 2D character animation as an alternative to pure frame-by-frame sprite sheets, enabling the rig-proxy lane output.

### 8-direction consistency strategy (5 unique + 3 mirrored) · `recommended` · · community
**For symmetrical characters, drawing 5 unique direction sets (S, SW, W, NW, N) and mirroring SW→SE, W→E, NW→NE cuts per-character animation work by ~37% while maintaining visual fidelity for symmetrical equipment.**
The standard JRPG 8-direction approach uses 5 unique view passes: South (front), Southwest, West (side), Northwest, North (back). Southeast, East, and Northeast are horizontal mirrors of SW, W, NW respectively. This works cleanly for symmetrically-equipped characters. Asymmetric equipment (single-shoulder pauldron, off-hand shield, asymmetric hairstyle) requires unique frames for all 8 views. The manifest flags each character's symmetry class so the pipeline knows which directions to render vs. mirror. For the AI-repaint pass on Blender renders, mirrored directions can reuse the painted left-side texture flipped — ensuring paint style is identical.
- **For the pipeline:** Most JRPG characters can use 5-unique + 3-mirrored, cutting a significant share of Blender render + AI-repaint cost. The manifest must declare symmetry_class (symmetric | asymmetric) and list which directions are mirrors of which source directions.
- **Engine:** n/a · **Applies to:** all-motion · **Kind:** technique
- **VRAM:** n/a
- **Output license:** commercial **yes** (license: n/a) — Production technique; no license dependency.
- **Fit:** rig 5/5 · studio 5/5
- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed minimax-m3=confirmed] -> confirmed [confirmed by 3 of 3 juror(s) [confirmed]]
- **Sources:** [8-Directional Sprite Tutorial Part 2 (Walk Cycle)](https://www.tumblr.com/bandygrass/155628151568/8-directional-sprite-tutorial-part-2-walk) (bandygrass (Tumblr), 2017) — Animating side and diagonal-facing sprites and mirroring them for the opposite diagonal-and-side directions is the established technique for reducing 8-direction animation production workload to 5 unique views. ; [4, 6… 8 Way Character Movement — Sunnyside World](https://danieldiggle.itch.io/sunnyside/devlog/816790/4-6-8-way-character-movement-) (danieldiggle, 2024) — Using left/right sprites turned slightly toward front allows them to serve double-duty for both cardinal and diagonal directions, confirming the 5-unique-view production model in practice.

### JRPG frame budget table (idle/walk/attack/hurt/death) · `recommended` · · community
**Standard JRPG 2D character animation budgets — idle 4-8 frames, walk 6-8 frames, attack 8-12 frames (anticipation+strike+recovery), hurt 3-5 frames, death 8-15 frames — set the contract ceiling for every animation in the manifest.**
Validated ranges per animation type for high-fidelity (32px+ sprite, Sea of Stars / Octopath production tier): idle 4-8 frames at 6-8 FPS (loop); walk 6-8 frames at 8-10 FPS (loop); run 6-8 frames at 10-12 FPS (loop); attack_slash 8-12 frames at 12-16 FPS structured as anticipation(2-3) + strike(1-2) + recovery(3-4) (oneshot); attack_cast 10-14 frames (oneshot); hurt 3-5 frames at 10-12 FPS (oneshot); block 4-6 frames (loop or oneshot); death 8-15 frames at 8-10 FPS starting fast (oneshot). The critical frame-timing principle: slow anticipation → fast strike → slow recovery. Frame-count targets drive Blender render frame counts and the AI-repaint budget per character.
- **For the pipeline:** These ceilings prevent pipeline over-production (32-frame idles) and under-production (2-frame attacks that feel unresponsive). The manifest should encode the exact targets, not just minimums, so the verifier can flag under-delivery.
- **Engine:** n/a · **Applies to:** all-motion · **Kind:** technique
- **VRAM:** n/a
- **Output license:** commercial **yes** (license: n/a) — Production convention; no license dependency.
- **Fit:** rig 5/5 · studio 5/5
- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed minimax-m3=confirmed] -> confirmed [confirmed by 3 of 3 juror(s) [confirmed]]
- **Sources:** [Sprite animation frames — how many do you actually need?](https://www.sprite-ai.art/blog/sprite-animation-frames) (Sprite-AI editorial, 2025) — Idle 4-8 frames, walk 6-8 frames at 8-10 FPS, attack 8-12 frames at 12-16 FPS, hurt 3-5 frames, death 8-15 frames are the validated frame count ranges for high-resolution 2D game sprites. ; [Sprite Animation Frame Rates](https://aispritegen.com/blog/sprite-animation-frame-rates) (aispritegen.com editorial, 2025) — Combat animation uses variable timing within a single animation — slow anticipation frames, fast strike frames, medium recovery frames — for maximum perceived impact.

### Layer separation strategy (body / weapon / shadow / fx) · `recommended` · · community
**Rendering and storing body, weapon, shadow, and FX as separate sprite layers — rather than a single flat composite — allows runtime weapon swapping, dynamic shadows, and hit-flash fx without re-baking the full sheet.**
In the Blender render pass, use separate render layers or compositor output nodes for: body (character without weapon or shadow), weapon (the prop alone with transparency), shadow (ground-contact shadow blob), fx (particle/glow overlays baked as separate channel). Each layer is packed into its own atlas with identical frame layout to the body atlas — same frame count, same dimensions. At runtime in Godot 4, multiple AnimatedSprite2D nodes (or CanvasItem Z-order children) composite the layers in draw order: shadow → body → weapon → fx. This enables swap-in of different weapon sprites at runtime without re-baking character animation, matching the studio manifest weapon_grip/weapon_tip anchor export.
- **For the pipeline:** The weapon-drift canon finding means weapons should ALWAYS be a separate layer, never baked into body renders. The Blender mesh-render path makes this trivially achievable: hide body mesh, render weapon mesh alone against transparency, same 8-view batch.
- **Engine:** n/a · **Applies to:** all-motion · **Kind:** technique
- **VRAM:** n/a
- **Output license:** commercial **yes** (license: n/a) — Rendering technique; no license dependency.
- **Fit:** rig 5/5 · studio 5/5
- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed minimax-m3=confirmed] -> confirmed [confirmed by 3 of 3 juror(s) [confirmed]]
- **Sources:** [AnimatedSprite2D — Godot Engine (stable) documentation](https://docs.godotengine.org/en/stable/classes/class_animatedsprite2d.html) (Godot Engine contributors, 2025) — Multiple AnimatedSprite2D nodes can be composited via Godot's CanvasItem draw order and Z-index, supporting per-layer runtime animation of body, weapon, shadow, and fx independently. ; [Multiple layers sprite sheet animation question — Unity Discussions](https://forum.unity.com/threads/multiple-layers-sprite-sheet-animation-question.858661/) (Unity Community, 2020) — Layered sprite sheets where all layers share identical frame layout and dimensions allow synchronised multi-layer animation playback with per-layer independent swapping — established community practice.

