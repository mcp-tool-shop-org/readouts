# Catalog — Blender 4.x for the studio's headless render & game-asset pipeline

Generated from `blender.db` · wave 8 · 2026-09-07. NEVER hand-edited — regenerated from the DB.

Current, adversarially-verified **Blender 4.x** practice for the studio's headless sprite-turnaround render pipeline (import a TRELLIS GLB → render 8-direction sprites → 2.5D game) plus game-asset prep. 83 recipes · 83 verified. Decisive axis = **Blender-4.x currency** (solid → wrong); the verifier flags Blender-3 staleness. Sibling KBs in this monorepo cover the models / engines / training / sprites / godot.

## By lane

| Lane | Recipes | Solid | Verified |
|---|---|---|---|
| [Headless rendering & bpy scripting](headless-bpy.md) | 9 | 8 | 9 |
| [Render engines: EEVEE Next & Cycles](render-engines.md) | 9 | 7 | 9 |
| [Color management & tone mapping](color-management.md) | 8 | 7 | 8 |
| [Import/export interchange](import-export.md) | 9 | 7 | 9 |
| [Lighting & camera rigs](lighting-camera.md) | 8 | 8 | 8 |
| [Mesh editing & cleanup](mesh-ops.md) | 8 | 8 | 8 |
| [Materials & texture baking](materials-baking.md) | 9 | 9 | 9 |
| [Geometry Nodes (procedural)](geometry-nodes.md) | 8 | 8 | 8 |
| [Rigging & animation](rigging-animation.md) | 8 | 7 | 8 |
| [Add-ons & ecosystem](addons-pipeline.md) | 7 | 6 | 7 |

## Flagged — needs care (not silently trusted)

_None flagged this wave — every recipe verified solid/plausible against current Blender 4.x._

## Lanes

- [Headless rendering & bpy scripting](headless-bpy.md) — blender --background --python, the bpy API (ops/data/context), CLI render flags, reproducible scene setup, installing python modules, 3.x->4.x API changes — how the studio's turnaround rig actually runs. (9 recipes)
- [Render engines: EEVEE Next & Cycles](render-engines.md) — EEVEE Next (4.2+, replaced legacy EEVEE) vs Cycles, GPU backends, samples/denoising, film_transparent alpha output, fast sprite-render settings. (9 recipes)
- [Color management & tone mapping](color-management.md) — AgX (4.0 default) / Standard / Filmic / Khronos PBR Neutral view transforms, exposure/look, OpenColorIO — and the AgX-washes-stylized-art fix for sprite renders. (8 recipes)
- [Import/export interchange](import-export.md) — glTF/GLB (the TRELLIS mesh input), FBX, OBJ (rewritten C++ importer), USD; vertex colors/materials, axis/scale conventions, the bpy import operators. (9 recipes)
- [Lighting & camera rigs](lighting-camera.md) — Area/Sun/HDRI lighting, camera-parented 3-point rigs, orthographic vs perspective cameras, the fixed 3/4-down ~35deg turnaround orbit, EEVEE Next shadows. (8 recipes)
- [Mesh editing & cleanup](mesh-ops.md) — Decimate/Remesh/Boolean, normals & the 4.1 Smooth-by-Angle change, merge/fill/clean — preparing imported TRELLIS meshes for render & export. (8 recipes)
- [Materials & texture baking](materials-baking.md) — Principled BSDF v2 (4.0 reorg), PBR setup, Cycles texture baking (Selected-to-Active, bake types), vertex-color->texture, UV & color-space for baking. (9 recipes)
- [Geometry Nodes (procedural)](geometry-nodes.md) — The GN modifier/editor, scattering/instancing, named attributes, the Repeat/Simulation zones (4.x), procedural props & asset variation for the game world. (8 recipes)
- [Rigging & animation](rigging-animation.md) — Armatures, Bone Collections (4.0, replaced bone layers), weighting, constraints/IK, drivers, the 4.4 Slotted Actions, glTF animation export to the engine. (8 recipes)
- [Add-ons & ecosystem](addons-pipeline.md) — The 4.2 Extensions platform, bundled pipeline add-ons, the bpy add-on API, enabling add-ons headlessly, and the GPL licensing caveat for shipped add-ons. (7 recipes)

## Legend

- **Currency** (the decisive axis): ✅ solid > ▸ plausible > ⚠ shaky > ⛔ blender-3 stale > ✗ wrong. The verifier web-checked each recipe against current Blender 4.x and flags Blender-3-isms (deprecated nodes, renamed APIs).
- **✓** verified (currency solid/plausible). **Blender** = the version the recipe targets (e.g. 4.x, 4.3+).
- This is a CODE/practice KB — no license/VRAM/rig-fit axes (those live in the sprites/model/engine KBs).
