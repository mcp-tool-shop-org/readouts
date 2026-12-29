# Identity & face preservation
_Keeping the APPROVED face/character through repaint + across frames: face-preserve (de-lit), IP-Adapter-FaceID, inpaint-only / low-denoise face regions, ArcFace-guided locks. License-aware (InsightFace weights are NC)._ · wave 23 · 2026-12-26 · [‹ catalog index](README.md)

2 recipes · 2 recommended · 0 measured-on-rig.

| ↓ | Recipe | Engine | Applies | Evidence | Comm | Rig | Studio | ✓ |
|---|--------|--------|---------|----------|------|-----|--------|---|
| 2 | IP-Adapter (base, ViT-bigG) reference-image identity conditioning | comfyui | identity | ▸ reproduced | ✅ yes | 5 | 4 | ✓ |
| 2 | Masked-face differential-denoise repaint (preserve the approved face) | comfyui | identity | ▸ reproduced | ✅ yes | 5 | 5 | ✓ |

## Detail

### IP-Adapter (base, ViT-bigG) reference-image identity conditioning · `recommended` · ▸ reproduced
**The non-FaceID IP-Adapter (Apache 2.0, OpenCLIP-ViT-bigG image encoder) can inject the approved concept-art face as a reference image, biasing generation toward that character's identity without any NC face-recognition encoder.**
IP-Adapter base uses an OpenCLIP ViT-bigG encoder (Apache 2.0 / OpenAI open weight, no InsightFace) to embed a reference image. Setting adapter weight 0.3–0.6 alongside the body ControlNet channels biases the sampler toward the reference character's face/palette. The signal is weaker than FaceID variants but is commercial-clean and avoids the InsightFace NC trap. Best used in combination with the differential-denoise mask.
- **For the pipeline:** Complement the masked-face-differential-denoise recipe with a light IP-Adapter base injection (weight 0.3–0.5) when cross-view drift is mild. Stronger weights can fight the ControlNet structure guidance — test at 0.35 first.
- **Engine:** comfyui · **Applies to:** identity · **Base:** SDXL · **Kind:** technique
- **VRAM:** 16–24
- **Output license:** commercial **yes** (license: Apache 2.0 (code and weights; image encoder: OpenCLIP-ViT-bigG which is MIT/Apache)) — IP-Adapter base (h94/IP-Adapter, Apache 2.0) uses OpenCLIP ViT-bigG — not InsightFace/ArcFace — so no NC restriction. FaceID variant is a separate model with NC restrictions; this recipe explicitly uses the non-FaceID base model.
- **Fit:** rig 5/5 · studio 4/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| adapter_weight |  | ○ |  |
| encoder |  | ○ |  |


**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| High adapter weight (>0.65) overrides the ControlNet structure pass and produces pose drift. |  |  |  |
| Does not lock hard facial landmarks — combine with masked-face-differential-denoise for structural face lock. |  |  |  |

- **Best for:** license-clean (-, fit -) ; commercial (-, fit -) ; identity-bias (-, fit -)
- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed minimax-m3=confirmed] -> confirmed [confirmed by 3 of 3 juror(s) [confirmed]]
- **Sources:** [h94/IP-Adapter — Hugging Face model card](https://huggingface.co/h94/IP-Adapter) (Hu et al. (Tencent AI Lab), 2024) — Base IP-Adapter is Apache 2.0, uses OpenCLIP-ViT-H-14 (SD1.5) or ViT-bigG-14 (SDXL) — no InsightFace dependency; commercial use permitted.

### Masked-face differential-denoise repaint (preserve the approved face) · `recommended` · ▸ reproduced
**Masking the face region and repainting it at low denoise strength (~0.2–0.3) while the body repaints at higher strength preserves the approved painterly face through the style pass — no face-recognition weights required, making it fully commercial-clean.**
Segment the face bounding box (e.g. via SAM or a static mask); in the ControlNet repaint graph route the face sub-region through a Differential Diffusion node at denoise ~0.2–0.3 and route the body at 0.6–0.8. The approved face survives nearly untouched while the body picks up the house painterly style. Pairs directly with the studio's existing de-lit face-preserve pass. No InsightFace, ArcFace, or any NC face-ID model is touched.
- **For the pipeline:** This is the default, license-clean identity lock for the §D repaint. Use it first. Reserve heavier face-ID conditioning (IP-Adapter or PuLID) only for cases where differential masking alone still drifts across views or frames.
- **Engine:** comfyui · **Applies to:** identity · **Kind:** technique
- **VRAM:** 16–28
- **Output license:** commercial **yes** (license: n/a (masking + differential-denoise technique); Qwen-Image-Edit-2511 Apache 2.0 base) — Pure masking plus differential denoise — no face-recognition weights, so none of the InsightFace/ArcFace NC restrictions apply. Commercial-clean on any Apache-licensed diffusion base.
- **Fit:** rig 5/5 · studio 5/5

**Hyperparameters**

| Param | Value | Req | Note |
|---|---|---|---|
| face_denoise |  | ○ |  |
| body_denoise |  | ○ |  |


**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| If face mask bleeds into collar or hair the style boundary looks seamed — tighten mask or feather it. |  |  |  |
| At <0.15 denoise the face lighting no longer responds to the body relight, producing a flat-faced phantom effect. |  |  |  |

- **Best for:** identity-lock (-, fit -) ; license-clean (-, fit -) ; commercial (-, fit -)
- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed-with-fixes minimax-m3=unverified] -> confirmed [confirmed by 2 of 3 juror(s) [confirmed, confirmed-with-fixes, unverified]]
- **Sources:** [Differential Diffusion: Giving Each Pixel Its Strength](https://arxiv.org/abs/2306.00950) (Eran Levin, Ohad Fried, 2023) — Introduces per-pixel / per-region denoise strength control inside diffusion sampling; lower strength in a masked region preserves original pixels while surrounding regions change freely. ; [Differential Diffusion node — ComfyUI feature request thread](https://github.com/Comfy-Org/ComfyUI/issues/2671) (Comfy-Org community, 2024) — Confirms Differential Diffusion is implemented in ComfyUI via a dedicated node accepting a per-pixel change-map mask alongside Inpaint Model Conditioning.

