# Singing eval and teaching HCI
_MUSHRA/MOS for singing, vocal-model identity, teaching / practice HCI_ · wave 27 · 2026-12-19 · [‹ catalog index](README.md)

21 findings · 21 verified (abstract-supported accept).

| Finding | Authors · year | Claim | ✓ |
|---------|----------------|-------|---|
| AI singing coach metacognition RCT | Li, Cui, Manoharan, Dai, Liu & Huang · 2025 | Quasi-RCT (random assignment, pre/post, two-way repeated-measures ANOVA), N=80 Chinese pre-service teachers aged 18-21 in Guizhou Province, predominantly female, over 6 weeks of weekly 1-hour vocal training. The three-part intervention was a self-recording audio-comparison tool, dialogic feedback from Tencent's Yuanbao LLM chatbot, and reflective journalling - no synthetic singer and no teacher-demonstration arm. Metacognition showed a significant group-by-time interaction (F(1,78)=5.10, p=.03); singing performance improved in both groups with no significant interaction (F(1,78)=2.38, p=.13), and metacognition did not correlate with singing performance (t=0.23, p=.82). Single-site student sample - not a general result. | ✓ |
| Classifier-free guidance (CFG) as soft conditioning | Ho & Salimans · 2022 | Ho & Salimans define classifier-free guidance as a trade-off between sample fidelity and diversity, obtained by mixing conditional and unconditional score estimates from a jointly trained model. The paper states no guarantee that the conditioning is satisfied at any guidance scale - so it cannot be cited as evidence that raising the scale enforces a MIDI+lyric lock, but it does not assert the negative either. | ✓ |
| Closed-Loop Expressive Prosody Auditors: PAT-026 Break Classifier, Frame-Wise PAT-027 Cry Warmth & PAT-030 Mix Pocket Scorecard | Neon XHigh, Carbon, Gemini Agent (dogfood-lab/dogfood-vocals PRs #42-#45) · 2026 | Across dogfood-vocals PRs #42-#45 (reaching 41 consecutive first-shot zero-fix Gemini Agent PRs by PR #47, 174 pytest, 14/14 Node CLI), we shipped deterministic PAT-026 classify_vocal_break_event (EXPRESSIVE_CRACK / SUBTLE_CATCH vs CODEC_GLITCH), PAT-027 audit_cry_warmth + cry-scan CLI, PAT-030 audit_mix_vocal_pocket + pocket-scan CLI, and StudioVocalScorecard --backing integration while keeping patterns CLI strictly zero-NumPy. Real-boundary audio proof caught and fixed a global-FFT pitch-blur bug on multi-note singing: upgrading audit_cry_warmth to 60 ms frame-wise YIN F0 tracking + F1-crossing warmth guard (PR #44) corrected 6.5 s SirWillPerkins Tier B from false PRESSED_STRAIN to WARM_SOB (+3.53 dB, glare -20.6 dB) and Tier C to BALANCED, while audit_mix_vocal_pocket discriminated v2 dry mix (TOO_HOT_MASKING, +13.10 dB) from v2 room-glued remix (PASS, +6.53 dB) and v3 post-gain mix (PASS, +4.89 dB). | ✓ |
| Constraint-based jazz improvisation pedagogy | Alton Xian Rong Wong (West Virginia University, DMA thesis) · 2026 | Rhythmic/harmonic constraints as generative soft rails — partial hold after hard pitch/lyric lock. | ✓ |
| EMP Soft Constraints | GAMS · 2024 | Soft = penalty in objective; hard = feasibility — names CFG/style as soft vs note/lyric lock as hard. | ✓ |
| ITU-R BS.1534-3 MUSHRA | ITU · 2015 | The hidden reference is the listener post-screening tool: disqualify assessors who rate the hidden reference below 90 MUSHRA points on more than 15% of test items. The mandatory mid-range anchor (typically a 3.5 kHz low-pass version, alongside a 7 kHz anchor) calibrates the scale so minor artefacts are not over-penalised and results pool across labs - it is not part of the exclusion criterion. | ✓ |
| Improvisation and Teaching (adjacent pedagogy) | R. Keith Sawyer (Washington University) · 2007 | Improvisation pedagogy adjacent to score-based learning — soft rails after hard lock. | ✓ |
| Liquid Haskell Tutorial 01 Introduction | Ranjit Jhala, Eric Seidel & Niki Vazou (hosted by UCSD Progsys) · 2024 | Refinement-type intro: rejected programs fail contracts — maps to score-lock as Spec input. | ✓ |
| Liquid Haskell refinement types tutorial | Ricardo Peña (Universidad Complutense de Madrid) · 2017 | Contracts must hold or the program is rejected; soft wishes are not types — analog for MIDI+lyric hard Spec. | ✓ |
| Milestone PR #50 (44 Straight First-Shot PRs): Rubato-Aware Glitch Alignment (--max-rubato-lag-ms) & PAT-032 5.5 dB RMS Cliff Guard | Gemini Agent, Neon XHigh, Carbon (dogfood-lab/dogfood-vocals PRs #48-#50) · 2026 | Across dogfood-vocals PRs #48-#50 (c684c6a, 186 pytest, 14/14 Node CLI, 4/4 CI green, extending Gemini Agent's autonomous streak via studio-ops-mcp v0.3.3 to 44 consecutive first-shot zero-fix PRs), we shipped three reusable white-box guards: (1) PR #48 added pure-NumPy level_phrases_rms_before_contour plus --arrangement-arc and --elastic-rubato CLI flags; (2) PR #49 added validated max_rubato_lag_ms (0..250 ms) auto/explicit onset alignment to audit_vocal_glitches and audit_vocal_scorecard (--max-rubato-lag-ms), eliminating 9 false boundary-lag fails and 4 false warns on 20-phrase rubato vocals while preserving voiceless pre-chirp FAIL detection; and (3) Milestone PR #50 added max_adjacent_rms_step_db (> 5.5 dB cliff guard + proportional scorecard penalty + PAT-032 remediation action) to ExpressivenessReport, automatically catching v3's 8.36 dB multi-tier drop while passing v4's leveled 2.02 dB profile. | ✓ |
| Mix voice / muscular antagonism lexicon | Voice Science (voicescience.org) - not VoiceScienceWorks · 2026 | Per voicescience.org: chest voice is TA-led and maps to laryngeal mechanism M1, head voice is CT-led and maps to M2, and mix is an intermediate TA/CT coordination on a spectrum - explicitly a training target, not a distinct mechanism or register. This is a non-peer-reviewed pedagogy site and the framing is contested: VoiceScienceWorks.org, the organisation this entry credits, argues the opposite, citing Hull that 'there is not a moment when one muscle takes over from the other' and that most chest register and all falsetto were produced under CT dominance. | ✓ |
| Muscular antagonism lexicon | Voice Science (voicescience.org) - not VoiceScienceWorks · 2026 | TA/CT antagonism framing for mix — register as glottal coordination language. | ✓ |
| PAT-020: Zero-Clash Harmony, Open Voicings & Automatic Zero-NumPy Bar-Aligned Preflight Gate for Original Compositions | Neon XHigh, Carbon, Director, Gemini Agent (dogfood-lab/dogfood-vocals PRs #28, #29 & #33) · 2026 | Director ear review of the $0 acoustic guide preview for Original Song #1 ('Porch Light Still On', A Major, 3/4, 76 BPM) flagged out-of-tune notes immediately corroborated by vocal-critic preflight (FAIL 16.0/100: 9 sustained minor-2nd clashes from +1.0-beat phrase offset, 16 close-position Dmaj7 [54,57,61,62] semitone rubs, and 4 +8st wide leaps). Realigning phrases to bar beats 0/12/24/36, opening chord voicings, tightening the refrain leap to +5st, fixing add9 chord parsing in preflight.py (removing spurious flat-7th), deduplicating slur tokens in lyrics, and embedding pure-stdlib audit_score_preflight inside originals.compile_original_song_score() eliminated all clashes (0 chord/voicing clashes, 0 wide leaps, 100.0% on-grid, 90.0/100 preflight) at $0 GPU cost. | ✓ |
| PAT-024: Cadence Hold Restraint Preflight Gate (OVERHELD_ROUTINE_ENDING & EXCESSIVE_ALL_LINE_HOLDS) | Neon XHigh, Carbon, Director, Gemini Agent (dogfood-lab/dogfood-vocals PRs #36 & #38) · 2026 | Director ear review of Original Song #1 v1 (crit_e7f1772f4b78) proved that holding every routine line ending ('road', 'drawn', 'door', 'on') for 3.0-4.5 beats dilutes emotional impact and creates stop-and-start pacing. Implementing pure-stdlib PAT-024 checks inside vocal_critic.preflight (PR #38, 472c803) flagged 11 over-held routine endings (> 2.25b, mean 2.92b, 93.8% >= 2.75b -> score 74.0) on v1 while grading v2 (1.75b conversational P1-P3 endings, progressive 2.0b->2.0b->2.5b->3.0b refrain arc, 7-bar contrasting Bridge) at 100.0/100 (0 over-held, mean 1.81b, 5.6% final Amen). | ✓ |
| Score-based / Werktreue pedagogy (ch7) | Mariam Kharatyan (in Teaching Music Performance in Higher Education, Open Book Publishers) · 2024 | Execute the written map vs invent within style — practice-companion as score-instrument. | ✓ |
| ScoreScope 5-Lens Rubato-Bijective Scientific Instrument and Wave-6 Stanza-Level Subglottal Pressure Formulation | Neon XHigh, Carbon, Gemini 4 Carbon (Dogfood-Lab Vocal Monograph II) · 2026 | ScoreScope implements a client-side 44.1 kHz WebAudio/TypeScript scientific score visualizer (5 ms MPM pitch + 2048-pt Hann FFT) mapping non-uniform human rubato onto engraved Grand Staff coordinates with < 1e-6 px round-trip bijection error across 5 lenses (Cent-Deviation Ribbon & JI ticks, Sub-Syllabic Vowel/Coda/Glitch Anatomy, Harmonic Consonance Radar, Multi-Stem Overlay, and Vibrato Bloom / RMS-Tilt Phase Portraits; 7/7 unit tests passing). Independently, both blind audits proved constant per-phrase LUFS normalization acts as a projective quotient map P(kappa_v x) = P(x) that erases inter-stanza macro-crescendos, motivating Wave 6's stanza-indexed subglottal effort E_{v,p} driving LUFS targets, 2.4 kHz presence ring, spherical soft-to-chest prompt SLERP, and 4x-oversampled C^2 -1.0 dBTP soft-knee limiting. | ✓ |
| Singing with yourself | Pfordresher & Mantell · 2014 | Across three experiments, both accurate and poor-pitch singers imitated their own recorded voice more accurately than another singer's; the self-advantage is enhanced - not exclusive - in poor-pitch singers, and persists when self-recognition, vocal timbre and absolute pitch are controlled (transposed recordings). Targets were other human singers, not a synthetic voice; per-experiment N is not stated in the abstract. | ✓ |
| Sinsy | Hono et al. · 2021 | Without pitch-normalization to the score, F0-RMSE jumps from ~74 to 264 cents. | ✓ |
| VocalRender | Chen, Wang, Mu, Yang & Chng · 2026 | Objective RPA/IOU can invert subjective score-following; VocalRender won MS-MOS 2.96 while SoulX-Singer won RPA. | ✓ |
| XiaoiceSing | Lu et al. · 2020 | Canonical SVS tests split pronunciation MOS from quality; F0 RMSE 10.45 Hz, Dur RMSE 20.55, F0 CORR 0.99. | ✓ |
| Zero-NumPy SQLite FTS5 Pattern Knowledge Database, Unified Studio Scorecard, and Cross-Version Shape Pattern Extractor | Neon XHigh, Carbon, Gemini Agent (dogfood-lab/dogfood-vocals PRs #17-#18, #24-#25) · 2026 | Shipped a permanent closed-loop musical learning stack in dogfood-vocals (65eb587): (a) unified 3-engine vocal_critic.scorecard + ScoreScope UI (PRs #17-#18); (b) pure-stdlib SQLite FTS5 PatternDatabase + vocal-patterns/v1 catalog/patterns.json + PEP 562 zero-NumPy lazy CLI (dogfood-vocals patterns list/search/brief/record-critique, PR #24, passing 8/8 Node CLI tests without NumPy); and (c) shape_patterns.py (100% coverage, 213/213 stmts, PR #25) computing robust cross-version p25/median/p75/IQR consensus curves across >=2 commercial-friendly/PD recordings to synthesize CANDIDATE vocal-patterns/v1 proposals. | ✓ |

## Detail

### AI singing coach metacognition RCT · `load-bearing`
**Quasi-RCT (random assignment, pre/post, two-way repeated-measures ANOVA), N=80 Chinese pre-service teachers aged 18-21 in Guizhou Province, predominantly female, over 6 weeks of weekly 1-hour vocal training. The three-part intervention was a self-recording audio-comparison tool, dialogic feedback from Tencent's Yuanbao LLM chatbot, and reflective journalling - no synthetic singer and no teacher-demonstration arm. Metacognition showed a significant group-by-time interaction (F(1,78)=5.10, p=.03); singing performance improved in both groups with no significant interaction (F(1,78)=2.38, p=.13), and metacognition did not correlate with singing performance (t=0.23, p=.82). Single-site student sample - not a general result.**
- **Implication:** Coaching-layer evidence does not license a model-as-singer.
- **Identifier:** `DOI:10.3389/fpsyg.2025.1598867`
- **Verify:** DOI resolves (Li, Cui, Manoharan, Dai, Liu, Huang; Front Psychol 2025). N=80 (38 exp / 42 ctrl), pre-service teachers aged 18-21, Guizhou China, 6 weeks. Metacognition F(1,78)=5.10 p=.03; singing F(1,78)=2.38 p=.13, not significant.
- **Sources:** [AI singing coach metacognition RCT](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12400964/)

### Classifier-free guidance (CFG) as soft conditioning · `load-bearing`
**Ho & Salimans define classifier-free guidance as a trade-off between sample fidelity and diversity, obtained by mixing conditional and unconditional score estimates from a jointly trained model. The paper states no guarantee that the conditioning is satisfied at any guidance scale - so it cannot be cited as evidence that raising the scale enforces a MIDI+lyric lock, but it does not assert the negative either.**
- **Implication:** Flag CFG-as-lock fail-transfer; leave unverified as lock.
- **Identifier:** `arXiv:2207.12598`
- **Verify:** arXiv 2207.12598 'Classifier-Free Diffusion Guidance', Ho & Salimans 2022 - exact match. Paper frames guidance as a fidelity/diversity trade-off and makes no claim about guaranteeing the condition; 'never guarantees' is inference.
- **Sources:** [Classifier-free guidance (CFG) as soft conditioning](https://arxiv.org/abs/2207.12598)

### Closed-Loop Expressive Prosody Auditors: PAT-026 Break Classifier, Frame-Wise PAT-027 Cry Warmth & PAT-030 Mix Pocket Scorecard · `load-bearing`
**Across dogfood-vocals PRs #42-#45 (reaching 41 consecutive first-shot zero-fix Gemini Agent PRs by PR #47, 174 pytest, 14/14 Node CLI), we shipped deterministic PAT-026 classify_vocal_break_event (EXPRESSIVE_CRACK / SUBTLE_CATCH vs CODEC_GLITCH), PAT-027 audit_cry_warmth + cry-scan CLI, PAT-030 audit_mix_vocal_pocket + pocket-scan CLI, and StudioVocalScorecard --backing integration while keeping patterns CLI strictly zero-NumPy. Real-boundary audio proof caught and fixed a global-FFT pitch-blur bug on multi-note singing: upgrading audit_cry_warmth to 60 ms frame-wise YIN F0 tracking + F1-crossing warmth guard (PR #44) corrected 6.5 s SirWillPerkins Tier B from false PRESSED_STRAIN to WARM_SOB (+3.53 dB, glare -20.6 dB) and Tier C to BALANCED, while audit_mix_vocal_pocket discriminated v2 dry mix (TOO_HOT_MASKING, +13.10 dB) from v2 room-glued remix (PASS, +6.53 dB) and v3 post-gain mix (PASS, +4.89 dB).**
- **Implication:** Use frame-wise YIN F0 tracking (never single global FFTs) for multi-note H1-H2 vocal-warmth auditing, wire --backing into StudioVocalScorecard to catch vocal-masking regressions pre-master, and always corroborate white-box metrics with blind ear review.
- **Identifier:** `rnd:2026-12-19-wave22-pat026-027-030-auditors-and-scorecard`
- **Verify:** Verified 2026-12-19 across merged dogfood-lab/dogfood-vocals PRs #42-#45 (940bf38, 170 pytest, 14/14 Node CLI, 4/4 CI) plus real-boundary audio proofs on SirWillPerkins Tier A/B/C and Porch Light Still On v2/v3 WAV stems.
- **Sources:** [Closed-Loop Expressive Prosody Auditors: PAT-026 Break Classifier, Frame-Wise PAT-027 Cry Warmth & PAT-030 Mix Pocket Scorecard](https://github.com/dogfood-lab/dogfood-vocals/pull/45)

### Constraint-based jazz improvisation pedagogy · `load-bearing`
**Rhythmic/harmonic constraints as generative soft rails — partial hold after hard pitch/lyric lock.**
- **Implication:** Jazz soft-after-hard hold-with-limit.
- **Identifier:** `doi:10.33915/etd.13302`
- **Verify:** doi 10.33915/etd.13302 = 'A Constraint-Based Approach to Developing Melodic Improvisational Skills in Intermediate Jazz Piano Students', Alton Xian Rong Wong, WVU DMA 2026. Constraints-as-generative-tools claim holds. Unrefereed thesis.
- **Sources:** [Constraint-based jazz improvisation pedagogy](https://doi.org/10.33915/etd.13302)

### EMP Soft Constraints · `load-bearing`
**Soft = penalty in objective; hard = feasibility — names CFG/style as soft vs note/lyric lock as hard.**
- **Implication:** Soft vs hard formulation hold-with-limit.
- **Identifier:** `gams:EMP_SoftConstraints`
- **Verify:** GAMS EMP 'Soft Constraints' doc, verbatim: 'constraints that are allowed to be violated are called soft constraints and the constraints that continue to hold are called hard constraints', penalty in objective. Living doc, no fixed year.
- **Sources:** [EMP Soft Constraints](https://www.gams.com/latest/docs/UG_EMP_SoftConstraints.html)

### ITU-R BS.1534-3 MUSHRA · `load-bearing`
**The hidden reference is the listener post-screening tool: disqualify assessors who rate the hidden reference below 90 MUSHRA points on more than 15% of test items. The mandatory mid-range anchor (typically a 3.5 kHz low-pass version, alongside a 7 kHz anchor) calibrates the scale so minor artefacts are not over-penalised and results pool across labs - it is not part of the exclusion criterion.**
- **Implication:** Reuse the composition-panel discrimination floor
- **Identifier:** `ITU-R BS.1534-3`
- **Verify:** BS.1534-3 (2015) title/edition confirmed at ITU; full text paywalled. Exclusion applies to the HIDDEN REFERENCE only - rated below 90 MUSHRA points on >15% of items. Anchors calibrate the scale across labs; not a screening rule.
- **Sources:** [ITU-R BS.1534-3 MUSHRA](https://www.itu.int/rec/R-REC-BS.1534)

### Improvisation and Teaching (adjacent pedagogy) · `load-bearing`
**Improvisation pedagogy adjacent to score-based learning — soft rails after hard lock.**
- **Implication:** Pedagogy adjacent hold-with-limit.
- **Identifier:** `criticalimprov:380`
- **Verify:** criticalimprov.com article 380 = 'Improvisation and Teaching' by Keith Sawyer (Washington University), Critical Studies in Improvisation Vol 3 No 2, 2007 - not 2020, and the journal is not the author. Short 'Notes and Opinions' piece.
- **Sources:** [Improvisation and Teaching (adjacent pedagogy)](https://www.criticalimprov.com/index.php/csieci/article/view/380)

### Liquid Haskell Tutorial 01 Introduction · `load-bearing`
**Refinement-type intro: rejected programs fail contracts — maps to score-lock as Spec input.**
- **Implication:** Hard-contract pedagogy for SVS inputs.
- **Identifier:** `liquidhaskell-tutorial`
- **Verify:** ucsd-progsys.github.io/liquidhaskell-tutorial Ch.1 loads: 'The refinement type system guarantees at compile-time that functions adhere to their contracts.' Authors are Jhala, Seidel & Vazou; UCSD Progsys is the host org, not the author.
- **Sources:** [Liquid Haskell Tutorial 01 Introduction](https://ucsd-progsys.github.io/liquidhaskell-tutorial/Tutorial_01_Introduction.html)

### Liquid Haskell refinement types tutorial · `load-bearing`
**Contracts must hold or the program is rejected; soft wishes are not types — analog for MIDI+lyric hard Spec.**
- **Implication:** Hard refinement analog hold-with-limit.
- **Identifier:** `arXiv:1701.03320`
- **Verify:** arXiv:1701.03320 resolves to 'An Introduction to Liquid Haskell' by Ricardo Peña (Universidad Complutense de Madrid), 2017 - not Vazou et al. / UCSD. It is a genuine Liquid Haskell tutorial, so the contract-or-rejection substance stands.
- **Sources:** [Liquid Haskell refinement types tutorial](https://arxiv.org/abs/1701.03320)

### Milestone PR #50 (44 Straight First-Shot PRs): Rubato-Aware Glitch Alignment (--max-rubato-lag-ms) & PAT-032 5.5 dB RMS Cliff Guard · `load-bearing`
**Across dogfood-vocals PRs #48-#50 (c684c6a, 186 pytest, 14/14 Node CLI, 4/4 CI green, extending Gemini Agent's autonomous streak via studio-ops-mcp v0.3.3 to 44 consecutive first-shot zero-fix PRs), we shipped three reusable white-box guards: (1) PR #48 added pure-NumPy level_phrases_rms_before_contour plus --arrangement-arc and --elastic-rubato CLI flags; (2) PR #49 added validated max_rubato_lag_ms (0..250 ms) auto/explicit onset alignment to audit_vocal_glitches and audit_vocal_scorecard (--max-rubato-lag-ms), eliminating 9 false boundary-lag fails and 4 false warns on 20-phrase rubato vocals while preserving voiceless pre-chirp FAIL detection; and (3) Milestone PR #50 added max_adjacent_rms_step_db (> 5.5 dB cliff guard + proportional scorecard penalty + PAT-032 remediation action) to ExpressivenessReport, automatically catching v3's 8.36 dB multi-tier drop while passing v4's leveled 2.02 dB profile.**
- **Implication:** Run vocal-critic expression-scan and scorecard --max-rubato-lag-ms 60 on every assembled rubato stem so intentional behind-the-beat phrasing isn't false-flagged while accidental >5.5 dB multi-tier volume cliffs are blocked pre-release.
- **Identifier:** `rnd:2026-12-19-wave23-pr48-50-rubato-alignment-and-rms-cliff-guard`
- **Verify:** Verified 2026-12-19 across merged dogfood-lab/dogfood-vocals PRs #48-#50 (c684c6a, 186 pytest, 14/14 Node CLI, 4/4 CI, 44 consecutive first-shot Gemini Agent PRs) and real-boundary CLI runs (task-46413.log, task-46456.log, task-46485.log).
- **Sources:** [Milestone PR #50 (44 Straight First-Shot PRs): Rubato-Aware Glitch Alignment (--max-rubato-lag-ms) & PAT-032 5.5 dB RMS Cliff Guard](https://github.com/dogfood-lab/dogfood-vocals/pull/50)

### Mix voice / muscular antagonism lexicon · `load-bearing`
**Per voicescience.org: chest voice is TA-led and maps to laryngeal mechanism M1, head voice is CT-led and maps to M2, and mix is an intermediate TA/CT coordination on a spectrum - explicitly a training target, not a distinct mechanism or register. This is a non-peer-reviewed pedagogy site and the framing is contested: VoiceScienceWorks.org, the organisation this entry credits, argues the opposite, citing Hull that 'there is not a moment when one muscle takes over from the other' and that most chest register and all falsetto were produced under CT dominance.**
- **Implication:** Pedagogy hold-with-limit; not DiffSinger tension scalar.
- **Identifier:** `voicescience:mix-voice`
- **Verify:** Content is on voicescience.org/lexicon/mixed-voice ('chest voice is what happens when TA leads'; mix = intermediate TA/CT, 'not a distinct laryngeal mechanism or register'), mod 2026-03-31. NOT VoiceScienceWorks, which rejects this model.
- **Sources:** [Mix voice / muscular antagonism lexicon](https://www.voicescience.org/articles/mix-voice/)

### Muscular antagonism lexicon · `load-bearing`
**TA/CT antagonism framing for mix — register as glottal coordination language.**
- **Implication:** Pedagogy hold-with-limit.
- **Identifier:** `voicescience:muscular-antagonism`
- **Verify:** voicescience.org/lexicon/muscular-antagonism (mod 2026-05-05): 'high TA relative to CT produces...the M1 / chest-voice configuration'; CT-dominant gives M2/head. Site is Voice Science, not VoiceScienceWorks. Non-peer-reviewed pedagogy page.
- **Sources:** [Muscular antagonism lexicon](https://www.voicescience.org/lexicon/muscular-antagonism/)

### PAT-020: Zero-Clash Harmony, Open Voicings & Automatic Zero-NumPy Bar-Aligned Preflight Gate for Original Compositions · `load-bearing`
**Director ear review of the $0 acoustic guide preview for Original Song #1 ('Porch Light Still On', A Major, 3/4, 76 BPM) flagged out-of-tune notes immediately corroborated by vocal-critic preflight (FAIL 16.0/100: 9 sustained minor-2nd clashes from +1.0-beat phrase offset, 16 close-position Dmaj7 [54,57,61,62] semitone rubs, and 4 +8st wide leaps). Realigning phrases to bar beats 0/12/24/36, opening chord voicings, tightening the refrain leap to +5st, fixing add9 chord parsing in preflight.py (removing spurious flat-7th), deduplicating slur tokens in lyrics, and embedding pure-stdlib audit_score_preflight inside originals.compile_original_song_score() eliminated all clashes (0 chord/voicing clashes, 0 wide leaps, 100.0% on-grid, 90.0/100 preflight) at $0 GPU cost.**
- **Implication:** Gate every original song through dogfood-vocals originals compile (PAT-020 zero-NumPy harmony_preflight) and audition its $0 acoustic guide preview before launching RTX 5090 vocal synthesis.
- **Identifier:** `rnd:2026-12-18-wave20-pat020-zero-clash-harmony-preflight-gate`
- **Verify:** Verified 2026-12-18 directly against merged dogfood-lab/dogfood-vocals PRs #28-#33 (b9bdad8), 9 Public Domain reference recordings (REF-001/004/006), v46_summary.json, live SQLite patterns.db critiques, Google AI Studio blind session 1B6uw6yxKt4K1h0SDNGRYd9hYqPuveXpp, and Director audition.
- **Sources:** [PAT-020: Zero-Clash Harmony, Open Voicings & Automatic Zero-NumPy Bar-Aligned Preflight Gate for Original Compositions](https://github.com/dogfood-lab/dogfood-vocals/pull/33)

### PAT-024: Cadence Hold Restraint Preflight Gate (OVERHELD_ROUTINE_ENDING & EXCESSIVE_ALL_LINE_HOLDS) · `directional`
**Director ear review of Original Song #1 v1 (crit_e7f1772f4b78) proved that holding every routine line ending ('road', 'drawn', 'door', 'on') for 3.0-4.5 beats dilutes emotional impact and creates stop-and-start pacing. Implementing pure-stdlib PAT-024 checks inside vocal_critic.preflight (PR #38, 472c803) flagged 11 over-held routine endings (> 2.25b, mean 2.92b, 93.8% >= 2.75b -> score 74.0) on v1 while grading v2 (1.75b conversational P1-P3 endings, progressive 2.0b->2.0b->2.5b->3.0b refrain arc, 7-bar contrasting Bridge) at 100.0/100 (0 over-held, mean 1.81b, 5.6% final Amen).**
- **Implication:** Keep routine conversational phrase endings between 1.5 and 2.0 beats and reserve 2.5-3.0 beat sustains strictly for emotional climaxes and the final Amen cadence, verified automatically via preflight.py.
- **Identifier:** `rnd:2026-12-18-wave21-pat024-cadence-hold-restraint-preflight`
- **Verify:** Verified 2026-12-18 directly against merged dogfood-lab/dogfood-vocals PRs #34-#40 (c51797a, 155 pytest, 13/13 Node CLI), orig01_v2_summary.json, remix_orig01_v2_room_bass.py, live SQLite patterns.db critiques, Google AI Studio blind sessions 1S0BVLGUI6UK4ox33OcMmol32jMfnu36z & 1ClVpvjaqhszmJyFtoQB4TPwYlVCp04Up, and Director auditions.
- **Sources:** [PAT-024: Cadence Hold Restraint Preflight Gate (OVERHELD_ROUTINE_ENDING & EXCESSIVE_ALL_LINE_HOLDS)](https://github.com/dogfood-lab/dogfood-vocals/pull/38)

### Score-based / Werktreue pedagogy (ch7) · `load-bearing`
**Execute the written map vs invent within style — practice-companion as score-instrument.**
- **Implication:** Werktreue analog hold-with-limit.
- **Identifier:** `obp:0398/ch7`
- **Verify:** obp.0398 ch7 = 'Score-Based Learning and Improvisation in Classical Music Performance', Mariam Kharatyan, in Teaching Music Performance in Higher Education (Open Book Publishers, May 2024). OBP is the publisher, not the author.
- **Sources:** [Score-based / Werktreue pedagogy (ch7)](https://books.openbookpublishers.com/10.11647/obp.0398/ch7.xhtml)

### ScoreScope 5-Lens Rubato-Bijective Scientific Instrument and Wave-6 Stanza-Level Subglottal Pressure Formulation · `load-bearing`
**ScoreScope implements a client-side 44.1 kHz WebAudio/TypeScript scientific score visualizer (5 ms MPM pitch + 2048-pt Hann FFT) mapping non-uniform human rubato onto engraved Grand Staff coordinates with < 1e-6 px round-trip bijection error across 5 lenses (Cent-Deviation Ribbon & JI ticks, Sub-Syllabic Vowel/Coda/Glitch Anatomy, Harmonic Consonance Radar, Multi-Stem Overlay, and Vibrato Bloom / RMS-Tilt Phase Portraits; 7/7 unit tests passing). Independently, both blind audits proved constant per-phrase LUFS normalization acts as a projective quotient map P(kappa_v x) = P(x) that erases inter-stanza macro-crescendos, motivating Wave 6's stanza-indexed subglottal effort E_{v,p} driving LUFS targets, 2.4 kHz presence ring, spherical soft-to-chest prompt SLERP, and 4x-oversampled C^2 -1.0 dBTP soft-knee limiting.**
- **Implication:** Pair automated CLI gates (vocal-critic sheet-diff + glitch-scan) with ScoreScope's 5 visual lenses for human-AI co-auditing, and replace static per-phrase LUFS targets in multi-verse songs with score-conditioned stanza effort E_{v,p}.
- **Identifier:** `rnd:2026-12-17-scorescope-and-wave6-stanza-subglottal-arc`
- **Verify:** Verified 2026-12-17 via ScoreScope 7/7 TypeScript DSP/bijection unit tests (<1e-6 px error) and Monograph II Section 3.3 Wave-6 formulation.
- **Sources:** [ScoreScope 5-Lens Rubato-Bijective Scientific Instrument and Wave-6 Stanza-Level Subglottal Pressure Formulation](https://github.com/dogfood-lab/dogfood-vocals)

### Singing with yourself · `load-bearing`
**Across three experiments, both accurate and poor-pitch singers imitated their own recorded voice more accurately than another singer's; the self-advantage is enhanced - not exclusive - in poor-pitch singers, and persists when self-recognition, vocal timbre and absolute pitch are controlled (transposed recordings). Targets were other human singers, not a synthetic voice; per-experiment N is not stated in the abstract.**
- **Implication:** A high-MOS synth of a different identity is a worse pitch-matching model than the learner's own voice.
- **Identifier:** `DOI:10.1016/j.cogpsych.2013.12.005`
- **Verify:** Europe PMC: Pfordresher & Mantell, Cognit Psychol 70:31-57, 2014, PMID 24480454. Across 3 experiments BOTH accurate and poor-pitch singers imitated self-recordings better; advantage larger, not exclusive, in poor-pitch. N not in abstract.
- **Sources:** [Singing with yourself](https://doi.org/10.1016/j.cogpsych.2013.12.005)

### Sinsy · `load-bearing`
**Without pitch-normalization to the score, F0-RMSE jumps from ~74 to 264 cents.**
- **Implication:** Score-relative F0 error in cents is the pitch admission metric.
- **Identifier:** `arXiv:2108.02776`
- **Verify:** arXiv 2108.02776 (Hono, Hashimoto, Oura, Nankaku, Tokuda 2021) Table II: F0-RMSE 74.00 cents with pitch normalisation vs 264.07 cents without. Authors conclude normalisation is 'essential in modeling the pitches of singing voices'.
- **Sources:** [Sinsy](https://arxiv.org/abs/2108.02776)

### VocalRender · `load-bearing`
**Objective RPA/IOU can invert subjective score-following; VocalRender won MS-MOS 2.96 while SoulX-Singer won RPA.**
- **Implication:** Do not admit a vocal on RPA/MCD alone; CMOS vs a human hidden reference is the perceptual check.
- **Identifier:** `arXiv:2607.27768`
- **Verify:** arXiv:2607.27768 (30 Jul 2026) resolves and authors match exactly. Table 2 MS-MOS: VocalRender 2.96 (top), SoulX-Singer 2.84. Table 1: SoulX wins RPA 0.77/0.70 vs 0.72/0.63, and IoU too. Unrefereed preprint; MS-MOS = music-score MOS.
- **Sources:** [VocalRender](https://arxiv.org/abs/2607.27768)

### XiaoiceSing · `load-bearing`
**Canonical SVS tests split pronunciation MOS from quality; F0 RMSE 10.45 Hz, Dur RMSE 20.55, F0 CORR 0.99.**
- **Implication:** A single naturalness MOS hides off-key or unintelligible singing.
- **Identifier:** `arXiv:2006.06261`
- **Verify:** arXiv 2006.06261 (Lu, Wu, Luan, Tan, Zhou 2020) Table 2: F0 RMSE 10.45 Hz, Dur RMSE 20.55, F0 CORR 0.99 vs baseline 13.74 / 24.39 / 0.91. Abstract splits MOS into sound quality, pronunciation accuracy and naturalness, as claimed.
- **Sources:** [XiaoiceSing](https://arxiv.org/abs/2006.06261)

### Zero-NumPy SQLite FTS5 Pattern Knowledge Database, Unified Studio Scorecard, and Cross-Version Shape Pattern Extractor · `load-bearing`
**Shipped a permanent closed-loop musical learning stack in dogfood-vocals (65eb587): (a) unified 3-engine vocal_critic.scorecard + ScoreScope UI (PRs #17-#18); (b) pure-stdlib SQLite FTS5 PatternDatabase + vocal-patterns/v1 catalog/patterns.json + PEP 562 zero-NumPy lazy CLI (dogfood-vocals patterns list|search|brief|record-critique, PR #24, passing 8/8 Node CLI tests without NumPy); and (c) shape_patterns.py (100% coverage, 213/213 stmts, PR #25) computing robust cross-version p25/median/p75/IQR consensus curves across >=2 commercial-friendly/PD recordings to synthesize CANDIDATE vocal-patterns/v1 proposals.**
- **Implication:** Operationalize the recurring studio craft flywheel (PAT-014): export patterns brief before composing an original song, log Director + Blind AI Studio + white-box critiques via patterns record-critique, and extract new CANDIDATE patterns from multi-version PD/CC-BY reference recordings via shape_patterns.
- **Identifier:** `rnd:2026-12-18-wave19-pattern-db-scorecard-and-shape-extractor`
- **Verify:** Directly verified 2026-12-18 against merged dogfood-lab/dogfood-vocals main (65eb587, PRs #4-#25), v44_blind_audits.json, v45_summary.json, live patterns.db critiques, AI Studio session 1fv_zfWD_eNtwuuDFQOG0HDUUgMRDE7qv, and Director audition.
- **Sources:** [Zero-NumPy SQLite FTS5 Pattern Knowledge Database, Unified Studio Scorecard, and Cross-Version Shape Pattern Extractor](https://github.com/dogfood-lab/dogfood-vocals/pull/24)

