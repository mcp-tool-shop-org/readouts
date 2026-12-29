# Verification Receipt — Wave 10 (Facet v0.12.3 Provenance Manifest, Rig-Deformation Preflight, & Immutable Release Contract)

**Verification mode:** Primary-source verification against `mcp-tool-shop-org/facet` `v0.12.3` (`fd7b708b311be6be6676574dfedd743dbb8a5666`), Release workflow run `51748610727`, live PyPI (`facet-mcp==0.12.3`), live npm (`@mcptoolshop/facet@0.12.3`), live sealed GitHub Release (`10` Cosign-signed assets, `isDraft: false`), and live GitHub Pages (`HTTP 200`) on `2026-12-25`.

| Lane | Recipe Slug | Evidence Strength | Primary Basis |
| :--- | :--- | :--- | :--- |
| `motion-licensing` | `facet-pipeline-stack-manifest-and-env-drift-auditor` | `measured-on-rig` | `facet` `fd7b708` `PIPELINE_STACK.json` + `tools/pipeline_stack_audit.py` (`809` lines, `L90`, `L168`, `L177`, `L211`, `L725`, `L732`), `1,573` total / `1,516` hermetic tests. |
| `motion-verify` | `facet-charter-preflight-rig-deformation-gate` | `measured-on-rig` | `facet` `fd7b708` `tools/charter_preflight.py` (`2,880` lines, `_check_rig_deformation` `L2169`, `--check-rig-deformation` `L2768`), `T127` + `FACET-DOGFOOD-01..07`. |
| `motion-arch` | `facet-immutable-release-tag-push-and-self-check-contract` | `measured-on-rig` | `facet` `fd7b708` `CHANGELOG.md` (`v0.12.2 -> v0.12.3` Immutable Releases `HTTP 422` lesson), `Release` run `51748610727`, live PyPI/npm/MCP Registry/GitHub Release/Pages verification. |
