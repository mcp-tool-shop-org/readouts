# Catalog — Godot-4 dev knowledge (architecture · grid · combat · 2.5D render · UI · tooling)

Generated from `godot.db` · wave 7 · 2026-09-07. NEVER hand-edited — regenerated from the DB.

Current, adversarially-verified **Godot 4** practice for building a 2.5D turn-based tactical RPG). 108 recipes · 108 verified. Decisive axis = **Godot-4 currency** (solid → wrong); the verifier flags Godot-3 staleness. Sibling KBs in this monorepo cover the models / engines / training / sprites.

## By lane

| Lane | Recipes | Solid | Verified |
|---|---|---|---|
| [Project & scene architecture](architecture.md) | 14 | 10 | 14 |
| [Grid & tactical movement](grid-movement.md) | 29 | 23 | 29 |
| [Turn-based combat architecture](turn-combat.md) | 11 | 8 | 11 |
| [Rendering & 2.5D sprites](rendering-2.5d.md) | 10 | 6 | 10 |
| [Tactical UI (legibility)](ui-tactical.md) | 13 | 8 | 13 |
| [Tooling, test, export, CI](tooling-test-export.md) | 31 | 25 | 31 |

## Flagged — needs care (not silently trusted)

| Lane | Recipe | Currency | Note |
|---|---|---|---|
| Tactical UI (legibility) | Override _make_custom_tooltip() to show full deterministic breakdowns on hover | ⚠ shaky | CORRECTED: Issue #39677 ('Custom tooltip placement bug when using _make_custom_tooltip') i |

## Lanes

- [Project & scene architecture](architecture.md) — Godot 4 scene/node composition, autoload singletons, signals/event-bus, the Resource (.tres) data-driven pattern for units/abilities/parts, state management, save/load. (14 recipes)
- [Grid & tactical movement](grid-movement.md) — TileMapLayer grid, coordinate systems, AStarGrid2D vs flood-fill movement range, range highlighting, cursor/selection, + the open-source Godot-4 tactical-RPG frameworks (license + 4.x compat). (29 recipes)
- [Turn-based combat architecture](turn-combat.md) — Turn/initiative ordering, action-point economy, the turn state machine, deterministic damage/effects, ability/status as Resources, part/called-shot targeting, enemy AI. (11 recipes)
- [Rendering & 2.5D sprites](rendering-2.5d.md) — 2D rendering of painterly sprites, Y-sort/depth, 2D lighting (CanvasModulate/Light2D/normal maps/glow), AnimatedSprite2D vs AnimationPlayer, atlases, the renderer choice. (10 recipes)
- [Tactical UI (legibility)](ui-tactical.md) — Control nodes & containers, the Theme system, the legibility-critical HUD (shown outcomes, loot panels, collateral indicator, range/AP), tooltips, responsive layout. (13 recipes)
- [Tooling, test, export, CI](tooling-test-export.md) — GUT unit testing, debugging/profiling, headless + GitHub-Actions CI, export templates + Windows/Steam, performance for tactical grids, the Godot .gitignore + version control, the LLM-crew data-authoring workflow. (31 recipes)

## Legend

- **Currency** (the decisive axis): ✅ solid > ▸ plausible > ⚠ shaky > ⛔ godot-3 stale > ✗ wrong. The verifier web-checked each recipe against current Godot 4.x and flags Godot-3-isms (deprecated nodes, renamed APIs).
- **✓** verified (currency solid/plausible). **Godot** = the version the recipe targets (e.g. 4.x, 4.3+).
- This is a CODE/practice KB — no license/VRAM/rig-fit axes (those live in the sprites/model/engine KBs).
