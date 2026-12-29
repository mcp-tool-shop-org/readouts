# Open mocap datasets & license traps
_Open/research motion-capture datasets and their licenses: CMU, AMASS, LAFAN1, Motion-X, 100STYLE, HumanML3D — which are commercial-safe vs RESEARCH-ONLY (the NC trap that poisons every downstream model trained on them)._ · wave 23 · 2026-12-26 · [‹ catalog index](README.md)

3 recipes · 2 recommended · 0 measured-on-rig.

| ↓ | Recipe | Engine | Applies | Evidence | Comm | Rig | Studio | ✓ |
|---|--------|--------|---------|----------|------|-----|--------|---|
| 2 | 100STYLE — Edinburgh Locomotion Style Dataset | n/a | locomotion/stylized-motion | ▸ reproduced | ✅ yes | 3 | 3 | ✓ |
| 5 | Truebones — Commercial Creature & Human Mocap Library | n/a | creature/locomotion/combat | partial | ✅ yes | 4 | 4 | ✓ |
| 6 | CMU Graphics Lab Motion Capture Database | n/a | locomotion/combat/interaction/research | ▸ reproduced | ⚠ cond | 2 | 3 | ✓ |

## Detail

### 100STYLE — Edinburgh Locomotion Style Dataset · `recommended` · ▸ reproduced
**100STYLE is a rare commercially-usable open mocap dataset: 100 locomotion styles (old, injured, proud, sneaky, etc.) from the University of Edinburgh under CC BY 4.0 — attribution required, commercial use permitted.**
Released in 2022 by Mason, Starke, and Komura at the University of Edinburgh, 100STYLE contains motion sequences for 100 distinct walking/running style categories, captured from multiple subjects, in BVH format. The dataset is hosted on Zenodo under CC BY 4.0. The style diversity is directly applicable to character personality differentiation in a JRPG — NPCs, party members, and enemies moving distinctively without needing creature mocap. Human motion only.
- **For the pipeline:** Commercially clean for direct use as animation reference or as training data for style-transfer models (provided model is kept internal or model outputs licensed appropriately). Retarget onto humanoid 2.5D rigs in Spine. Attribution required: cite Mason, Starke, Komura (2022). No creature motion; applies to the humanoid 30% of the roster, not the exotic species.
- **Engine:** n/a · **Applies to:** locomotion|stylized-motion · **Kind:** dataset
- **VRAM:** n/a
- **Output license:** commercial **yes** (license: CC BY 4.0 (Creative Commons Attribution 4.0 International)) — CC BY 4.0 permits commercial use, redistribution, and adaptation with attribution. No share-alike clause — derivative datasets and trained models are not forced open. This is the cleanest license in this lane for commercially-usable human locomotion variety.
- **Fit:** rig 3/5 · studio 3/5
- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed minimax-m3=confirmed] -> confirmed [confirmed by 3 of 3 juror(s) [confirmed]]
- **Sources:** [100STYLE Dataset — Zenodo](https://zenodo.org/records/8127870) (Mason, Starke, Komura (University of Edinburgh), 2022) — Licensed under Creative Commons Attribution 4.0 International (CC-BY-4.0). Commercial use is permitted with attribution.

### Truebones — Commercial Creature & Human Mocap Library · `recommended` · partial
**Truebones is a paid commercial mocap vendor offering royalty-free BVH/FBX packs for games, movies, and VR — including creature and animal content — with explicit commercial shipping rights. The main restriction is no redistribution of the raw data files.**
Truebones sells large packs of BVH/FBX motion captures through Gumroad, including 'The Motherlode' (30,000+ clips) and the FBX/BVH Zoo (75+ animated animals). License is explicitly royalty-free for commercial use in shipped products including games, movies, and VR. Redistribution or resale of the raw motion files is prohibited. The creature content (Zoo pack, ~$99) is particularly relevant for the studio's non-humanoid roster. Pricing is accessible for indie scale.
- **For the pipeline:** The FBX/BVH Zoo is the highest-leverage purchase in this lane for the studio: 75+ animated creatures give motion reference and retargeting source for exotic species. Integrate clips via Sprite Foundry's Spine rig layer — the prohibition on raw file redistribution is not triggered by embedding motion into a shipped game. Verify creature coverage against your specific roster species before purchasing.
- **Engine:** n/a · **Applies to:** creature|locomotion|combat · **Kind:** dataset
- **VRAM:** n/a
- **Output license:** commercial **yes** (license: Proprietary — royalty-free commercial license (no redistribution of raw files)) — Truebones terms (as of 2019, confirmed consistent through 2023): 'absolutely royalty free and can be used for any and all purposes even commercial, including Movies, Animations, Games, VR, AR, Research, and Education.' Re-Distribution or ReSale of raw .FBX, .BVH, or i-Motion files is prohibited. Attribution (credit) is requested. Evidence strength is 'partial' because the full TOS page is gated and the sourced summary comes from community aggregation — review the live TOS at truebones.gumroad.com before purchasing.
- **Fit:** rig 4/5 · studio 4/5

**Failure modes**

| Symptom | Cause | Fix | Field |
|---|---|---|---|
| No guarantee of coverage for highly exotic species (undead, elemental, abstract creatures) |  |  |  |

- **Best for:** creature-motion-reference (-, fit -) ; retarget-source (-, fit -) ; exotic-species-proxy (-, fit -)
- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed minimax-m3=confirmed] -> confirmed [confirmed by 3 of 3 juror(s) [confirmed]]
- **Sources:** [Truebones Terms of Service and Use Restrictions](https://truebones.gumroad.com/l/vlvPq) (Truebones Studios, 2019) — Products are absolutely royalty free and can be used for any and all purposes even commercial, including Movies, Animations, Games, VR, AR, Research, and Education. Re-Distribution or ReSale of Truebones in.FBX,.BVH or i-Motion formats is strictly prohibited. ; [Truebones FBX/BVH ZOO — 75+ Animals with Animations](https://truebones.gumroad.com/l/skZMC) (Truebones Studios, 2023) — Over 75 animated animals in FBX/BVH format, royalty-free for commercial use including game productions.

### CMU Graphics Lab Motion Capture Database · `situational` · ▸ reproduced
**The CMU mocap database is the most comprehensive free optical mocap archive (~2,500 sequences, 144 subjects) and permits inclusion in commercial products — but only prohibits resale of the raw data itself, making it conditionally safe for shipped games.**
Maintained by CMU since the early 2000s, this database covers a broad range of human motion including walking, sports, interaction, and acrobatics in AMC/BVH format. Its terms explicitly allow commercial product inclusion — the restriction is against reselling the raw data or converted clips as a standalone product. Attribution is requested but not legally mandated. All motion is human-only; no creature or animal content. For a 2.5D JRPG with a humanoid cast fraction, this is a viable low-cost starting source for secondary motion reference.
- **For the pipeline:** Safe to bake CMU clips into Spine proxy rigs or retarget onto humanoid characters in a shipped Steam game, provided you are not selling the raw BVH files. Verify the data came from mocap.cs.cmu.edu directly (several conversions float on the web under unclear terms). Credit the source in acknowledgments as requested.
- **Engine:** n/a · **Applies to:** locomotion|combat|interaction|research · **Kind:** dataset
- **VRAM:** n/a
- **Output license:** commercial **conditional** (license: Custom permissive (no named SPDX) — free for research and commercial products; no resale of raw data) — Commercial product inclusion is explicitly permitted; reselling the motion data itself (even in converted form like FBX) is prohibited. No downstream model poisoning since this is raw BVH/AMC data, not a model. Use in a shipped game as animation source is clean.
- **Fit:** rig 2/5 · studio 3/5
- **Verify:** cross-family jury [deepseek-v4-pro=confirmed glm-5.2=confirmed minimax-m3=confirmed] -> confirmed [confirmed by 3 of 3 juror(s) [confirmed]]
- **Sources:** [CMU Graphics Lab Motion Capture Database — FAQs & License](https://mocap.cs.cmu.edu/faqs.php) (CMU Graphics Lab, 2003) — Data is free for use in research projects; you may include this data in commercially-sold products, but you may not resell this data directly, even in converted form.

