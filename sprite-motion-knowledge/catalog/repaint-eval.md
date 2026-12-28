# Repaint QA gate
_QA specific to repaint: identity preserved (face-distance), weapon continuity, style-match to the house reference (SigLIP/CLIP), no over-smoothing / detail-loss, palette adherence. Extends motion-verify to the repaint stage._ · wave 23 · 2026-12-26 · [‹ catalog index](README.md)

12 recipes · 12 recommended · 4 measured-on-rig.

| ↓ | Recipe | Engine | Applies | Evidence | Comm | Rig | Studio | ✓ |
|---|--------|--------|---------|----------|------|-----|--------|---|
| 1 | Compress Zero-Dominated Facial Morphs with Core glTF 2.0 accessor.sparse & Package <25 MB UASTC+Zstd KTX2 Runtime GLBs | custom | both | ▣ measured | ✅ yes | 5 | 5 | · |
| 1 | Gate O-Voxel Metallic De-Biasing at >=45% Saturation, Enforce 0.28 Non-Chalk Roughness Floor, & Isolate Okabe-Ito Unlit Domain Maps | custom | both | ▣ measured | ✅ yes | 5 | 5 | · |
| 1 | Mask Shared-Atlas Micro-Presets with spec_a=255 Identity, RGBA Alpha sheenRoughnessTexture, & 4x FFT Nyquist Clamping | custom | both | ▣ measured | ✅ yes | 5 | 5 | · |
| 1 | Run Conductor-Aware Log-RGB Guided Delighting, O-Voxel Pseudo-Metallic De-Biasing, & Double-Wall 13-Class 3D Material Segmentation (D1-D4) | custom | both | ▣ measured | ✅ yes | 5 | 5 | · |
| 2 | Identity-preserved check (CLIP/DINOv2 face-crop distance, repaint-vs-approved) | python | verify | ▸ reproduced | ⚠ cond | 5 | 5 | ✓ |
| 2 | Over-smoothing / detail-loss detection (Laplacian-variance + GLCM energy before-vs-after) | python | verify | ▸ reproduced | ✅ yes | 5 | 5 | ✓ |
| 2 | Palette adherence (Earth Mover's Distance on color histograms vs. approved palette) | python | verify | ▸ reproduced | ✅ yes | 5 | 5 | ✓ |
| 2 | Style-match score (SigLIP2/CLIP cosine) to the approved house baseline | python | verify | ▸ reproduced | ✅ yes | 5 | 5 | ✓ |
| 2 | Temporal-flicker metric for repainted cycle (LPIPS frame-delta + optical-flow warping error) | python | verify | ▸ reproduced | ⚠ cond | 5 | 5 | ✓ |
| 6 | Cross-family vision-LLM jury for repaint style + painterly + not-anime verdict | custom | verify | · community | ✅ yes | 5 | 5 | · |
| 6 | Repaint accept/reject gate: assembling all sub-metrics into a single admission decision | python | verify | · community | ✅ yes | 5 | 5 | · |
| 6 | Weapon-continuity check post-repaint (length + tip position, reuse wave-1 detector) | python | verify | · community | ✅ yes | 5 | 5 | · |

## Detail

### Compress Zero-Dominated Facial Morphs with Core glTF 2.0 accessor.sparse & Package <25 MB UASTC+Zstd KTX2 Runtime GLBs · `recommended` · ▣ measured
**Core glTF 2.0 zero-initialized accessor.sparse eliminates nearly 90% of facial morph storage with sub-0.01 mm error and zero non-standard extensionsRequired entries, and combining role-aware multi-material atlas tiering with UASTC q=3/4 RDO step-down packs full 2027 PBR multi-extension characters strictly under 25.0 MB with 100% binary DFD compliance.**
Landed in mcp-tool-shop-org/facet PR #48 (51fe791) and released in facet v0.14.0 (PR #49 7600660, OIDC 51974895196, PyPI facet-mcp==0.14.0, npm @mcptoolshop/facet@0.14.0, Official MCP Registry 0.14.0): (1) P2.1 (CONFIRMED): sparsify_glb_morph_targets (eps_m=1.0e-5, nnz_ratio<=0.60) compresses 345/347 warden_hero morph target accessors from 13,466,496 B raw float32 (11,205,179 B Slice 4 BIN) to 1,473,952 B (-89.05% vs dense, -86.85% vs Slice 4 BIN, max_abs_err_m=9.969e-6<=1.0e-5, extensionsRequired=[] on master / [KHR_texture_basisu] on KTX2); (2) P3.1 (CONFIRMED): Multi-material atlas tiering (>=20 images keeps focal M_Face baseColor at 2048, caps M_Face normal/ORM & primary body/aniso maps at 1024, auxiliary oral/ocular/extension maps at 512) + UASTC q=3/4 RDO step-down + anisotropy gutter de-contamination puts all four paired Master PNG & KTX2 GLBs strictly <25.0 MB with 0 orphaned bufferViews and 100% binary DFD compliance: warden_hero 161.81->21.03 MB master / 19.64 MB KTX2 (33.107 dB, 43/43 DFD, Cycles PSNR 47.573/47.461 dB), arachnid_8leg 103.81->14.83/16.77 MB (42.190 dB, 12/12 DFD, Cycles 46.387/45.940 dB), obsidian_jackal 20.84->11.46/13.57 MB (33.295 dB, 9/9 DFD, Cycles 35.668 dB), drell_knight 9.64->9.64/9.08 MB (45.490 dB, 4/4 DFD, Cycles 83.922 dB); and (3) P5.2 (CONFIRMED): 12 Cycles 32-bit OpenEXR renders had 0 NaN/Inf and 76/76 text elements across all 3 proof sheets measured strictly in [24, 42] px.
- **For the pipeline:** Prefer baseline glTF 2.0 accessor.sparse over extension-gated mesh compression for facial morphs, step down UASTC RDO to q=3/4 when directional atlases dip below 32.5 dB, and keep all four pre-amendment rejected renders hashed alongside the final sheets.
- **Engine:** custom · **Applies to:** both · **Base:** n/a · **Kind:** workflow
- **Seed:** deterministic · **Runs:** 1 · **Tuning budget:** $0.00 · **VRAM:** 8
- **Variance:** 12 exact byte-inventory reconciliations + 12 Cycles 32-bit OpenEXR renders + 4 preserved rejected pre-amendment renders.
- **Validated under:** mcp-tool-shop-org/facet PR #48 (51fe791) & v0.14.0 (7600660), Khronos ktx v4.4.2, Blender 5.2.6 LTS.
- **Output license:** commercial **yes** (license: MIT) — MIT facet tooling published on PyPI/npm/MCP Registry as v0.14.0.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| sparse_morph_and_ktx2_tier_budget | accessor.sparse eps_m=1e-5, nnz<=0.60, <0.85x dense; UASTC --zstd 18 with RDO step-down to q=3/4 if PSNR<32.5 dB; >=20-image tiering (2048 face albedo, 1024 primary/aniso, 512 auxiliary) budget | ● | Keeps all 4 showcase KTX2 GLBs between 9.08 MB and 19.64 MB at >=33.107 dB min UASTC PSNR. |


**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| Multi-material hero GLBs blow past 25 MB or anisotropy atlases fail Gate S5 (<32 dB PSNR) near UV seams. | Uniform 2048/1024 resolution across 40+ textures, dense float32 facial morph targets, and empty B=0 gutter contaminating active anisotropy texels under RDO. | Re-encode morph targets via core accessor.sparse, dilate active B>0 anisotropy directions 8 px into gutter before sampling, tier >=20-image atlases by role, and apply UASTC q=3/4 RDO step-down. | sparse_morph_and_ktx2_tier_budget |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | e79-p2-p3-p52-sparse-morphs-ktx2-and-v0140-release | Sparse morphs -89.05% (13.47->1.47 MB, err 9.969e-6); KTX2 19.64/16.77/13.57/9.08 MB (33.107-45.490 dB, 100% DFD, Cycles 35.668-83.922 dB); 76/76 text in [24,42] px; v0.14.0 live on PyPI/npm/MCP Registry | Morph reduction >=55%, err <=1e-5, all 4 KTX2 <25.0 MB, PSNR >=32.0 dB, 100% DFD, text in [24,46] px | ✓ | T138 + dual_glb_pack byte inventory + Cycles EXR + v0.14.0 OIDC release 51974895196 |

- **Best for:** Pack multi-extension facial/hero GLBs strictly under 25 MB with zero non-standard morph extensions (production, fit 5)
- **Verify:** Primary-source audit against <workspace>/facet E79 report, PR #49, and live PyPI/npm v0.14.0 metadata. [no external verdict — not checked]
- **Sources:** [mcp-tool-shop-org/facet Release v0.14.0 (PR #49, commit 7600660)](https://github.com/mcp-tool-shop-org/facet/releases/tag/v0.14.0) — Publishes Facet 2027 Realism Slices 1-5 (E75-E79) and all 10 runtime packaging modules on PyPI, npm, MCP Registry, and GitHub Releases.

### Gate O-Voxel Metallic De-Biasing at >=45% Saturation, Enforce 0.28 Non-Chalk Roughness Floor, & Isolate Okabe-Ito Unlit Domain Maps · `recommended` · ▣ measured
**O-Voxel pseudo-metallic de-biasing must gate on global atlas saturation (>=45% metallic, median roughness >=0.68) so selective dark-steel armor cuffs stay metallic, dielectric roughness clamping should use a pure 0.28 floor rather than a power lift that chalks cloth, and unlit Okabe-Ito/Tol false-color domain maps must never be placed inline beside photoreal PBR proof renders.**
Landed in mcp-tool-shop-org/facet PR #45 (98811dc, E76.1 corrective arm, Hermetic CI 51910962324, CodeQL 51910957495): (1) debias_ovoxel_pseudo_metallic gates on mean(m_valid>=0.45)>=0.45 and median(r_valid)>=0.68, preserving 176,156 blackened-steel cuff/pauldron texels on warden_hero (HeroBody 7.5% metal) while continuing to de-bias >=45% O-Voxel-saturated dark matte atlases; (2) refine_svbrdf_orm replaces min_r=0.42 power lifting with np.maximum(rough, 0.28) and disables plateau shading division on M_ScleraLeft/Right, improving warden_hero P5 cross-HDRI (r,g) RMS spread from 0.060524 to 0.059661; and (3) segment_3d_materials.py excludes warm tan/brown leather hues (31..66 deg, C*<26, roughness<=0.93) from velvet_wool, locks mouthcavity/collarlining tokens (leather 0.010%->1.252%, mucosa 0.214%->0.441%, active classes 10->11), and uses a colorblind-safe non-naturalistic Okabe-Ito + Paul Tol palette separated from photoreal proof sheets.
- **For the pipeline:** Record corrective algorithmic fixes as distinct numbered arms (E76.1) with unchanged pre-registered thresholds and side-by-side delta tables, and keep diagnostic false-color panels physically separated from photoreal proof sheets.
- **Engine:** custom · **Applies to:** both · **Base:** n/a · **Kind:** qa_gate
- **Seed:** deterministic · **Runs:** 1 · **Tuning budget:** $0.00 · **VRAM:** 0
- **Variance:** 1,624 total / 1,567 hermetic tests + side-by-side E76 vs E76.1 warden_hero table in E76 Section 8.
- **Validated under:** mcp-tool-shop-org/facet PR #45 (98811dc, CI 51910962324 / CodeQL 51910957495).
- **Output license:** commercial **yes** (license: MIT) — MIT facet tooling.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| ovoxel_global_saturation_gate | mean(m_valid >= 0.45) >= 0.45 and median(r_valid) >= 0.68; dielectric roughness floor np.maximum(rough, 0.28) gate | ● | Retains 176,156 blackened-steel texels on warden_hero while de-biasing saturated O-Voxel atlases. |


**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| Blackened-steel armor cuffs lose metallic sheen and dark cloth renders chalky after O-Voxel de-biasing. | Unconditional metallic damping hit 7.5%-metal multi-part hero atlases and a 0.42 power-lift raised cloth roughness to 0.894. | Gate O-Voxel de-biasing on >=45% global metallic saturation and use a pure 0.28 dielectric roughness floor. | ovoxel_global_saturation_gate |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | e761-side-by-side-warden-deltas | 176,156 steel texels preserved, leather 0.010%->1.252%, mucosa 0.214%->0.441%, 11 active classes, P5 cross-HDRI RMS 0.060524->0.059661 | Unchanged E76 pre-registered thresholds with 0 regressions across all 7 assets | ✓ | E76 Section 8 side-by-side benchmark + T135 arm tests |

- **Best for:** Preserve selective dark-steel armor islands and non-chalk cloth roughness during SVBRDF de-biasing (production, fit 5)
- **Verify:** Primary-source verified on <workspace>/facet E76 Section 8 at 1d55c3b and PR #45 CI 51910962324. [no external verdict — not checked]
- **Sources:** [mcp-tool-shop-org/facet PR #45 (E76.1, commit 98811dc)](https://github.com/mcp-tool-shop-org/facet/pull/45) — Implements selective cuff guard, 0.28 roughness floor, brown-hide hue split, and Okabe-Ito unlit palette.

### Mask Shared-Atlas Micro-Presets with spec_a=255 Identity, RGBA Alpha sheenRoughnessTexture, & 4x FFT Nyquist Clamping · `recommended` · ▣ measured
**Multi-domain shared atlases require exact spec_a=255 (1.000000) identity defaults and 0 uint8 base/ORM/normal deltas outside target domains, RGBA Alpha channel packing for Khronos sheenRoughnessTexture, Red-channel masking for iridescenceTexture, and UV-Jacobian Nyquist clamping to prevent sub-Nyquist weave aliasing.**
Landed in mcp-tool-shop-org/facet PR #47 (cfc65c4, E78 + Amendment 2, tools/microsurface_presets.py & tools/charter_preflight.py): (1) P2.1 (CONFIRMED): Dual-density 4x FFT Nyquist clamping drops cloth_matte out-of-band energy from 30.12% to 0.14% at 1.0 px/mm and holds 0.28% at 10.0 px/mm, with 100.0% RNM unit norms across 7/7 corpus GLBs; (2) P2.2 & P3 (CONFIRMED): Amendment 2 restored spec_a=255 (1.000000) default (replacing 224) and locked non-target normal/ORM texels, achieving 0/0/0 max u8 deltas and 1.000000 effective specular on shared-atlas skin and unknown, 0.000000 metal/skin sheen vs 0.161082 velvet_wool sheen with RGBA Alpha sheenRoughnessTexture (std(A)=0.147459), +0.641985 arachnid chitin iridescence delta (0.000000 non-chitin), 0 extensionsRequired, and 7/7 corpus GLBs (6 archetypes) passing charter_preflight (4/4 _CLOTH_PIN/_WIND_WEIGHT SHA-256 intact); and (3) P5.1-P5.3: 31/31 Cycles 32-bit OpenEXR renders had 0 NaN/Inf, obsidian_jackal (+0.001198, 19.3x seed std) and arachnid_8leg (+0.006039, 123.2x seed std, 5500K Y_lin=0.057722<=0.12) passed, while warden_hero 180 deg Backlit Rim (-0.001815, +0.043105->+0.041290) was recorded unaltered as FALSIFIED (lower velvet GGX specular reduced forward grazing glare while Charlie sheen lifted 5500K +0.000658 and 65 deg +0.000725) alongside P5.3 20-23 px card header-bar subtitles (<24 px).
- **For the pipeline:** Initialize shared-atlas specularTexture Alpha strictly to 255 (1.0), encode sheenRoughnessTexture in RGBA Alpha (never grayscale R/G), and audit per-domain max u8 deltas across every untouched domain.
- **Engine:** custom · **Applies to:** both · **Base:** n/a · **Kind:** workflow
- **Seed:** deterministic · **Runs:** 1 · **Tuning budget:** $0.00 · **VRAM:** 8
- **Variance:** 7-asset 6-archetype corpus + 31 Cycles 32-bit OpenEXR renders (3-seed noise floor measured) + T137.
- **Validated under:** mcp-tool-shop-org/facet PR #47 (cfc65c4), Blender 5.2.6 LTS Cycles.
- **Output license:** commercial **yes** (license: MIT) — MIT facet tooling.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| shared_atlas_channel_contract | spec_a=255 (1.0) identity default; sheenRoughnessTexture in RGBA Alpha A; iridescenceTexture in Red R (thickness in Green G); 0 extensionsRequired contract | ● | Enforced by charter_preflight check_slice4_material_extensions. |


**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| Skin or metal regions on a shared atlas lose specular reflectance or take unintended cloth sheen. | Non-identity specularTexture Alpha default (e.g. 224) or unmasked scalar sheen/iridescence factors on shared materials. | Initialize specularTexture Alpha to 255, mask sheenColorTexture/iridescenceTexture by rasterized _MATERIAL_DOMAIN, and assert 0/0/0 max u8 deltas on untouched domains. | shared_atlas_channel_contract |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | e78-p2-p3-p5-microsurface-and-3hdri-cycles-audit | 4x FFT 30.12%->0.14% (1 px/mm) & 0.28% (10 px/mm), spec_a=255 & 0 u8 deltas on skin/unknown, +0.641985 chitin delta, 31/31 EXR 0 NaN/Inf; P5.2 MIXED (jackal +0.001198 & arachnid +0.006039 CONFIRMED; warden 180 deg -0.001815 FALSIFIED) | FFT OOB <=3.0%, 0 extensionsRequired, 7/7 preflight pass, 0 NaN/Inf, unaltered MIXED reporting | ✓ | T137 + charter_preflight (7/7 corpus) + 31 Blender 5.2.6 Cycles 32-bit OpenEXR renders |

- **Best for:** Domain-isolated cloth sheen, leather grain, peened metal, and chitin iridescence on shared glTF atlases (production, fit 5)
- **Verify:** Primary-source audit against <workspace>/facet E78 report at cfc65c4. [no external verdict — not checked]
- **Sources:** [mcp-tool-shop-org/facet PR #47 (E78 Slice 4, commit cfc65c4)](https://github.com/mcp-tool-shop-org/facet/pull/47) — Implements tools/microsurface_presets.py, Amendment 2 spec_a=255 isolation, and 7-asset/31-EXR E78 benchmark.

### Run Conductor-Aware Log-RGB Guided Delighting, O-Voxel Pseudo-Metallic De-Biasing, & Double-Wall 13-Class 3D Material Segmentation (D1-D4) · `recommended` · ▣ measured
**Conductor-aware log-RGB guided delighting with physical O-Voxel pseudo-metallic de-biasing strips baked dielectric shading and glare without shifting metallic F0 or causing step-edge halos, while 12-view Z-buffer / SigLIP 2 consensus with dot<=0.05 double-wall Potts isolation cleanly binds 13 physical material domains across 1M-triangle meshes.**
Pre-registered at 340cee9 (branch d0e16e7) and landed in mcp-tool-shop-org/facet PR #44 (e2334b0, E76, CI 51904474513; 1,624 total / 1,567 hermetic tests, 76 experiments): (1) tools/intrinsic_svbrdf_fuse.py splits conductors (m_c over [0.30, 0.55]) from dielectrics, applies O(N) 3-channel He et al. log-RGB guided filtering + unit-exponent inverse-variance multi-scale/AO ensemble weighting + Shafer dichromatic hotspot repair, and runs debias_ovoxel_pseudo_metallic to repair TRELLIS.2 O-Voxel's metallic->0.61..0.996 collapse on dark matte dielectrics (-93.8% D4 mid-band on mage_trellis2, -92.6% on ash_gargoyle, recovering 9.67M dielectric texels on arachnid_8leg while keeping drell_knight and bronze_wyrm metallic); (2) tools/segment_3d_materials.py binds 13 physical material domains using semantic_binding_v1 478-landmark pre-binding, vectorized 12-view Z-buffer + deterministic/SigLIP 2 (google/siglip2-so400m-patch14-384) voting, 64-bit edge-hash Potts smoothing excluding dot(n_i, n_j)<=0.05 opposing walls, and non-evading unknown fallback; and (3) tools/charter_preflight.py --report-pbr-diagnostics emits non-halting D1-D4 diagnostics with a <=1024x1024 zero-dilation UV rasterizer excluding (0,0,0) gutters. Confirmed P1-P5 across 7 assets and 43 Cycles OpenEXR 3-HDRI renders (0 NaN/Inf) while explicitly disclosing that 0/7 corpus assets had >=100 raw D2 hotspots once gutters were excluded (warden_hero 30->0, making that P2 corpus sub-clause vacuously satisfied).
- **For the pipeline:** Always exclude unwritten (0,0,0) UV atlas gutters before computing PBR diagnostics, de-bias neural O-Voxel pseudo-metallic channels on dark dielectrics, and keep P2-style vacuous corpus sub-clauses transparently disclosed alongside seeded-bad controls.
- **Engine:** custom · **Applies to:** both · **Base:** n/a · **Kind:** workflow
- **Seed:** deterministic · **Runs:** 1 · **Tuning budget:** $0.00 · **VRAM:** 8
- **Variance:** 7 real studio GLBs + 43 800x800 Blender 5.2.0 Cycles 32-bit float OpenEXR renders across 3 CC0 HDRIs + 5 new hermetic T135 tests.
- **Validated under:** mcp-tool-shop-org/facet PR #44 (e2334b0, E76, CI 51904474513), RTX 5090 Blender 5.2.0 Cycles OptiX + local SigLIP 2.
- **Output license:** commercial **yes** (license: MIT) — MIT facet tooling; Apache-2.0 google/siglip2-so400m-patch14-384 optional VLM backend; CC0 HDRIs.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| conductor_split_and_guided_filter | m_c in [0,1] over [0.30, 0.55], O(N) log-RGB 3-channel guided filter + unit-exponent inverse-variance AO/multi-scale ensemble + debias_ovoxel_pseudo_metallic algorithm | ● | Holds gold F0 shift <= 2.0 dE (1.9434 dE) and cuts 1 px step-seam halos 16.7x. |
| double_wall_potts_isolation | 64-bit edge-hash triangle graph excluding dot(n_i, n_j) <= 0.05 across opposing garment layers + non-evading unknown fallback threshold | ● | Achieves 100.0%/100.0% purity on 5 mm outer velvet_wool / inner silk_anisotropic coats. |


**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| TRELLIS.2 O-Voxel matte cloth/chitin renders pitch-black or triggers 90%+ D4 mid-band metallic diagnostics. | O-Voxel appearance heads abuse metallic->0.61..0.996 with roughness>0.74 to darken diffuse reflectance c_diff = baseColor*(1-metallic). | Run debias_ovoxel_pseudo_metallic in tools/intrinsic_svbrdf_fuse.py and exclude (0,0,0) UV gutters using the <=1024x1024 zero-dilation UV rasterizer. | conductor_split_and_guided_filter |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | e76-p1-to-p5-seven-asset-and-43-exr-benchmark | P1 1.9434 dE gold / -91.37% dielectric std; P2 6/7 /r/ reduced (0/7 corpus >=100 hotspots vacuous & disclosed, warden 30->0); P3 0.00538 halo (16.7x cut); P4 10 warden domains (1.095% unknown, 100% double-wall purity); P5 0 NaN/Inf across 43 EXRs & lower A1 cross-HDRI spread on 3/3 showcase assets | Pre-registered P1-P5 in E76 spec (340cee9) with explicit vacuity and Director visual-acceptance boundaries | ✓ | e76_slice2_benchmark_receipt.json + T135 + 43 Blender 5.2.0 Cycles 32-bit EXR 3-HDRI renders |

- **Best for:** Conductor-preserving PBR delighting, O-Voxel de-biasing, and 13-class 3D material segmentation (production, fit 5)
- **Verify:** Primary-source verified on facet E76 report at origin/main e2334b0 and PR #44 CI 51904474513. [no external verdict — not checked]
- **Sources:** [mcp-tool-shop-org/facet PR #44 (E76 Slice 2, commit e2334b0)](https://github.com/mcp-tool-shop-org/facet/pull/44) — Implements tools/intrinsic_svbrdf_fuse.py, tools/segment_3d_materials.py, D1-D4 diagnostics, T135, and 7-asset/43-render E76 P1-P5 confirmation.

### Identity-preserved check (CLIP/DINOv2 face-crop distance, repaint-vs-approved) · `recommended` · ▸ reproduced
**After the AI repaint step, the character's identity (face region) must match the approved sprite baseline. Cosine distance between CLIP or DINOv2 embeddings of the face crop — repainted frame vs. approved reference — gates identity drift without requiring NC-restricted ArcFace/InsightFace weights.**
Crop the face region (using the existing bounding-box detector from the wave-1 face-lock step) from each repainted frame and the approved identity reference. Embed both crops with DINOv2 ViT-B/14 (Apache-2.0) or CLIP ViT-L/14 and compute cosine similarity. A tuned threshold (calibrated on a small approved-vs-rejected sprite set) gates admission. InsightFace ArcFace weights give a tighter identity metric but are non-commercial — flag and use CLIP/DINOv2 as the production fallback. LPIPS on the face crop is a complementary low-cost signal.
- **For the pipeline:** The repaint pipeline must not alter face identity (painterly style should affect rendering, not character likeness). This gate runs immediately post-repaint before any sprite-sheet assembly. DINOv2 features are strong enough for character consistency without NC weight risk.
- **Engine:** python · **Applies to:** verify · **Kind:** eval
- **VRAM:** 2-4
- **Output license:** commercial **conditional** (license: DINOv2 Apache-2.0; CLIP MIT (OpenAI); ArcFace/InsightFace weights NON-COMMERCIAL — see commercial_notes) — DINOv2 (Apache-2.0) and CLIP (MIT) are commercial-clean. InsightFace pre-trained model weights (buffalo_l, antelopev2) are NC research-only — confirmed by maintainers and community reports (HN 2024). Contact recognition-oss-pack@insightface.ai for commercial licensing. Studio MUST use DINOv2/CLIP path in production.
- **Fit:** rig 5/5 · studio 5/5

**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| ArcFace weights are NC: do NOT ship InsightFace embeddings in the commercial gate without a commercial license. |  |  |  |
| CLIP face crops may conflate style change with identity change — always compare same render style (approved repainted reference, not mesh render). |  |  |  |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | DINOv2-ViT-B14-cosine (face crop) |  | >=0.85 (tune on approved-vs-rejected set) | — | python / torch.nn.functional.cosine_similarity |
| metric | LPIPS (face crop, repaint vs. approved) |  | <=0.15 (tune) | — | lpips PyPI package |

- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed minimax-m3=confirmed] -> confirmed [confirmed by 3 of 3 juror(s) [confirmed]]
- **Sources:** [DINOv2: Learning Robust Visual Features without Supervision](https://arxiv.org/abs/2304.07193) (Oquab, Darcet, et al. (Meta AI), 2023) — DINOv2 ViT features (Apache-2.0) produce strong all-purpose visual representations suitable for identity similarity scoring without labeled data. ; [ArcFace: Additive Angular Margin Loss for Deep Face Recognition](https://arxiv.org/abs/1801.07698) (Deng, Guo, Xue, Zafeiriou, 2019) — ArcFace (via InsightFace) is the state-of-the-art face embedding; pre-trained weights are NC-restricted and require commercial licensing. ; [deepinsight/insightface — license notice](https://github.com/deepinsight/insightface) (InsightFace maintainers, 2024) — Pre-trained model packs (buffalo_l, antelopev2) are for non-commercial research only; commercial licensing required from maintainers. ; [Learning Transferable Visual Models From Natural Language Supervision (CLIP)](https://arxiv.org/abs/2103.00020) (Radford, Kim, Hallacy, et al. (OpenAI), 2021) — CLIP ViT image encoder (MIT license) provides commercial-clean cross-modal image similarity embeddings suitable as an identity-distance fallback.

### Over-smoothing / detail-loss detection (Laplacian-variance + GLCM energy before-vs-after) · `recommended` · ▸ reproduced
**AI repaints commonly over-smooth the mesh render, erasing cloth wrinkles, armor scratches, and fine edge work. Comparing Laplacian-variance (edge sharpness) and GLCM texture energy between the mesh-render source and the repainted output detects unacceptable detail loss before the sprite sheet is assembled.**
For each repainted frame, compute (1) Laplacian-variance of the grayscale repainted frame vs. the mesh-render source — a low-variance repaint relative to source signals blur; (2) GLCM energy (homogeneity / contrast features) before and after — a sharp rise in GLCM energy/homogeneity signals texture erasure toward flat color. Both metrics require no model weights and run in milliseconds per frame. Thresholds are per-asset (different characters have different natural texture density), so calibrate on a 'golden' accepted repaint set. A dedicated FFT high-frequency energy ratio is an optional third signal.
- **For the pipeline:** Detail-loss is a production risk specific to img2img pipelines with too-high denoising strength. This gate catches it quantitatively before visual QA. Pair with hparam search on denoising_strength to find the sweet spot for each character/weapon combo.
- **Engine:** python · **Applies to:** verify · **Kind:** eval
- **VRAM:** 0
- **Output license:** commercial **yes** (license: scikit-image BSD-3; OpenCV Apache-2.0; all no NC restriction) — Pure signal-processing metrics via scikit-image and OpenCV; no model weights involved.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| glcm_distances |  | ○ | Pixel-pair offsets for co-occurrence matrix. |
| glcm_angles |  | ○ | Four orientations, averaged. |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | Laplacian-variance ratio (repaint / mesh-render source) |  | >=0.7 (ratio; tune per character) | — | cv2.Laplacian + np.var |
| metric | GLCM contrast delta (repaint - source) |  | >= -0.15 (drop; tune per character) | — | skimage.feature.graycomatrix / graycoprops |

- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed minimax-m3=confirmed] -> confirmed [confirmed by 3 of 3 juror(s) [confirmed]]
- **Sources:** [Textural Features for Image Classification](https://ieeexplore.ieee.org/document/4309314) (Haralick, Shanmugam, Dinstein, 1973) — Established GLCM texture features (energy, contrast, homogeneity) as discriminative texture descriptors; skimage.feature implements these directly. ; [OpenCV blur detection via Laplacian variance (cv2.Laplacian + np.var)](https://docs.opencv.org/4.x/) (OpenCV contributors, 2024) — Laplacian-variance is the standard focus/sharpness metric in production CV pipelines; a low variance relative to a reference frame signals over-smoothing.

### Palette adherence (Earth Mover's Distance on color histograms vs. approved palette) · `recommended` · ▸ reproduced
**The house palette is part of the style contract. After repainting, each frame's Lab-space color histogram must stay within Earth Mover's Distance (EMD / Wasserstein-1) of the approved palette — catching drifts such as desaturation, hue shift, or introduction of out-of-palette colors.**
Extract the 3D Lab-space color histogram (or a k-means palette vector) of each repainted frame and compare to the approved-palette histogram using scipy.stats.wasserstein_distance (per-channel 1D) or a full EMD implementation. A low EMD means the frame's color distribution closely matches the approved palette. This is especially important for 2.5D sprites where consistent color signatures distinguish factions, moods, and character roles. Run on the non-transparent pixels only (mask out alpha=0). Threshold tuned on approved-vs-rejected repaint pairs.
- **For the pipeline:** Palette drift is a silent quality failure that passes visual spot-checks but degrades the game's chromatic cohesion. Gate on per-frame EMD; flag frames with palette drift for targeted repaint retries with adjusted color conditioning.
- **Engine:** python · **Applies to:** verify · **Kind:** eval
- **VRAM:** 0
- **Output license:** commercial **yes** (license: scipy BSD-3; no NC restriction) — scipy.stats.wasserstein_distance (1D EMD) is BSD-3, commercial-clean. Full EMD via POT library is MIT.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| colorspace |  | ○ | Perceptually uniform; better than RGB for palette distance. |
| histogram_bins |  | ○ | Balance between granularity and compute. |
| alpha_mask |  | ○ | Exclude transparent pixels from histogram. |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | Wasserstein-1 distance (per-channel Lab, repainted vs. approved palette) |  | <=0.05 (normalized 0-1 Lab; tune on approved set) | — | scipy.stats.wasserstein_distance per channel, averaged |

- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed minimax-m3=confirmed] -> confirmed [confirmed by 3 of 3 juror(s) [confirmed]]
- **Sources:** [The Earth Mover's Distance as a Metric for Image Retrieval](https://link.springer.com/article/10.1023/A:1026543900054) (Rubner, Tomasi, Guibas, 2000) — EMD / Wasserstein distance on color histograms better reflects perceptual color similarity than chi-square or L2 histogram distance; widely used in content-based image retrieval. ; [scipy.stats.wasserstein_distance](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.wasserstein_distance.html) (SciPy contributors, 2024) — scipy implements 1D Wasserstein-1 distance directly; applying it per Lab channel is a standard palette-distance approach.

### Style-match score (SigLIP2/CLIP cosine) to the approved house baseline · `recommended` · ▸ reproduced
**Scoring each repainted frame's SigLIP2 (or CLIP) cosine similarity to the approved house-style baseline set gates whether the repaint actually landed the painterly style — catching both 'still looks 3D' and 'over-stylized off-model' failures.**
Embed the approved style baseline (a few shipped sprites) and each repainted output with SigLIP2; flag any frame whose cosine to the baseline centroid falls below a tuned threshold. SigLIP2 is Apache-2.0 and is already used by the studio's ai-eyes-mcp evaluator, making this zero-additional-dependency. Pairs with the cross-family vision-LLM jury for the qualitative 'is it painterly / not anime' call. The metric alone cannot distinguish 'painterly but wrong character' from 'painterly correct character' — use alongside the identity gate.
- **For the pipeline:** The core repaint admission metric — a repaint that does not match the house baseline is rejected before it reaches the sprite sheet. Reuses ai-eyes-mcp (SigLIP2). Approved baseline must be version-controlled as part of the style canon.
- **Engine:** python · **Applies to:** verify · **Kind:** eval
- **VRAM:** 2-6
- **Output license:** commercial **yes** (license: SigLIP2 Apache-2.0; CLIP MIT) — SigLIP2 weights Apache-2.0; CLIP MIT; both commercial-clean.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| baseline_set_size |  | ○ | Number of approved canonical sprites used to form the style centroid. More is better up to ~32. |
| embed_model |  | ○ | Swap to CLIP ViT-L/14 if SigLIP2 unavailable. |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | SigLIP2-cosine-to-house-centroid |  | >=0.x (tune on shipped sprite set) | — | ai-eyes-mcp (studio SigLIP2 evaluator) |

- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed minimax-m3=confirmed] -> confirmed [confirmed by 3 of 3 juror(s) [confirmed]]
- **Sources:** [SigLIP 2: Multilingual Vision-Language Encoders with Improved Semantic Understanding, Localization, and Dense Features](https://arxiv.org/abs/2502.14786) (Tschannen, Gritsenko, et al. (Google), 2025) — SigLIP2 image encoder (Apache-2.0) outperforms SigLIP on zero-shot classification and image-text retrieval; robust image-similarity embeddings for style matching. ; [Learning Transferable Visual Models From Natural Language Supervision (CLIP)](https://arxiv.org/abs/2103.00020) (Radford, Kim, Hallacy, et al. (OpenAI), 2021) — CLIP cosine similarity is a proven style-distance proxy and commercial-clean fallback when SigLIP2 is unavailable.

### Temporal-flicker metric for repainted cycle (LPIPS frame-delta + optical-flow warping error) · `recommended` · ▸ reproduced
**Frame-independent repaints of a sprite cycle produce temporal flickering that is invisible in single-frame review. Computing LPIPS between consecutive repainted frames — normalized by the mesh-render LPIPS as a baseline — and the optical-flow warping error on the repainted sequence quantifies repaint-induced flicker beyond natural motion.**
For each consecutive pair of repainted frames (f_t, f_{t+1}): (1) compute LPIPS(f_t, f_{t+1}) and normalize by LPIPS(m_t, m_{t+1}) where m is the mesh-render source — a ratio >1 means the repaint added temporal variation beyond what the pose change explains; (2) compute the optical-flow warping error using RAFT flow estimated on the repainted sequence — warp f_t to f_{t+1} using RAFT flow, measure pixel-error between warped f_t and f_{t+1}. The relational warping error (RWE) variant (subtract GT frame difference) corrects for natural motion. Frames exceeding either threshold are flagged for re-render or coherence post-processing.
- **For the pipeline:** Temporal coherence is the hardest repaint QA axis because it requires evaluating the full cycle, not individual frames. Flag cycles (not just frames) that fail the temporal gate; the remedy is often adjusting img2img seed consistency or adding a temporal consistency post-pass (e.g., blind video prior or flow-guided coherence). This extends the wave-1 temporal-stability metric to the repainted cycle.
- **Engine:** python · **Applies to:** verify · **Kind:** eval
- **VRAM:** 2-4
- **Output license:** commercial **conditional** (license: LPIPS BSD; RAFT Apache-2.0) — LPIPS weights BSD-licensed (lpips PyPI); RAFT implementation Apache-2.0 (princeton-vl/RAFT). Both commercial-clean.
- **License correction (verifier):** RAFT original repo (princeton-vl/RAFT) does not carry an Apache-2.0 license; use torchvision's RAFT implementation (BSD-3-Clause) for commercial-clean access. The RWE citation (arXiv:2102.05822) could not be independently confirmed — verify before relying on it.; RAFT weights (princeton-vl/RAFT) are released for NON-COMMERCIAL research use and inherit restrictions from Sintel/FlyingChairs/KITTI training data; not Apache-2.0. Use RAFT only with commercial-licensed weights/retrains, or substitute a commercial-clean flow model (e.g. torchvision RAFT with appropriate backbone) for production. The LPIPS license is correctly BSD-2-Clause, and the RWE concept is real but the specific arxiv id 2102.05822 could not be independently confirmed as the canonical RWE paper — recommend citing the original temporal-consistency work (e.g. Lai et al. or the stylized-video RWE paper) with a verified id.
- **Fit:** rig 5/5 · studio 5/5

**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | LPIPS-ratio (repainted pair / mesh-render pair) |  | <=1.3 (ratio; tune per action type) | — | lpips PyPI package (AlexNet backbone) |
| metric | Optical-flow warping error (RAFT, repainted sequence) |  | <=0.05 RMSE (normalized; tune) | — | princeton-vl/RAFT + custom warping error script |

- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed-with-fixes minimax-m3=confirmed-with-fixes] -> confirmed [license -> commercial_use=conditional] [confirmed by 3 of 3 juror(s) [confirmed, confirmed-with-fixes]]
- **Sources:** [The Unreasonable Effectiveness of Deep Features as a Perceptual Metric (LPIPS)](https://arxiv.org/abs/1801.03924) (Zhang, Isola, Efros, Shechtman, Wang, 2018) — LPIPS deep perceptual metric aligns with human judgment on image patch similarity; using frame-pair LPIPS as a temporal flicker signal is a standard practice in video quality research. ; [RAFT: Recurrent All-Pairs Field Transforms for Optical Flow](https://arxiv.org/abs/2003.12039) (Teed, Deng, 2020) — RAFT achieves SOTA optical flow estimation (Sintel EPE 2.855 px) and is the standard backbone for warping-error temporal consistency evaluation; Apache-2.0. ; [Frame Difference-Based Temporal Loss for Video Stylization](https://arxiv.org/abs/2102.05822) (Chen et al., 2021) — Establishes relational warping error (RWE) — subtract GT frame difference from warp error — as a more accurate temporal consistency metric than raw warping error in stylized video.

### Cross-family vision-LLM jury for repaint style + painterly + not-anime verdict · `recommended` · · community
**Quantitative metrics cannot catch 'technically within threshold but qualitatively wrong' repaint failures. The studio's existing cross-family vision-LLM jury (_concept_vision_qa.py: minimax-m3 / kimi / gemini, refute-by-default, 2-of-3 consensus, gemini as hyper-strict canary) is extended to the repaint axis: did the frame land a genuine painterly look, avoid the anime aesthetic, and preserve approved character design?**
Submit a 2-up comparison image (approved reference | repainted candidate) to the existing _concept_vision_qa.py jury with a repaint-specific rubric: (1) is the style painterly and consistent with the approved reference (not over-rendered, not flat-shaded, not 3D-looking, not anime)? (2) is character identity preserved? (3) is any palette deviation noticeable? Each model returns accept/reject + a reasoning note; 2-of-3 consensus is required for acceptance; a gemini reject alone triggers manual review (canary rule). The jury is the final qualitative gate before sprite-sheet assembly — only frames that pass all metric gates AND the jury are admitted.
- **For the pipeline:** The vision-LLM jury is the catch-all for metric-blind failures. Because the jury is already built and proven on concept QA, the marginal cost of adding a repaint rubric is low. Repaint-specific jury calls run per-cycle (one call per action, not per frame) to manage API cost. Log all jury outputs with reasoning for audit.
- **Engine:** custom · **Applies to:** verify · **Kind:** eval
- **VRAM:** 0
- **Output license:** commercial **yes** (license: External cloud APIs (minimax-m3, kimi, gemini) — no local weight NC issue) — API-based models; commercial use governed by each provider's API ToS. Gemini (Google), kimi (Moonshot AI), minimax-m3 (MiniMax) — verify ToS before shipping outputs derived from their APIs. As of 2025, all three permit commercial output under standard API agreements.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| jury_models |  | ○ | Studio-standard non-Qwen cloud family; refute-by-default framing. |
| call_frequency |  | ○ | Submit a representative frame from the cycle; full cycle review on borderline cases. |
| rubric_version |  | ○ | Version-control the rubric prompt; a prompt change invalidates prior baselines. |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| qualitative | 2-of-3 cross-family vision-LLM jury verdict (accept/reject) |  | 2-of-3 accept; gemini reject → manual escalation | — | _concept_vision_qa.py (studio harness) — repaint rubric extension |

- **Verify:** cross-family jury [deepseek-v4-pro=unverified glm-5.2=unverified minimax-m3=unverified] -> unverified [only 0 of 3 juror(s) confirmed [unverified]]

### Repaint accept/reject gate: assembling all sub-metrics into a single admission decision · `recommended` · · community
**Each sub-metric (identity, weapon rigidity, style match, detail loss, palette adherence, temporal flicker, jury verdict) is a necessary but not sufficient gate. The combined repaint gate runs all six metric checks and the jury check; a frame/cycle passes only if all checks pass, and failures are tagged with which gate(s) triggered for actionable diagnosis.**
A thin Python orchestrator runs the six quantitative metric recipes in sequence (identity-check → weapon-rigidity → style-match → detail-loss → palette-adherence → temporal-flicker) and then submits passing frames/cycles to the vision-LLM jury. Output is a per-frame/per-cycle structured record: {slug, frame_id, passed, failures: [{gate, metric, value, threshold}]}. A failed gate short-circuits downstream sprite-sheet assembly and routes the frame to the retry queue with the failure tag. All thresholds are externally configurable (YAML/JSON) to support per-character tuning without code changes. This gate is the admission checkpoint between the repaint pipeline and sprite-sheet assembly.
- **For the pipeline:** Tag-based failure routing enables targeted re-renders: a 'palette' failure → retry with stronger palette conditioning; a 'temporal' failure → retry with seed pinning or coherence post-pass; a 'identity' failure → retry with higher face-preservation ControlNet weight. The gate design is an andon stop (ANDON_AUTHORITY, workflow standard) — bad output does not propagate downstream.
- **Engine:** python · **Applies to:** verify · **Kind:** eval
- **VRAM:** 0
- **Output license:** commercial **yes** (license: Studio orchestrator code (no external weights)) — Orchestrator is pure studio Python; commercial-clean. Depends only on sub-metric licenses documented per recipe above.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| thresholds_file |  | ○ | Per-character, per-action threshold overrides. Version-controlled alongside canon. |
| short_circuit |  | ○ | Skip remaining metric gates after first failure to save compute. |
| jury_gate_on_metric_pass_only |  | ○ | Vision-LLM jury runs only if all 6 metric gates pass; avoids API spend on clearly-failed frames. |


**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| Thresholds are to-be-tuned: ship with conservative (wide) defaults and tighten per character as golden approved-repaint sets accumulate. |  |  |  |
| Do not lock thresholds into code — any hardcoded threshold that cannot be overridden per-character is a maintenance hazard. |  |  |  |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| gate | all-pass (6 metric gates AND jury pass) |  | all sub-gates pass (see individual recipes for per-metric thresholds) | — | repaint_gate.py (studio orchestrator) |

- **Verify:** cross-family jury [deepseek-v4-pro=unverified glm-5.2=unverified minimax-m3=unverified] -> unverified [only 0 of 3 juror(s) confirmed [unverified]]
- **Sources:** [The Unreasonable Effectiveness of Deep Features as a Perceptual Metric (LPIPS)](https://arxiv.org/abs/1801.03924) (Zhang, Isola, Efros, Shechtman, Wang, 2018) — LPIPS is used as a temporal-flicker sub-metric in the gate; cited here as the primary external metric paper underpinning the gate assembly.

### Weapon-continuity check post-repaint (length + tip position, reuse wave-1 detector) · `recommended` · · community
**The repaint step must not deform the weapon geometry. Reusing the wave-1 weapon-length and tip-position detector on the repainted frame versus the mesh-render source frame catches any repaint-induced weapon deformation (smearing, inpainting artifacts, style hallucination).**
Run the wave-1 weapon geometry extractor (length in pixels, tip-point coordinates) on the mesh-render frame and the corresponding repainted output. Compare: length deviation must be under a pixel tolerance and tip displacement under a fixed threshold. Because the wave-1 detector already handles this, the repaint gate simply adds a 'repainted frame' input channel and reuses all existing logic. Failures indicate the diffusion/img2img step hallucinated or smeared the weapon.
- **For the pipeline:** Repaint QA does not need a new weapon detector — extend the wave-1 harness to accept a (mesh_render, repainted) pair and report delta. Keeps the gate cheap and the harness unified.
- **Engine:** python · **Applies to:** verify · **Kind:** eval
- **VRAM:** 0
- **Output license:** commercial **yes** (license: Pipeline logic (studio code); no external weight restriction) — Pure geometry measurement on pixel data; no licensed model weights involved.
- **Fit:** rig 5/5 · studio 5/5

**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| High-strength repaint (high denoising strength / low img2img strength) is the most common cause of weapon smear — pair threshold with strength hparam. |  |  |  |


**Evaluation**

| Kind | Metric | Result | Threshold | Pass | Harness |
|---|---|---|---|---|---|
| metric | weapon-length-delta (pixels, repaint vs. mesh-render source) |  | <=3 px (tune per sprite resolution) | — | wave-1 weapon detector, repaint extension |
| metric | tip-displacement (pixels) |  | <=5 px | — | wave-1 weapon detector, repaint extension |

- **Verify:** cross-family jury [deepseek-v4-pro=unverified glm-5.2=unverified minimax-m3=unverified] -> unverified [only 0 of 3 juror(s) confirmed [unverified]]

