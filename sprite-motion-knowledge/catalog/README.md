# Catalog — sprite-motion recipes (architecture · rigging · AI-motion · inbetween · cloud · combat · verify)

Generated from `recipes.db` · wave 23 · 2026-12-26. NEVER hand-edited — regenerated from the DB.

The portable **animate-the-sprite** craft for this rig (RTX 5090 · Blackwell · 32 GB · Win 11 / WSL2) — the motion layer atop [sprites-knowledge](../../sprites-knowledge/catalog/README.md) (static 2.5D sprite generation). The spine is **motion truth (rig/mesh/proxy) -> AI polish -> sprite-sheet export -> verify**. Sibling KBs own the layers this one points at: [model-knowledge](../../model-knowledge/catalog/README.md) (the *weights*) · [tensor-engine-knowledge](../../tensor-engine-knowledge/catalog/README.md) (the *software* + rig-measured receipts) · [blender-knowledge](../../blender-knowledge/catalog/README.md) (Blender 4.x recipes) — linked via `engine_recipe_ref` / `base_model_slug`, never restated.

## Proven on-rig

Recipes whose `evidence_strength` is ▣ **measured-on-rig** — validated on this exact machine.

| Lane | Recipe | Engine | Applies | Comm | Validated under | ✓ |
|---|---|---|---|---|---|---|
| Motion architecture & contracts | 5-Site Synchronized MCP Version Gate, --self-check [--json], & Pure Tag-Push Immutable Releases | python | both | ✅ yes | mcp-tool-shop-org/facet PR #39 + Release run 51748610727 (2026-12-25T07:44:10Z). | · |
| Motion architecture & contracts | Bind All 8 Vertices of Groom Cards to Root Midpoint & Guard Godot 4.7 KTX2 sRGB Compensation Behind Opt-In Flag | godot4 | both | ✅ yes | Godot 4.7-stable (5b4e0cb0f) Vulkan + mcp-tool-shop-org/facet PR #48 (51fe791) / v0.14.0 (7600660). | · |
| Motion architecture & contracts | Boot ContentPacks via ModuleBootContext in @ai-rpg-engine/modules/host, Break Upward Barrel Cycles with Zero-Dep Leaf Files, & Enforce Shared Edge/Hazard Gates | custom | both | ✅ yes | ai-rpg-engine v4.1.1 (0f59a9b), world-forge v5.3.0 (f3b4eb0), charter-worlds v1.0.0-rc.2 (63bd5e6). | · |
| Motion architecture & contracts | Lazy-Load Modals & Exporters for 65.9% Vite Entry Reduction and Enforce Multi-Tab wf-autosave Collision & 3-Slot Recovery | custom | both | ✅ yes | mcp-tool-shop-org/world-forge @world-forge/editor@5.4.0 (dd5152e, PR #112). | · |
| Motion architecture & contracts | Promote Heterogeneous B-Masked glTF Anisotropy to Spatial ShaderMaterial in Godot 4.7 & Emit Hermetic UE 5.5 Interchange Descriptors | custom | both | ✅ yes | Godot 4.7-stable (5b4e0cb0f) Vulkan + mcp-tool-shop-org/facet PR #47 (cfc65c4). | · |
| Motion architecture & contracts | Ship One-Call bootContentPack Host, Shared Directed edgeGates, 0-SCC -87.4% Browser Subpaths, Fixed-Point v2 Districts, Headless Simulation CLI, & Opt-In C2 Combat | custom | both | ✅ yes | mcp-tool-shop-org/ai-rpg-engine v4.2.0 (PR #63 da48e51, Release v4.2.0, swarm-1798242907-3316). | · |
| Motion architecture & contracts | Ship Zero-Dep Wire Envelopes & Pure-TS SHA-256 Revisions in Schema and Layer Opt-In Bounded LRU --workspace Tools in MCP | custom | both | ✅ yes | mcp-tool-shop-org/world-forge v5.4.0 (dd5152e, PR #112, OIDC run 51885516603). | · |
| Motion architecture & contracts | Unwrap Producer-Serialized World Forge ProjectBundle v1 (.wfproject.json), Refuse .wfkit.json Kits, & Gate Asset-Bearing Room Deletions on 3-Way Re-Import | custom | both | ✅ yes | charter-worlds v1.0.0-rc.2 (63bd5e6), PR #57 CI run 51857302548 + CodeQL run 51857302686 + Release run 51858827567. | · |
| Rigging & skeletons | 24-Bone Radial Verlet Coat Drape + Buckle/Crease Weight Purification (VRMC_springBone) | python | animation | ✅ yes | armature feat/collision-aware-glb (c1abd15), Warden GLBs across S91_C01-C04_v12 and S88_W05/W06/R02/R03_v6. | · |
| Rigging & skeletons | Build Watertight IOR=1.376 Two-Layer Corneas (transmissionFactor=1.0), Audit Containment via Exact Solid-Angle Winding, & Gate Volumetric SSS on Closed 2-Manifolds | custom | both | ✅ yes | mcp-tool-shop-org/facet PR #46 (1d55c3b, E77 + Amendment 1, Blender 5.2.0 Cycles). | · |
| Rigging & skeletons | Coupled Bimanual HEMA Self-Collision IK, Parallel Twist Leaves, & Rigid Bracer/Pauldron Skinning | python | animation | ✅ yes | armature feat/collision-aware-glb (c1abd15), 30/30 pytest passing, Sprint 91 humanoid canon (7/7 5/5 PASS). | · |
| Rigging & skeletons | Cull Hidden Dual-Contouring Cavities, Pack Disjoint Heightfield UV0 Charts, & Reproject Tangent Normal/Anisotropy Maps via 3D Object Space | custom | both | ✅ yes | mcp-tool-shop-org/facet PR #48 (51fe791) & v0.14.0 (7600660), Blender 5.2.6 LTS. | · |
| Rigging & skeletons | Enforce OpenGL +Y Normals, IEC 61966-2-1 Linear Luminance, Final-UV MikkTSpace TANGENT, Warp/Open3D High-to-Low Baking, & Dual Master/KTX2 GLB Packing | custom | both | ✅ yes | mcp-tool-shop-org/facet PR #42 (b546e87) verified on drell_knight, mage_1024_cascade TRELLIS.2, and warden_hero. | · |
| Rigging & skeletons | Enforce Zero-Backface Baker Parity, Closed Orientable 2-Manifold S3, Binary KTX2 DFD + SHA-256 Survival, & Mark Godot 4.7 KTX2 sRGB Compensated/Experimental | custom | both | ✅ yes | mcp-tool-shop-org/facet PR #43 (c22a26e, CI 51894780796), Warp 1.20.1, Open3D 0.20.0, Blender 5.2.0, Godot 4.7.stable (5b4e0cb0f). | · |
| Rigging & skeletons | High-fidelity TRELLIS decimate with sliver cleanup (the fix for ribbon/shard armor artifacts) | blender | rigging | ✅ yes | RTX 5090 / Blender 5.0.1; blackguard.glb 817k verts/992k tris -> 150k-tri collapse -> cleanup -> 148k verts/149k tris (97,341 removed); UniRig WSL2 re-rig (28-bone skeleton + learned skin). | · |
| Rigging & skeletons | Pose rigid plate armor on a learned auto-rig: ROM cap + DQS bake + skin rigidify | blender | rigging | ✅ yes | RTX 5090 / Blender 5.0.1; blackguard hifi rig (28 bones); elbow cap 70deg, DQS preserve_volume, rigidify 0.75 on limb-armor verts; cross-family jury front 0/3 -> 2/3. | · |
| Rigging & skeletons | Relax Fur Comb Fields via Degree-Normalized Parallel Transport (+90 deg KHR_materials_anisotropy) & Emit 3-Segment 8-Vertex Breakup Cards | custom | both | ✅ yes | mcp-tool-shop-org/facet PR #47 (cfc65c4, CI 51941347081), Blender 5.2.6 LTS. | · |
| Rigging & skeletons | Rigid weapon on a hand→weapon_grip→weapon_tip bone chain | blender | rigging | ✅ yes |  | ✓ |
| Rigging & skeletons | Signed Back-to-Back Normal Solid-Wall DC Pairing + Multi-Morphology .pmbank Creature Pipeline | python | animation | ✅ yes | Windows 11 RTX 5090 (Watchdog armed, 1 GPU job at a time), facet FACET-DOGFOOD-01..07 + armature multimorph_mocap + S90_WB03_gargoyle_hover_v4 cleanup (2026-12-23..25). | · |
| Rigging & skeletons | TRELLIS.2-4B mesh → Blender rig → 8-dir sprite render pipeline | blender | rigging | ✅ yes |  | · |
| Rigging & skeletons | UniRig auto-rig (skeleton + learned skin) on RTX 5090 sm_120 via WSL2 — MEASURED | huggingface | rigging | ✅ yes |  | · |
| Combat animation craft | Scope Tick-Authoritative JRPG C2 to Round Timeline + Telegraphed Locks + Shield/Break, & Unify Seed-58 District Hysteresis Inside district-core | custom | both | ✅ yes | ai-rpg-engine v4.1.1 (0f59a9b) digest_spec_version: 2 (1e6 symmetric half-away-from-zero). | · |
| Motion verification & QA | All-Parts Deformed-Triangle Moller-Trumbore GLB Clip Scanner + Mandatory 4-Angle Proof Gate | python | animation | ✅ yes | Windows 11 RTX 5090 workstation, armature feat/collision-aware-glb (c1abd15), 30/30 pytest passing, 36 clips across 17 GLBs, Director Review Desk ledger 96 reviews (2026-12-25T00:23:16Z). | · |
| Motion verification & QA | Anchor the cross-family vision jury with a bug-free reference image (kill false positives on dark/ornate characters) | n/a | all-motion | ✅ yes | ollama-cloud jury (minimax-m3 / kimi-k2.6 / gemini-3-flash canary), refute-by-default 2-of-3; blackguard clean hifi rig fails rest+guard on hallucinated defects contradicted by full-res inspection. | · |
| Motion verification & QA | Contain External Zone IDs via Safe Filesystem Slugs + Symlink-Refusing Path Resolution & Separate Numeric, Visual, and Reconstruction Readiness States | python | both | ✅ yes | mcp-tool-shop-org/facet v0.13.0 (commit 9ca2e99, merge d5e21dc, Release run 51857272807). | · |
| Motion verification & QA | Disable Entry Controls Until Boot/Lazy Controller Wiring Completes & Enforce Fail-Closed Canon Corpus Exit Codes | custom | both | ✅ yes | charter-worlds v1.0.0 GA (9317cf8, OIDC Release run 51873944725) and downstream canon-corpus validation (76cfdc2, CI run 51859934080). | · |
| Motion verification & QA | Enforce 4-Tier SemanticMappingPolicy, Thin ContentPack Conformance Verification, Clean ExportResult.debug, & O_NOFOLLOW Exporter Containment | custom | both | ✅ yes | mcp-tool-shop-org/world-forge v5.4.0 (dd5152e, PR #112, OIDC run 51885516603). | · |
| Motion verification & QA | Fix Non-Mutating Event Compaction with Monotonic Sequence Watermarks (Without Claiming Causal Replay) & Extract Pure Full-Round Batch Simulation CLI | custom | both | ✅ yes | ai-rpg-engine v4.1.1 (0f59a9b) + charter-worlds v1.0.0-rc.2 (63bd5e6) CW1. gzip snapshot codec. | · |
| Motion verification & QA | Upstream GLB Rig-Deformation Preflight (--check-rig-deformation in facet v0.12.3) | python | animation | ✅ yes | mcp-tool-shop-org/facet v0.12.3 (fd7b708), T127 + 1,573 test suite. | · |
| Motion verification & QA | Use Post-rAF canvas.toDataURL() Instead of element.screenshot() Under Strict style-src 'self' CSP on WebKit & Run Single-Frame AxeBuilder.setLegacyMode(true) | custom | both | ✅ yes | charter-worlds v1.0.0-rc.2 (63bd5e6), CI run 51857302548 (e2e-browser-smoke chromium, e2e-firefox-smoke, e2e-webkit-smoke all green, 86 axe WCAG 2.1 AA audits, 0 CSP/console errors). | · |
| Text-to-motion & motion synthesis | Distill Reference Clips into Geodesic SO(3) Symbolic Motion Specs and Compile to glTF 2.0 CUBICSPLINE & 1,584 B .pmbank | custom | both | ✅ yes | mcp-tool-shop-org/armature v0.12.0 (81deff7, PR #55, rehearsal run 51880290702). | · |
| Motion data licensing doctrine | Portable PIPELINE_STACK.json + Live Environment Drift Exit-4 ANDON Auditor (facet v0.12.3) | python | both | ✅ yes | mcp-tool-shop-org/facet v0.12.3 (fd7b708), 1,573 total / 1,516 hermetic tests, Release run 51748610727. | · |
| Identity & face preservation | Protect Painted Facial Stubble via --facial-follicle-guard (3D AO + 478-pt Mask) & Band-Limit Procedural Skin Pores with UV-Jacobian Nyquist Clamping | custom | both | ✅ yes | mcp-tool-shop-org/facet PR #46 (1d55c3b, CI 51926102749). | · |
| Repaint QA gate | Compress Zero-Dominated Facial Morphs with Core glTF 2.0 accessor.sparse & Package <25 MB UASTC+Zstd KTX2 Runtime GLBs | custom | both | ✅ yes | mcp-tool-shop-org/facet PR #48 (51fe791) & v0.14.0 (7600660), Khronos ktx v4.4.2, Blender 5.2.6 LTS. | · |
| Repaint QA gate | Gate O-Voxel Metallic De-Biasing at >=45% Saturation, Enforce 0.28 Non-Chalk Roughness Floor, & Isolate Okabe-Ito Unlit Domain Maps | custom | both | ✅ yes | mcp-tool-shop-org/facet PR #45 (98811dc, CI 51910962324 / CodeQL 51910957495). | · |
| Repaint QA gate | Mask Shared-Atlas Micro-Presets with spec_a=255 Identity, RGBA Alpha sheenRoughnessTexture, & 4x FFT Nyquist Clamping | custom | both | ✅ yes | mcp-tool-shop-org/facet PR #47 (cfc65c4), Blender 5.2.6 LTS Cycles. | · |
| Repaint QA gate | Run Conductor-Aware Log-RGB Guided Delighting, O-Voxel Pseudo-Metallic De-Biasing, & Double-Wall 13-Class 3D Material Segmentation (D1-D4) | custom | both | ✅ yes | mcp-tool-shop-org/facet PR #44 (e2334b0, E76, CI 51904474513), RTX 5090 Blender 5.2.0 Cycles OptiX + local SigLIP 2. | · |

## Recommended shortlist

Top `recommended` / `runner-up` picks per lane, by try-first order. `Evidence` ▣ measured-on-rig is the strongest tier.

| Lane | ↓ | Recipe | Engine | Applies | Evidence | Comm | ✓ |
|---|---|---|---|---|---|---|---|
| Motion architecture & contracts | 1 | [Bind All 8 Vertices of Groom Cards to Root Midpoint & Guard Godot 4.7 KTX2 sRGB Compensation Behind Opt-In Flag](motion-arch.md) | godot4 | both | ▣ measured | ✅ yes |  |
| Motion architecture & contracts | 1 | [Boot ContentPacks via ModuleBootContext in @ai-rpg-engine/modules/host, Break Upward Barrel Cycles with Zero-Dep Leaf Files, & Enforce Shared Edge/Hazard Gates](motion-arch.md) | custom | both | ▣ measured | ✅ yes |  |
| Motion architecture & contracts | 1 | [Controlled 4-Arm Wan 2.2 Proxy Relaxation A/B (With Action/Identity Vetoes) + Capability-Negotiated MCP 2026-07-28 Symbolic Handles](motion-arch.md) | comfyui | animation | ▸ reproduced | ✅ yes |  |
| Motion architecture & contracts | 1 | [Convert OpenXR Face Tracking <-> 383-D GNM Expressions & Consume quad_uvs_udim (1001-1007) for Single-Atlas glTF/KTX2](motion-arch.md) | custom | both | primary-source-confirmed | ✅ yes |  |
| Motion architecture & contracts | 1 | [Deliver Facet/Armature 3D Assets to Charter Worlds Web Player as Calibrated 8-Dir RGBA WebP Standees (Keep WebGL2 depth:false Core <= 27.5 KiB; Native GLB for Godot/glTF)](motion-arch.md) | blender | sprites | ▸ reproduced | ✅ yes |  |
| Motion architecture & contracts | 1 | [Four-Record Cross-Morphology semantic_binding_v1 Architecture (Canon / Binding / Rig-Controls / Performance)](motion-arch.md) | python | both | ▸ reproduced | ✅ yes |  |
| Motion architecture & contracts | 1 | [Lazy-Load Modals & Exporters for 65.9% Vite Entry Reduction and Enforce Multi-Tab wf-autosave Collision & 3-Slot Recovery](motion-arch.md) | custom | both | ▣ measured | ✅ yes |  |
| Motion architecture & contracts | 1 | [Promote Heterogeneous B-Masked glTF Anisotropy to Spatial ShaderMaterial in Godot 4.7 & Emit Hermetic UE 5.5 Interchange Descriptors](motion-arch.md) | custom | both | ▣ measured | ✅ yes |  |
| Motion architecture & contracts | 1 | [Ship One-Call bootContentPack Host, Shared Directed edgeGates, 0-SCC -87.4% Browser Subpaths, Fixed-Point v2 Districts, Headless Simulation CLI, & Opt-In C2 Combat](motion-arch.md) | custom | both | ▣ measured | ✅ yes |  |
| Motion architecture & contracts | 1 | [Ship Zero-Dep Wire Envelopes & Pure-TS SHA-256 Revisions in Schema and Layer Opt-In Bounded LRU --workspace Tools in MCP](motion-arch.md) | custom | both | ▣ measured | ✅ yes |  |
| Motion architecture & contracts | 1 | [Unwrap Producer-Serialized World Forge ProjectBundle v1 (.wfproject.json), Refuse .wfkit.json Kits, & Gate Asset-Bearing Room Deletions on 3-Way Re-Import](motion-arch.md) | custom | both | ▣ measured | ✅ yes |  |
| Motion architecture & contracts | 2 | [5-Site Synchronized MCP Version Gate, --self-check [--json], & Pure Tag-Push Immutable Releases](motion-arch.md) | python | both | ▣ measured | ✅ yes |  |
| Motion architecture & contracts | 2 | [Godot 4 consumption pattern (AnimatedSprite2D + Skeleton2D / Spine runtime)](motion-arch.md) | n/a | godot4-integration | ▸ reproduced | ✅ yes | ✓ |
| Motion architecture & contracts | 2 | [Motion cage rendered per direction (8-view orthographic batch)](motion-arch.md) | blender | rig-proxy-lane | ▸ reproduced | ✅ yes | ✓ |
| Motion architecture & contracts | 2 | [Per-character animation contract (manifest)](motion-arch.md) | n/a | all-motion | ▸ reproduced | ✅ yes | ✓ |
| Motion architecture & contracts | 2 | [Sprite-sheet packing and atlas layout (JSON-hash / row-per-animation)](motion-arch.md) | n/a | all-motion | ▸ reproduced | ✅ yes | ✓ |
| Motion architecture & contracts | 2 | [UE5 Paper2D consumption pattern (Sprites + Flipbooks)](motion-arch.md) | n/a | ue5-integration | ▸ reproduced | ⚠ cond | ✓ |
| Motion architecture & contracts | 6 | [3-lane production model (rig-proxy / AI-polish / manual-keyframe)](motion-arch.md) | n/a | all-motion | · community | ✅ yes | ✓ |
| Motion architecture & contracts | 6 | [8-direction consistency strategy (5 unique + 3 mirrored)](motion-arch.md) | n/a | all-motion | · community | ✅ yes | ✓ |
| Motion architecture & contracts | 6 | [JRPG frame budget table (idle/walk/attack/hurt/death)](motion-arch.md) | n/a | all-motion | · community | ✅ yes | ✓ |
| Motion architecture & contracts | 6 | [Layer separation strategy (body / weapon / shadow / fx)](motion-arch.md) | n/a | all-motion | · community | ✅ yes | ✓ |
| Rigging & skeletons | 1 | [24-Bone Radial Verlet Coat Drape + Buckle/Crease Weight Purification (VRMC_springBone)](rigging.md) | python | animation | ▣ measured | ✅ yes |  |
| Rigging & skeletons | 1 | [Build Watertight IOR=1.376 Two-Layer Corneas (transmissionFactor=1.0), Audit Containment via Exact Solid-Angle Winding, & Gate Volumetric SSS on Closed 2-Manifolds](rigging.md) | custom | both | ▣ measured | ✅ yes |  |
| Rigging & skeletons | 1 | [Coupled Bimanual HEMA Self-Collision IK, Parallel Twist Leaves, & Rigid Bracer/Pauldron Skinning](rigging.md) | python | animation | ▣ measured | ✅ yes |  |
| Rigging & skeletons | 1 | [Cull Hidden Dual-Contouring Cavities, Pack Disjoint Heightfield UV0 Charts, & Reproject Tangent Normal/Anisotropy Maps via 3D Object Space](rigging.md) | custom | both | ▣ measured | ✅ yes |  |
| Rigging & skeletons | 1 | [Enforce OpenGL +Y Normals, IEC 61966-2-1 Linear Luminance, Final-UV MikkTSpace TANGENT, Warp/Open3D High-to-Low Baking, & Dual Master/KTX2 GLB Packing](rigging.md) | custom | both | ▣ measured | ✅ yes |  |
| Rigging & skeletons | 1 | [Enforce Zero-Backface Baker Parity, Closed Orientable 2-Manifold S3, Binary KTX2 DFD + SHA-256 Survival, & Mark Godot 4.7 KTX2 sRGB Compensated/Experimental](rigging.md) | custom | both | ▣ measured | ✅ yes |  |
| Rigging & skeletons | 1 | [High-fidelity TRELLIS decimate with sliver cleanup (the fix for ribbon/shard armor artifacts)](rigging.md) | blender | rigging | ▣ measured | ✅ yes |  |
| Rigging & skeletons | 1 | [MediaPipe Face Landmarker V2 (478-Point Mesh + 51 ARKit Blendshapes) -> facet hero_face_hands Facial Driver](rigging.md) | python | animation | ▸ reproduced | ✅ yes |  |
| Rigging & skeletons | 1 | [Pose rigid plate armor on a learned auto-rig: ROM cap + DQS bake + skin rigidify](rigging.md) | blender | rigging | ▣ measured | ✅ yes |  |
| Rigging & skeletons | 1 | [Relax Fur Comb Fields via Degree-Normalized Parallel Transport (+90 deg KHR_materials_anisotropy) & Emit 3-Segment 8-Vertex Breakup Cards](rigging.md) | custom | both | ▣ measured | ✅ yes |  |
| Rigging & skeletons | 1 | [Rigid weapon on a hand→weapon_grip→weapon_tip bone chain](rigging.md) | blender | rigging | ▣ measured | ✅ yes | ✓ |
| Rigging & skeletons | 1 | [Signed Back-to-Back Normal Solid-Wall DC Pairing + Multi-Morphology .pmbank Creature Pipeline](rigging.md) | python | animation | ▣ measured | ✅ yes |  |
| Rigging & skeletons | 1 | [TRELLIS.2-4B mesh → Blender rig → 8-dir sprite render pipeline](rigging.md) | blender | rigging | ▣ measured | ✅ yes |  |
| Rigging & skeletons | 1 | [Target GNMVariant.BODY v4.0 (37,105v Linear+LBS, 88-Joint Swing-Twist / 64-Joint Collapse) with Deep-Squat Pose Guard](rigging.md) | custom | both | primary-source-confirmed | ✅ yes |  |
| Rigging & skeletons | 1 | [UniRig auto-rig (skeleton + learned skin) on RTX 5090 sm_120 via WSL2 — MEASURED](rigging.md) | huggingface | rigging | ▣ measured | ✅ yes |  |
| Rigging & skeletons | 1 | [glTF 2.0 accessor.sparse.count >= 1 Head-Mesh Split, Pre-Morph Topology Admission, & Conditional DC Shell Pairing](rigging.md) | python | animation | ▸ reproduced | ✅ yes |  |
| Rigging & skeletons | 2 | [Auto-rigger license landscape: UniRig MIT vs Rigify GPL vs AccuRIG EULA vs Auto-Rig Pro paid vs Mixamo NC-redistribute](rigging.md) | n/a | rigging | ▸ reproduced | ✅ yes | ✓ |
| Rigging & skeletons | 2 | [Rigify — Blender's bundled modular auto-rigger](rigging.md) | blender | rigging | ▸ reproduced | ✅ yes | ✓ |
| Rigging & skeletons | 2 | [UniRig Hugging Face checkpoints: what is actually downloadable vs. coming soon](rigging.md) | huggingface | rigging | ▸ reproduced | ✅ yes | ✓ |
| Rigging & skeletons | 2 | [UniRig SIGGRAPH 2025 / ACM TOG paper: arXiv:2504.12451, DOI 10.1145/3730930](rigging.md) | custom | rigging | ▸ reproduced | ✅ yes | ✓ |
| Rigging & skeletons | 2 | [UniRig commercial license: MIT on code AND released HuggingFace checkpoints](rigging.md) | n/a | rigging | ▸ reproduced | ✅ yes | ✓ |
| Rigging & skeletons | 2 | [UniRig community adoption and real-pipeline usage evidence (2025-2026)](rigging.md) | python | rigging | ▸ reproduced | ✅ yes | ✓ |
| Rigging & skeletons | 2 | [UniRig in the studio flow: TRELLIS.2 mesh → UniRig rig → weapon_grip chain → Blender 8-dir render](rigging.md) | blender | rigging | ▸ reproduced | ✅ yes | ✓ |
| Rigging & skeletons | 2 | [UniRig input mesh requirements and output format spec](rigging.md) | huggingface | rigging | ▸ reproduced | ✅ yes | ✓ |
| Rigging & skeletons | 2 | [UniRig redistribution, sublicensing, and commercial derivative works under MIT](rigging.md) | n/a | rigging | ▸ reproduced | ✅ yes | ✓ |
| Rigging & skeletons | 2 | [UniRig skeleton tree tokenization: DFS ordering + 256-bin coordinate discretization](rigging.md) | huggingface | rigging | ▸ reproduced | ✅ yes | ✓ |
| Rigging & skeletons | 2 | [UniRig stage 1: OPT-125M autoregressive skeleton GPT over 3DShape2Vecset geometry encoding](rigging.md) | huggingface | rigging | ▸ reproduced | ✅ yes | ✓ |
| Rigging & skeletons | 2 | [UniRig stage 2: bone-point cross-attention skinning with geodesic distance refinement](rigging.md) | huggingface | rigging | ▸ reproduced | ⚠ cond | ✓ |
| Rigging & skeletons | 4 | [UniRig inference speed: 1-5 second end-to-end rigging claim vs. commercial baselines](rigging.md) | huggingface | rigging | · single-run | ✅ yes | ✓ |
| Rigging & skeletons | 4 | [UniRig — VAST-AI/Tsinghua autoregressive skeleton predictor (SIGGRAPH 2025, MIT)](rigging.md) | huggingface | rigging | · single-run | ⚠ cond | ✓ |
| Rigging & skeletons | 6 | [Auto-Rig Pro — paid Blender add-on for rigging + mocap retargeting](rigging.md) | blender | rigging | · community | ✅ yes | ✓ |
| Rigging & skeletons | 6 | [Blender NLA strip + orthographic multi-camera sprite-sheet render](rigging.md) | blender | rigging | · community | ✅ yes | ✓ |
| Rigging & skeletons | 6 | [Blender humanoid armature bone hierarchy for 2.5D sprite motion](rigging.md) | blender | rigging | · community | ✅ yes | ✓ |
| Rigging & skeletons | 6 | [UniRig on non-humanoid / exotic meshes — decisive advantage, honest quality ceiling](rigging.md) | blender | rigging | · community | ✅ yes | ✓ |
| Rigging & skeletons | 6 | [UniRig skeleton cleanup workflow — the manual pass every non-humanoid needs](rigging.md) | blender | rigging | · community | ✅ yes | ✓ |
| Rigging & skeletons | 6 | [UniRig skeleton → mocap retarget: non-standard bone-name remap via ARP Remap or Blender Retarget addon](rigging.md) | blender | rigging | · community | ✅ yes | ✓ |
| Rigging & skeletons | 8 | [AccuRIG 2 — Reallusion free auto-rigger with ActorCore motion library](rigging.md) | custom | rigging | · community | ✅ yes | ✓ |
| AI motion models | 2 | [ControlNet OpenPose / DWPose — pose-driven repaint pass](ai-motion.md) | comfyui | walk, idle, attack, hurt, death — POSE REPAINT only; rigid props still require separate rig layer | ▸ reproduced | ⚠ cond | ✓ |
| AI motion models | 4 | [Qwen-Image-Edit-2511 — painterly style repaint / face-preserve pass](ai-motion.md) | python | style recovery, face-preserve repaint, idle/walk frame polish — all animation stages after proxy render | · single-run | ✅ yes | ✓ |
| Inbetweening & interpolation | 1 | [glTF 2.0 CUBICSPLINE <-> Blender 5.2 channelbag Trisected Bezier Bijection + Shared Locomotion Phase, Residual Sidecar, & Post-Tune IK Re-Solve](inbetween.md) | python | animation | ▸ reproduced | ✅ yes |  |
| Inbetweening & interpolation | 2 | [ComfyUI-Frame-Interpolation (Fannovel16) — production integration node](inbetween.md) | comfyui | walk-cycle, attack-swing, any-sprite-animation, comfyui-pipeline | ▸ reproduced | ⚠ cond | ✓ |
| Inbetweening & interpolation | 2 | [FILM: Frame Interpolation for Large Motion (Google, ECCV 2022)](inbetween.md) | python | attack-swing, dodge-burst, sparse-2-key-poses, large-displacement | ▸ reproduced | ✅ yes | ✓ |
| Inbetweening & interpolation | 4 | [Large-displacement vs smooth-displacement: FILM vs RIFE decision principle](inbetween.md) | n/a | attack-swing, walk-cycle, any-sprite-animation | · single-run | ✅ yes | ✓ |
| Inbetweening & interpolation | 4 | [Thin-limb and contact-pose artifact cleanup (post-interpolation)](inbetween.md) | n/a | attack-swing, walk-cycle, any-thin-limb-sprite | · single-run | ✅ yes |  |
| Inbetweening & interpolation | 6 | [4-6 Keypose → Inbetween → Palette Cleanup workflow](inbetween.md) | comfyui | walk-cycle, attack-swing, any-sprite-animation | · community | ✅ yes |  |
| Cloud GPU workers | 1 | [Fail Closed on Unimplemented World-Model Backends in ws_worker.py (Never Spoof Real modelId Over Mock Frames) & Keep SpendGuard Server-Owned](cloud-workers.md) | python | video | ▸ reproduced | ✅ yes |  |
| Cloud GPU workers | 2 | [ComfyUI-as-serverless pattern (platform-agnostic)](cloud-workers.md) | custom | cloud-compute/pipeline | ▸ reproduced | ✅ yes | ✓ |
| Cloud GPU workers | 2 | [Modal custom Python pipeline on H100/H200/B200](cloud-workers.md) | modal | cloud-compute/pipeline | ▸ reproduced | ✅ yes | ✓ |
| Cloud GPU workers | 2 | [RunPod serverless ComfyUI worker](cloud-workers.md) | runpod | cloud-compute/pipeline | ▸ reproduced | ✅ yes | ✓ |
| Cloud GPU workers | 2 | [fal.ai serverless media API and custom deployment](cloud-workers.md) | fal | cloud-compute/pipeline | ▸ reproduced | ✅ yes | ✓ |
| Cloud GPU workers | 4 | [Replicate Cog custom model deployment](cloud-workers.md) | replicate | cloud-compute/pipeline | ▸ reproduced | ✅ yes | ✓ |
| Cloud GPU workers | 6 | [Cloud worker pipeline architecture (input/output contract)](cloud-workers.md) | custom | cloud-compute/pipeline | · community | ✅ yes | ✓ |
| Combat animation craft | 1 | [Scope Tick-Authoritative JRPG C2 to Round Timeline + Telegraphed Locks + Shield/Break, & Unify Seed-58 District Hysteresis Inside district-core](combat-craft.md) | custom | both | ▣ measured | ✅ yes |  |
| Combat animation craft | 2 | [Attack structure: anticipation → active/hit frame → follow-through → recovery](combat-craft.md) | n/a | attack | ▸ reproduced | ✅ yes | ✓ |
| Combat animation craft | 2 | [Author the 6 battle key-poses to biomechanical targets (hand-author, don't retarget, don't guess)](combat-craft.md) | blender | all-motion | ▸ reproduced | ✅ yes |  |
| Combat animation craft | 2 | [Exaggeration for small sprites: push poses 30–50% beyond naturalistic to survive the pixel grid](combat-craft.md) | n/a | attack | ▸ reproduced | ✅ yes | ✓ |
| Combat animation craft | 2 | [Follow-through and overlapping action: capes, hair, cloth settle after the primary motion ends](combat-craft.md) | n/a | all-motion | ▸ reproduced | ✅ yes | ✓ |
| Combat animation craft | 2 | [Hit-stop / freeze frame: the moment of impact is held to deliver game feel](combat-craft.md) | n/a | attack | ▸ reproduced | ✅ yes | ✓ |
| Combat animation craft | 2 | [Idle loop discipline: seamless loop, breathing breath, foot-contact discipline](combat-craft.md) | n/a | idle | ▸ reproduced | ✅ yes | ✓ |
| Combat animation craft | 2 | [Key-pose-first authoring: extremes before breakdowns before inbetweens](combat-craft.md) | n/a | attack | ▸ reproduced | ✅ yes | ✓ |
| Combat animation craft | 2 | [Readable silhouette: every key pose reads at thumbnail size in all 8 directions](combat-craft.md) | n/a | attack | ▸ reproduced | ✅ yes | ✓ |
| Combat animation craft | 2 | [Slow-in / slow-out (ease in/out): spacing that makes attacks feel weighted, not mechanical](combat-craft.md) | n/a | attack | ▸ reproduced | ✅ yes | ✓ |
| Combat animation craft | 2 | [Smear / multi-position blur frame: one frame captures the full arc of a fast swing](combat-craft.md) | n/a | attack | ▸ reproduced | ✅ yes | ✓ |
| Motion verification & QA | 1 | [All-Parts Deformed-Triangle Moller-Trumbore GLB Clip Scanner + Mandatory 4-Angle Proof Gate](motion-verify.md) | python | animation | ▣ measured | ✅ yes |  |
| Motion verification & QA | 1 | [Anchor the cross-family vision jury with a bug-free reference image (kill false positives on dark/ornate characters)](motion-verify.md) | n/a | all-motion | ▣ measured | ✅ yes |  |
| Motion verification & QA | 1 | [Contain External Zone IDs via Safe Filesystem Slugs + Symlink-Refusing Path Resolution & Separate Numeric, Visual, and Reconstruction Readiness States](motion-verify.md) | python | both | ▣ measured | ✅ yes |  |
| Motion verification & QA | 1 | [Direct ai-edge-litert face_landmarker.task Conformance Gate & canonical_face_model.obj Face-Triplet UV Bijection](motion-verify.md) | python | animation | ▸ reproduced | ✅ yes |  |
| Motion verification & QA | 1 | [Disable Entry Controls Until Boot/Lazy Controller Wiring Completes & Enforce Fail-Closed Canon Corpus Exit Codes](motion-verify.md) | custom | both | ▣ measured | ✅ yes |  |
| Motion verification & QA | 1 | [Enforce 4-Tier SemanticMappingPolicy, Thin ContentPack Conformance Verification, Clean ExportResult.debug, & O_NOFOLLOW Exporter Containment](motion-verify.md) | custom | both | ▣ measured | ✅ yes |  |
| Motion verification & QA | 1 | [Fix Non-Mutating Event Compaction with Monotonic Sequence Watermarks (Without Claiming Causal Replay) & Extract Pure Full-Round Batch Simulation CLI](motion-verify.md) | custom | both | ▣ measured | ✅ yes |  |
| Motion verification & QA | 1 | [Upstream GLB Rig-Deformation Preflight (--check-rig-deformation in facet v0.12.3)](motion-verify.md) | python | animation | ▣ measured | ✅ yes |  |
| Motion verification & QA | 2 | [Frame-to-frame face identity / no-mutation detector](motion-verify.md) | python | verify | ▸ reproduced | ⚠ cond | ✓ |
| Motion verification & QA | 2 | [Frame-to-frame temporal LPIPS / SSIM consistency](motion-verify.md) | python | verify | ▸ reproduced | ✅ yes | ✓ |
| Motion verification & QA | 2 | [Use Post-rAF canvas.toDataURL() Instead of element.screenshot() Under Strict style-src 'self' CSP on WebKit & Run Single-Frame AxeBuilder.setLegacyMode(true)](motion-verify.md) | custom | both | ▣ measured | ✅ yes |  |
| Motion verification & QA | 6 | [Foot-contact / no-slide detector](motion-verify.md) | python | verify | · community | ⚠ cond | ✓ |
| Motion verification & QA | 6 | [Root / foot-anchor canvas stability check](motion-verify.md) | python | verify | · community | ✅ yes | ✓ |
| Motion verification & QA | 6 | [SigLIP2 / CLIP identity-to-reference across animation frames](motion-verify.md) | python | verify | · community | ✅ yes | ✓ |
| Motion verification & QA | 6 | [Silhouette readability check (thumbnail-scale alpha legibility)](motion-verify.md) | python | verify | · community | ✅ yes | ✓ |
| Motion verification & QA | 6 | [Weapon length/tip continuity detector](motion-verify.md) | python | verify | · community | ✅ yes | ✓ |
| Commercial mocap & animation libraries | 2 | [Cascadeur (Nekki) — AI-assisted keyframe animation tool with commercial output](mocap-libraries.md) | custom | locomotion, combat, physics-driven action, creature (any skeleton the artist builds) | ▸ reproduced | ⚠ cond | ✓ |
| Commercial mocap & animation libraries | 2 | [Fab (Epic) marketplace — mocap animation packs (Standard License)](mocap-libraries.md) | unreal | locomotion, combat, idle, death (humanoid; creature packs available per-seller) | ▸ reproduced | ✅ yes | ✓ |
| Commercial mocap & animation libraries | 2 | [MoCap Online — Unity/Unreal game-ready mocap packs](mocap-libraries.md) | custom | locomotion, combat, shooter, athletic, death (humanoid) | ▸ reproduced | ⚠ cond | ✓ |
| Commercial mocap & animation libraries | 2 | [Reallusion ActorCore — per-clip commercial mocap library](mocap-libraries.md) | custom | locomotion, combat, social, death (humanoid; some creature packs available) | ▸ reproduced | ✅ yes | ✓ |
| Commercial mocap & animation libraries | 6 | [Move.ai — video-to-mocap cloud service (markerless, commercial output)](mocap-libraries.md) | custom | locomotion, combat, performance capture (humanoid performers only) | · single-run | ⚠ cond | ✓ |
| Open mocap datasets & license traps | 2 | [100STYLE — Edinburgh Locomotion Style Dataset](mocap-datasets.md) | n/a | locomotion/stylized-motion | ▸ reproduced | ✅ yes | ✓ |
| Open mocap datasets & license traps | 5 | [Truebones — Commercial Creature & Human Mocap Library](mocap-datasets.md) | n/a | creature/locomotion/combat | partial | ✅ yes | ✓ |
| Text-to-motion & motion synthesis | 1 | [Distill Reference Clips into Geodesic SO(3) Symbolic Motion Specs and Compile to glTF 2.0 CUBICSPLINE & 1,584 B .pmbank](motion-gen.md) | custom | both | ▣ measured | ✅ yes |  |
| Driving & reference video sources | 2 | [DWPose pose extraction from own footage (Apache-2.0, commercial-clean)](driving-video.md) | python | pose-extract | ▸ reproduced | ✅ yes | ✓ |
| Driving & reference video sources | 2 | [Rotoscoping from own reference footage (oldest clean technique — no derivative risk)](driving-video.md) | custom | driving-video | ▸ reproduced | ✅ yes | ✓ |
| Driving & reference video sources | 2 | [Shoot-your-own reference video (the always-clean driving source)](driving-video.md) | custom | driving-video | ▸ reproduced | ✅ yes | ✓ |
| Driving & reference video sources | 4 | [MediaPipe Pose extraction from own footage (Apache-2.0, commercial-clean)](driving-video.md) | python | pose-extract | ▸ reproduced | ✅ yes | ✓ |
| Driving & reference video sources | 4 | [Public-domain / CC0 video (Internet Archive, Prelinger) as driving reference](driving-video.md) | n/a | driving-video | ▸ reproduced | ⚠ cond | ✓ |
| Retargeting onto stylized rigs | 2 | [Auto-Rig Pro — Remap (retargeting) module](retarget.md) | blender | retarget | ▸ reproduced | ✅ yes | ✓ |
| Retargeting onto stylized rigs | 2 | [Bake to Action → 8-camera ortho render handoff](retarget.md) | blender | retarget | ▸ reproduced | ✅ yes | ✓ |
| Retargeting onto stylized rigs | 2 | [Rokoko Blender plugin — retargeting module](retarget.md) | blender | retarget | ▸ reproduced | ✅ yes | ✓ |
| Retargeting onto stylized rigs | 6 | [Foot IK lock + bake — eliminating foot-slide post-retarget](retarget.md) | blender | foot-ik | · community | ✅ yes | ✓ |
| Retargeting onto stylized rigs | 6 | [Non-humanoid retarget strategy — additive layers + hand-authoring](retarget.md) | blender | non-humanoid | · community | ✅ yes | ✓ |
| Motion data licensing doctrine | 1 | [Pin Google GNM v4.0 (Apache-2.0) Checkpoints by SHA-256 & Preserve Consented-Scan MIA Provenance](motion-licensing.md) | custom | both | primary-source-confirmed | ✅ yes |  |
| Motion data licensing doctrine | 1 | [Portable PIPELINE_STACK.json + Live Environment Drift Exit-4 ANDON Auditor (facet v0.12.3)](motion-licensing.md) | python | both | ▣ measured | ✅ yes |  |
| Motion data licensing doctrine | 1 | [Replace Fail-Open UNSPECIFIED / Substring Model License Guessing With Digest-Bound in-toto + SPDX Evidence Receipts](motion-licensing.md) | python | sprites | ▸ reproduced | ✅ yes |  |
| Motion data licensing doctrine | 2 | ["Royalty-free" ≠ "do anything" — the Mixamo case](motion-licensing.md) | n/a | licensing | ▸ reproduced | ⚠ cond | ✓ |
| Motion data licensing doctrine | 2 | [Academic mocap datasets are non-commercial — AMASS, Human3.6M, HumanAct12](motion-licensing.md) | n/a | licensing | ▸ reproduced | ⛔ no | ✓ |
| Motion data licensing doctrine | 2 | [Creative Commons license variants — which are shippable in a commercial game](motion-licensing.md) | n/a | licensing | ▸ reproduced | ⚠ cond | ✓ |
| Motion data licensing doctrine | 2 | [Engine marketplace motion grants — incorporated-use only, no raw redistribution](motion-licensing.md) | n/a | licensing | ▸ reproduced | ⚠ cond | ✓ |
| Motion data licensing doctrine | 2 | [The SMPL / SMPL-X body-model poison — research-only even with clean motion data](motion-licensing.md) | n/a | licensing | ▸ reproduced | ⛔ no | ✓ |
| Motion data licensing doctrine | 2 | [The non-commercial training-data poison rule (AMASS / HumanML3D)](motion-licensing.md) | n/a | licensing | ▸ reproduced | ⛔ no | ✓ |
| Motion data licensing doctrine | 2 | [The safe-harbor recipe for shippable motion](motion-licensing.md) | n/a | all-motion | ▸ reproduced | ✅ yes | ✓ |
| Motion data licensing doctrine | 6 | [Data license governs — not the code license](motion-licensing.md) | n/a | licensing | · community | ⚠ cond | ✓ |
| Structure-preserving repaint (ControlNet) | 4 | [Depth-from-mesh + Qwen-Image-Edit-2511 + InstantX ControlNet-Union repaint](repaint-controlnet.md) | comfyui | repaint | · single-run | ✅ yes |  |
| Structure-preserving repaint (ControlNet) | 6 | [Depth + Lineart/AnyLine ControlNet stack for 3D-render-to-painterly repaint](repaint-controlnet.md) | comfyui | repaint | · community | ⚠ cond | ✓ |
| Structure-preserving repaint (ControlNet) | 6 | [Render depth + normal passes directly from the TRELLIS.2 mesh (Blender Cycles) for ControlNet input](repaint-controlnet.md) | custom | repaint | · community | ✅ yes | ✓ |
| Structure-preserving repaint (ControlNet) | 6 | [Structure-from-ControlNet, style-from-LoRA decomposition principle](repaint-controlnet.md) | n/a | repaint | · community | ✅ yes | ✓ |
| Structure-preserving repaint (ControlNet) | 6 | [Tile ControlNet + Ultimate SD Upscale for painterly detail recovery after repaint](repaint-controlnet.md) | comfyui | repaint | · community | ⚠ cond | ✓ |
| Structure-preserving repaint (ControlNet) | 6 | [xinsir controlnet-union-sdxl-1.0 ProMax multi-condition repaint (SDXL base)](repaint-controlnet.md) | comfyui | repaint | · single-run | ✅ yes | ✓ |
| House-style injection | 2 | [B-LoRA: content/style-separated LoRA training (SDXL blocks 4 + 5)](style-injection.md) | comfyui | LoRA training and inference — separate style injection from content fidelity on SDXL | ▸ reproduced | ⚠ cond | ✓ |
| House-style injection | 2 | [House-palette color-grade transfer — post-repaint color lock](style-injection.md) | comfyui | post-repaint pass — runs after the LoRA/IP-Adapter repaint to lock output to the approved house palette | ▸ reproduced | ✅ yes | ✓ |
| House-style injection | 2 | [IP-Adapter Plus — style-transfer mode from a reference sprite](style-injection.md) | comfyui | repaint — inject painterly style from an approved reference sprite; complements ControlNet structure | ▸ reproduced | ⚠ cond | ✓ |
| House-style injection | 2 | [Studio house-style LoRA injected during the repaint pass](style-injection.md) | comfyui | repaint — any frame: idle, walk, attack, death; works alongside ControlNet-depth | ▸ reproduced | ✅ yes | ✓ |
| House-style injection | 2 | [img2img denoise strength — style/fidelity tradeoff window](style-injection.md) | comfyui | any img2img repaint pass; tuning the balance between injected style and preserved mesh layout | ▸ reproduced | ✅ yes | ✓ |
| House-style injection | 6 | [Avoiding style-bleed and over-stylization — selective block targeting for LoRAs](style-injection.md) | comfyui | LoRA inference — prevent house LoRA from over-stylizing face or weapon regions | · community | ✅ yes | ✓ |
| Identity & face preservation | 1 | [Apache-2.0 FaceMesh V2 FACEMESH_FACE_OVAL + 4x4 Metric Yaw Mask (Replaces Non-Commercial InsightFace)](identity-preserve.md) | python | turnaround | ▸ reproduced | ✅ yes |  |
| Identity & face preservation | 1 | [Protect Painted Facial Stubble via --facial-follicle-guard (3D AO + 478-pt Mask) & Band-Limit Procedural Skin Pores with UV-Jacobian Nyquist Clamping](identity-preserve.md) | custom | both | ▣ measured | ✅ yes |  |
| Identity & face preservation | 2 | [IP-Adapter (base, ViT-bigG) reference-image identity conditioning](identity-preserve.md) | comfyui | identity | ▸ reproduced | ✅ yes | ✓ |
| Identity & face preservation | 2 | [Masked-face differential-denoise repaint (preserve the approved face)](identity-preserve.md) | comfyui | identity | ▸ reproduced | ✅ yes | ✓ |
| Identity & face preservation | 5 | [Cross-frame face region anchor — locking identity across animation frames](identity-preserve.md) | comfyui | identity | community-confirmed-primary-source | ✅ yes |  |
| Rigid-weapon compositing | 2 | [Alpha-composite the aligned weapon crop onto the painterly view (rigid, no diffusion)](weapon-composite.md) | python | weapon-composite | ▸ reproduced | ✅ yes | ✓ |
| Rigid-weapon compositing | 2 | [Depth-aware occlusion: weapon in front of / behind body and limbs per view angle](weapon-composite.md) | blender | weapon-composite | ▸ reproduced | ✅ yes | ✓ |
| Rigid-weapon compositing | 2 | [Extract weapon mask from Blender mesh via Cryptomatte / Object-Index pass](weapon-composite.md) | blender | weapon-composite | ▸ reproduced | ✅ yes | ✓ |
| Rigid-weapon compositing | 2 | [Grip-point alignment: anchor weapon to painterly hand via MediaPipe/OpenPose wrist landmark](weapon-composite.md) | python | weapon-composite | ▸ reproduced | ✅ yes | ✓ |
| Rigid-weapon compositing | 2 | [SAM2 prompt-based weapon segmentation (fallback for baked PNG renders)](weapon-composite.md) | python | weapon-composite | ▸ reproduced | ✅ yes | ✓ |
| Rigid-weapon compositing | 4 | [ControlNet-tile + low-denoise inpaint over weapon region only to adopt house brushwork](weapon-composite.md) | comfyui | weapon-composite | · single-run | ✅ yes | ✓ |
| Rigid-weapon compositing | 4 | [Poisson-seamless-clone + diffusion seam inpaint at hand–weapon contact zone](weapon-composite.md) | comfyui | weapon-composite | · single-run | ✅ yes | ✓ |
| Rigid-weapon compositing | 4 | [Weapon-subsystem routing gate: body-attached vs. externally-projected weapons](weapon-composite.md) | n/a | weapon-composite | · single-run | ✅ yes | ✓ |
| Cross-frame & cross-direction coherence | 2 | [AnimateDiff temporal module for vid2vid repaint (not generation)](temporal-coherence.md) | comfyui | temporal-coherence | ▸ reproduced | ⚠ cond | ✓ |
| Cross-frame & cross-direction coherence | 2 | [Reference-frame style propagation via IP-Adapter](temporal-coherence.md) | comfyui | temporal-coherence | ▸ reproduced | ✅ yes | ✓ |
| Cross-frame & cross-direction coherence | 5 | [Batch-consistent conditioning across frames + directions](temporal-coherence.md) | comfyui | temporal-coherence | community-reproduced | ✅ yes | ✓ |
| Cross-frame & cross-direction coherence | 5 | [Cross-direction identity coherence — honest limits](temporal-coherence.md) | comfyui | temporal-coherence | field-consensus | ✅ yes | ✓ |
| Cross-frame & cross-direction coherence | 5 | [Wan2.1 VACE video-to-video repaint for temporally coherent animation restyling](temporal-coherence.md) | comfyui | temporal-coherence | vendor-documented | ✅ yes | ✓ |
| Repaint QA gate | 1 | [Compress Zero-Dominated Facial Morphs with Core glTF 2.0 accessor.sparse & Package <25 MB UASTC+Zstd KTX2 Runtime GLBs](repaint-eval.md) | custom | both | ▣ measured | ✅ yes |  |
| Repaint QA gate | 1 | [Gate O-Voxel Metallic De-Biasing at >=45% Saturation, Enforce 0.28 Non-Chalk Roughness Floor, & Isolate Okabe-Ito Unlit Domain Maps](repaint-eval.md) | custom | both | ▣ measured | ✅ yes |  |
| Repaint QA gate | 1 | [Mask Shared-Atlas Micro-Presets with spec_a=255 Identity, RGBA Alpha sheenRoughnessTexture, & 4x FFT Nyquist Clamping](repaint-eval.md) | custom | both | ▣ measured | ✅ yes |  |
| Repaint QA gate | 1 | [Run Conductor-Aware Log-RGB Guided Delighting, O-Voxel Pseudo-Metallic De-Biasing, & Double-Wall 13-Class 3D Material Segmentation (D1-D4)](repaint-eval.md) | custom | both | ▣ measured | ✅ yes |  |
| Repaint QA gate | 2 | [Identity-preserved check (CLIP/DINOv2 face-crop distance, repaint-vs-approved)](repaint-eval.md) | python | verify | ▸ reproduced | ⚠ cond | ✓ |
| Repaint QA gate | 2 | [Over-smoothing / detail-loss detection (Laplacian-variance + GLCM energy before-vs-after)](repaint-eval.md) | python | verify | ▸ reproduced | ✅ yes | ✓ |
| Repaint QA gate | 2 | [Palette adherence (Earth Mover's Distance on color histograms vs. approved palette)](repaint-eval.md) | python | verify | ▸ reproduced | ✅ yes | ✓ |
| Repaint QA gate | 2 | [Style-match score (SigLIP2/CLIP cosine) to the approved house baseline](repaint-eval.md) | python | verify | ▸ reproduced | ✅ yes | ✓ |
| Repaint QA gate | 2 | [Temporal-flicker metric for repainted cycle (LPIPS frame-delta + optical-flow warping error)](repaint-eval.md) | python | verify | ▸ reproduced | ⚠ cond | ✓ |
| Repaint QA gate | 6 | [Cross-family vision-LLM jury for repaint style + painterly + not-anime verdict](repaint-eval.md) | custom | verify | · community | ✅ yes |  |
| Repaint QA gate | 6 | [Repaint accept/reject gate: assembling all sub-metrics into a single admission decision](repaint-eval.md) | python | verify | · community | ✅ yes |  |
| Repaint QA gate | 6 | [Weapon-continuity check post-repaint (length + tip position, reuse wave-1 detector)](repaint-eval.md) | python | verify | · community | ✅ yes |  |

## Lanes

- [Motion architecture & contracts](motion-arch.md) — The rig-truth-first doctrine: motion truth -> AI polish -> sprite-sheet export; per-character animation contracts/manifests (views, frame counts, loop flags, anchors, layers); the 3-lane production model; one shared motion cage rendered per-direction, NOT 80 independent images. (21 recipes)
- [Rigging & skeletons](rigging.md) — Blender armatures + 2.5D proxy/mesh rigs as the deterministic motion source: bone hierarchies, hand->weapon_grip->weapon_tip rigid-attach chains (the fix for per-view weapon drift), auto-riggers (UniRig/Rigify/AccuRIG/Auto-Rig Pro/Mixamo). (55 recipes)
- [AI motion models](ai-motion.md) — Character-animation models that propose or drive motion: video-diffusion + pose-conditioned generation, AnimateDiff, image-to-animation DiTs. LICENSE-DECISIVE (research/academic-only weights are the trap; base-model license is inherited). (20 recipes)
- [Inbetweening & interpolation](inbetween.md) — Keyframe -> tween frame generation: FILM, RIFE/Practical-RIFE, optical-flow interpolation; multiply sparse keyposes into a smooth cycle; large-displacement vs smooth-motion tradeoffs. (15 recipes)
- [Cloud GPU workers](cloud-workers.md) — Run bigger-than-VRAM animation/edit models as a pipeline worker, not a website: RunPod / Modal / fal.ai / Replicate / HF Inference Endpoints; ComfyUI-as-serverless, cold starts, model caching, cost. Source-of-truth stays in the repo. (8 recipes)
- [Combat animation craft](combat-craft.md) — The designed-not-generated principles: anticipation -> active/hit frame -> follow-through -> recovery; smears, hit-stop, readable silhouettes, attack timing -- the animation principles that make combat game-readable. (20 recipes)
- [Motion verification & QA](motion-verify.md) — The local verifier gate for motion: root/anchor stability, foot-contact (no slide), hand-to-weapon attachment + weapon length/tip continuity, no frame-to-frame face mutation, silhouette readability, canvas/size consistency; automatable temporal-consistency metrics. (31 recipes)
- [Commercial mocap & animation libraries](mocap-libraries.md) — Ready-made mocap/animation packs licensed for commercial games: Mixamo, Reallusion ActorCore, Rokoko, marketplace/asset-store packs — coverage, license terms for shipping, FBX/BVH formats, humanoid-skeleton fit. (9 recipes)
- [Open mocap datasets & license traps](mocap-datasets.md) — Open/research motion-capture datasets and their licenses: CMU, AMASS, LAFAN1, Motion-X, 100STYLE, HumanML3D — which are commercial-safe vs RESEARCH-ONLY (the NC trap that poisons every downstream model trained on them). (9 recipes)
- [Text-to-motion & motion synthesis](motion-gen.md) — Generative motion models (text->motion / motion synthesis): MDM, MoMask, MotionGPT, T2M-GPT, OmniControl — existence + license-decisive (many TRAIN on AMASS and inherit its non-commercial terms in the output). (11 recipes)
- [Driving & reference video sources](driving-video.md) — Sourcing commercial-safe driving/reference video for pose-transfer animation, the license implications, and the shoot-your-own-reference recipe (always license-clean). (8 recipes)
- [Retargeting onto stylized rigs](retarget.md) — Getting external mocap onto the studio stylized / non-humanoid 2.5D rigs: Blender Rokoko / Auto-Rig-Pro remap, UE5 IK Retargeter, proportion mismatch (the JRPG / exotic-species silhouette problem), foot-IK cleanup. (8 recipes)
- [Motion data licensing doctrine](motion-licensing.md) — How motion-capture DATA licensing actually works for shipping a commercial game: royalty-free vs no-raw-redistribution vs research-only; whether you may train a model on it; Mixamo must-incorporate; the AMASS-NC downstream-poison trap. (12 recipes)
- [Structure-preserving repaint (ControlNet)](repaint-controlnet.md) — Repaint a 3D mesh/proxy render to the painterly house style while HOLDING structure: ControlNet depth/lineart/canny/tile/softedge stacks on Qwen-Image-Edit-2511; denoise + control-strength schedules. The mesh-render -> painterly-skin core that closes the §D style gap. (14 recipes)
- [House-style injection](style-injection.md) — Applying the painterly house style during repaint: the studio sfhd_style LoRA, IP-Adapter style-reference, img2img denoise ranges, content/style separation, palette/color-grade matching to the approved look. (8 recipes)
- [Identity & face preservation](identity-preserve.md) — Keeping the APPROVED face/character through repaint + across frames: face-preserve (de-lit), IP-Adapter-FaceID, inpaint-only / low-denoise face regions, ArcFace-guided locks. License-aware (InsightFace weights are NC). (15 recipes)
- [Rigid-weapon compositing](weapon-composite.md) — The §D Lane B: segment the mesh rigid weapon per view, align it to the painterly view, composite + harmonize (ControlNet-depth / inpaint / tile) — keep the weapon RIGID through the repaint. (8 recipes)
- [Cross-frame & cross-direction coherence](temporal-coherence.md) — The motion-specific hard part: style + identity stable across 8 directions AND animation frames — batch-consistent seeds, reference-frame propagation, AnimateDiff / video temporal modules for repaint, flicker/shimmer reduction, optical-flow-guided consistency. (8 recipes)
- [Repaint QA gate](repaint-eval.md) — QA specific to repaint: identity preserved (face-distance), weapon continuity, style-match to the house reference (SigLIP/CLIP), no over-smoothing / detail-loss, palette adherence. Extends motion-verify to the repaint stage. (12 recipes)

## Legend

- **↓** try-first order (lower = try first; derived from status + evidence strength).
- **Evidence** ▣ measured-on-rig > ▸ reproduced-from-source > · single-run / community / untested. The ordinal disciplines a single-reported claim from wearing the authority of an on-rig measurement. Proven (▣ measured-on-rig) vs research (everything else) is the spine of this KB.
- **Comm** commercial use of the OUTPUT: ✅ yes / ⚠ conditional / ⛔ no / ? unknown. A sprite inherits its base model's + recon model's license — the decisive axis (Zero123-lineage NVS is non-commercial).
- **Rig** fit 0–5 for this exact rig (RTX 5090 · 32 GB · Win 11 / WSL2). **Studio** fit 0–5 for commercial 2.5D JRPG sprite production.
- **✓** retrieval-verified this wave (existence + attribution + currency). Blank/· = unverified lead.
- **Boundary:** rig-measured it/s & VRAM peaks live in tensor-engine-knowledge (linked via `engine_recipe_ref`); base weights live in model-knowledge (linked via `base_model_slug`); never restated here.
