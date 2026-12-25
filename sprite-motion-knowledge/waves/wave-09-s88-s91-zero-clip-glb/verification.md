# Verification Receipt — Wave 09 (Sprints 88–91 All-Parts Zero-Clip GLB & SkinTokens Audit)

**Verification mode:** Primary-source rig measurement + live repository/code inspection + Director MP4 Review Desk ledger audit (`2026-12-25`).

| Lane | Recipe Slug | Evidence Strength | Verdict | Primary Basis |
| :--- | :--- | :--- | :--- | :--- |
| `motion-verify` | `all-parts-moller-trumbore-glb-clip-scanner` | `measured-on-rig` | `verified=1` | `armature` `c1abd15` (`tools/armature_core/glb_clip_scanner.py`, `30/30` pytest), `36` clips / `17` GLBs audit, `9/9` `5/5 PASS` Director sign-off (`review_ledger.json`, `2026-12-25T00:23:16Z`), Möller & Trumbore (1997) DOI `10.1080/10867651.1997.10487468`. |
| `rigging` | `garment-24-bone-verlet-coat-drape-and-buckle-purification` | `measured-on-rig` | `verified=1` | `armature` `c1abd15` (`tools/armature_core/garment_sim.py`, `30/30` pytest), `S91_C01-C04_v12` + `S88_W05/W06/R02/R03_v6` reloaded-GLB scans (`0` external poke-through) + 4-angle proofs + VRM `VRMC_springBone-1.0` spec. |
| `rigging` | `coupled-bimanual-self-collision-ik-and-bracer-purification` | `measured-on-rig` | `verified=1` | `armature` `c1abd15` (`tools/armature_core/self_collision_ik.py`, `30/30` pytest), `7/7` Sprint 91 `5/5 PASS` Director ledger (`S91_E03_warden_scan` retired), Khronos glTF 2.0 spec. |
| `rigging` | `signed-back-to-back-normal-dc-wall-pairing-and-multimorph-pmbank` | `measured-on-rig` | `verified=1` | Sprint 89–90 `13/13` `5/5 PASS` multi-morphology `.pmbank` runs (`build_and_verify_gargoyle_v3.py`, `S90_WB03_gargoyle_hover_v4` `309 -> 0` tris across `593` frames), Hu et al. (2009) PNAS & Marvi et al. (2014) Science. |
| `rigging` | `skintokens-gpl3-michelangelo-subprocess-isolation-audit` | `reproduced-from-source` | `verified=1` | Direct primary-source inspection of `VAST-AI-Research/SkinTokens` (`michelangelo/models/tsal/sal_perceiver.py`, `44.1%` verbatim `GPL-3.0` `NeuralCarver/Michelangelo` overlap) and `VAST-AI/SkinTokens` Hugging Face checkpoint card (`rep-76c3be`, `2026-12-23`). |

## License & Contract Notes

- **SkinTokens correction applied toward stricter commercial posture:** Wave 4 (`unirig-skintokens-successor`) recorded `SkinTokens` as `MIT`; Wave 9 records the verified `GPL-3.0` embedded `Michelangelo` dependency (`commercial_use: "conditional"`, `os_subprocess_only`, zero `.ckpt` redistribution inside MIT packages).
- **Zero unverified speculative leads:** All 5 Wave 9 recipes carry primary URLs and direct rig/source verification receipts.
