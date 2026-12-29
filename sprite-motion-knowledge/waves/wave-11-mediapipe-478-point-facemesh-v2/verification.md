# Verification Receipt — Wave 11 (MediaPipe Face Landmarker V2 478-Point Face Mesh Contracts & Studio Seams)

**Verification mode:** Direct primary-source inspection of upstream `google-ai-edge/mediapipe` (`Apache-2.0`) raw files (`face_mesh_connections.py`, `canonical_face_model.obj`, `tensors_to_face_landmarks_graph.cc`, `face_blendshapes_graph.cc`), official Google MediaPipe FaceMesh V2 and Face Blendshapes Model Cards, foundational arXiv technical reports (`1907.06724`, `2006.10962`, `2006.11341`), and `mcp-tool-shop-org/facet` `v0.12.3` (`tools/charter_preflight.py`, `PIPELINE_STACK.json`) on `2026-12-25`.

| Lane | Recipe Slug | Evidence Strength | Primary Basis |
| :--- | :--- | :--- | :--- |
| `rigging` | `mediapipe-facemesh-v2-478pt-facet-hero-face-hands-driver` | `reproduced-from-source` | `tensors_to_face_landmarks_graph.cc` (`kMeshWithIrisLandmarksNum = 478`, `L106-182`), `face_blendshapes_graph.cc` (`146`-pt subset, `52`-entry `kBlendshapeNames` w/ `_neutral` & no `tongueOut`, `L88-143`), FaceMesh V2 Model Card (`2.62%` / `3.24%` IOD MAE), `facet` `hero_face_hands` node/morph contract. |
| `identity-preserve` | `mediapipe-facemesh-v2-oval-and-4x4-yaw-mask-replaces-insightface` | `reproduced-from-source` | `canonical_face_model.obj` (`468` verts, `468` UVs, `898` tris, metric cm), `face_mesh_connections.py` (`36`-edge `FACEMESH_FACE_OVAL`), `arXiv:2006.11341` (`11.7 +/- 0.5 mm` iris metric ruler), Apache-2.0 SPDX replacement for non-commercial InsightFace. |
