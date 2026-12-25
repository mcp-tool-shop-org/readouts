# Musical vs speech prosody
_Duration, F0, and prosody differences that break speech-TTS copied onto lyrics_ · wave 27 · 2026-12-19 · [‹ catalog index](README.md)

15 findings · 14 verified (abstract-supported accept).

| Finding | Authors · year | Claim | ✓ |
|---------|----------------|-------|---|
| 5-Singer Human Ballad Study (Danny Boy): 1.003 s Mean Word Duration, 1.344x Content-to-Function Rubato & 2.041x Cadence Deceleration | Neon XHigh, Carbon, Director (5-Singer Commercial-Safe Danny Boy Reference Study) · 2026 | Profiling five distinct commercial-safe human solo vocalists singing Danny Boy (Londonderry Air) — 1917 Ernestine Schumann-Heink, 1918 Merle Alcock, 1921 Emmet O'Toole, 1922 Barbara Maurel (Public Domain), and modern Tom Evans (CC BY-SA 3.0) across 581 sung words via dogfood-vocals contour profiling and CPU faster-whisper word timestamps — yielded tight cross-singer empirical ballad invariants: 5/5 singers exceeded 0.75 s mean word duration (median 1.003 s, range 0.776-1.223 s) and stayed <= 1.088 words/sec (median 0.788 wps), stretched emotional content words 1.344x longer than weak grammatical function words (range 1.108-1.596x), decelerated 2.041x at phrase endings, stretched interior focal words 2.128x over phrase median, breathed across 1.00 s inter-phrase pockets, achieved 10.12 dB macro swell, and tapered final-stanza vibrato straight (0.0c). Pure-stdlib apply_intra_phrase_elastic_rubato(anchor_stretch=1.18, function_compress=0.86) (1.372x ratio, exact 0.000 ms chord barline drift) shipped in PR #47. | ✓ |
| English Stress-to-Meter Alignment, Syllable Weight Duration Floors, and Syncopation Anticipation | Palmer, Kelly; Temperley; Ryan · 2022 | Palmer & Kelly (J. Memory & Language 1992, DOI:10.1016/0749-596x(92)90027-u), Temperley (Popular Music 1999, DOI:10.1017/S0261143000008710; Annual Review of Linguistics 2022, DOI:10.1146/annurev-linguistics-031220-121126), and Ryan (English Language and Linguistics 2022, DOI:10.1017/s1360674322000156) establish that English vocal music aligns lexically stressed and heavy syllables with strong metrical positions, treats eighth-note anticipations tied across strong beats as salient syncopated alignments, and preserves natural syllable-weight duration ratios. | ✓ |
| ExpressiveSinger | Dai, Liu, Valle & Gururani · 2024 | High MOS still lacks musicality without explicit performance control of onset deviations, F0 curves, and amplitude envelopes from score+style. | ✓ |
| Generative Score-Conditioned SVS Bebop/Scat Falsification (PAT-039), Crooner Monotony Ceiling (PAT-046) & Arrangement Breathing Room (PAT-044) | Director, Neon XHigh, Gemini 4 Carbon (dogfood-lab/dogfood-vocals PR #57 / v0.3.0) · 2026 | Even at 0.0% Whisper WER ('doo-dah, doo-bop, shoo-dah.'), 1.000 staccato pocket ratio, and 5.6c cadence hold MAE, both Director producer audition (crit_339be27283f2: Not a PASS — 'It's too much without room to breathe, the skatting and bee bop don't really hit properly. Also the voice or the emotion is too monotone for the expressive emotes') and blind Gemini 4 Carbon audits (Swing & Scat Groove 5/10) falsified score-conditioned flow-matching SVS for bebop/scat vocables (PAT-039 flipped to FALSIFIED in catalog/patterns.json), demonstrating that placid sustained crooner conditioning hits an emotional monotony ceiling on high-emote blues/jazz (PAT-046) while continuous Bar-1-to-end 4-to-the-bar comping plus gap fills suffocates vocal phrasing without breathing room (PAT-044). | ✓ |
| Melodic Arch Contour, Stepwise Motion Economy, and Tessitura-Driven Post-Skip Reversal | Huron; von Hippel, Huron · 2000 | Huron (Computing in Musicology 10:3-23, 1996) documents the dominance of convex/descending melodic arches in Western vocal phrases, and von Hippel & Huron (Music Perception 2000, DOI:10.2307/40285901) show that melodic skips predominantly reverse direction afterward due to tessitura regression toward a comfortable vocal median. | ✓ |
| NHSS: A Speech and Singing Parallel Database | Sharma, Gao, Vijayan, Tian & Li · 2021 | Sung English vowels average 830.5 ms vs 148.0 ms spoken (~5.6×); sung F0 histograms show discrete note peaks speech lacks. | ✓ |
| NNSVS | Yamamoto, Yoneyama & Toda · 2022 | Joint DNNs overweight spectrum vs F0; DiffSinger retrain produced discontinuous F0 and unstable vibrato. | ✓ |
| PAT-038 & PAT-039: 1.61x-1.71x Swing Bounce & 85%-94% Staccato Pocket Release Separate Human Scat/A Cappella From TTS Speech Patter | Neon XHigh, Carbon, Director (Wave 24 6-Recording Public-Domain A Cappella & 1924 Scat Shape Study) · 2026 | Profiling three 100% unaccompanied Public-Domain a cappella ensembles singing Good News, the Chariot's Coming! (1914 Tuskegee Institute Singers, 1916 Fisk University Jubilee Quartet, 1921 The Southern Four; 513.2 s) alongside three 1924 Public-Domain jazz/scat recordings (Cliff Edwards 'Ukulele Ike' It Had to Be You improvised scat chorus & Fascinating Rhythm effer-scat solo, plus Marion Harris It Had to Be You; 615.8 s) revealed why rapid human scat/a cappella (2.49-3.20 Hz onset rate, 0.26-0.34 s words — 3x faster than Danny Boy's 1.003 s) sounds musical rather than like rushed TTS patter (PAT-031): (1) consecutive inter-onset intervals alternate long-short at a 1.614x median swing bounce in syncopated spiritual a cappella (1.542-1.871x) and a tightly locked 1.714x triplet swing bounce across all three 1924 jazz/scat tracks (1.655-1.727x); and (2) 84.9% of a cappella bounces (84.3%-90.7%) and 91.6%-94.0% of Cliff Edwards scat bounces drop >= 4.5 dB into a clean staccato release pocket before the next attack, with scat adding a +4.14..4.37 dB percussive consonant crest (+1.0..1.3 dB above Marion Harris's 3.11 dB torch vocal). | ✓ |
| Singing F0 Micro-Dynamics (Overshoot, Preparation, Fine Fluctuation) and Obstruent Onset F0 Perturbation | Saitou, Unoki, Akagi; Hanson · 2009 | Saitou, Unoki & Akagi (Speech Communication 2005, DOI:10.1016/j.specom.2005.01.010) model natural sung F0 via note-transition overshoot, preparation, vibrato, and fine fluctuation; Hanson (JASA 2009, DOI:10.1121/1.3021306) quantifies systematic F0 elevation at vowel onset after voiceless obstruents relative to voiced obstruents in English. | ✓ |
| Sinsy | Hono, Hashimoto, Oura, Nankaku & Tokuda · 2021 | Time-lag model: consonants start before notated onset; vowel onset tracks the beat; without pitch-norm F0-RMSE jumps ~74 to 264 cents. | ✓ |
| TechSinger | Guo et al. · 2025 | L1/FFT F0 cannot capture technique-dependent contours; a pitch predictor conditioned on notes+lyrics+technique beats DiffSinger/VISinger 2 on FFE. | ✓ |
| UniVoice | Zheng, Xue, Ren, Ding, Liu & Chen · 2026 | Naïve shared melody conditioning causes gradient conflict (speech PER 12.31%/singing 23.45% vs 5.26%/16.22% with factorization). | ✓ |
| VocalMelodyComposer v2: Bimodal Jazz-Soul Phrasing, Meyer-Huron Chorus Hooks, and Gospel-Jazz Turnaround Harmony | Local RTX 5090 Empirical Study + Gemini 4 Carbon (Practice Run 10B) · 2026 | Replacing square 0.38-0.72 s Viterbi note grids (dur CV=0.28) with VocalMelodyComposer v2 bimodal phrasing (0.250-0.325 s swung pickups launching into 1.000-1.850 s anchors, dur CV=0.634, 7.4x ratio, 15-st span), signature +7/+8 st Meyer-Huron Chorus leaps, full-octave Verse-to-Chorus register bloom, upgraded Gospel-Jazz harmony (V7#5b9 half-cadences, Bar 8 Dorian IV13 guide-tone lift, bVImaj9 Chorus lift), and sustained-only note_type=3 melismas (0.50-0.65 s) beat our 3-for-3 v1 Champion blind in Practice Run 10B (celeste_10b_v2_pure_fm9 WINNER: MixPQ 8.028, MixCE 7.634, PQ Cohesion Delta +1.201, NARPA 90.0%, r=0.965, std=38.6c). | ✓ |
| XiaoiceSing | Lu, Wu, Luan, Tan & Zhou · 2020 | Residual log-F0 around MIDI notes won 97.3% A/B vs independent LSTM F0 (RMSE 10.45 vs 13.74 Hz). | ✓ |
| VISinger | Zhang, Cong, Xue, Xie, Zhu & Bi · 2022 | Oracle VITS with speech-style duration is off-key and unintelligible on singing; VISinger uses frame-level prior + phoneme-to-note duration ratio. | · |

## Detail

### 5-Singer Human Ballad Study (Danny Boy): 1.003 s Mean Word Duration, 1.344x Content-to-Function Rubato & 2.041x Cadence Deceleration · `load-bearing`
**Profiling five distinct commercial-safe human solo vocalists singing Danny Boy (Londonderry Air) — 1917 Ernestine Schumann-Heink, 1918 Merle Alcock, 1921 Emmet O'Toole, 1922 Barbara Maurel (Public Domain), and modern Tom Evans (CC BY-SA 3.0) across 581 sung words via dogfood-vocals contour profiling and CPU faster-whisper word timestamps — yielded tight cross-singer empirical ballad invariants: 5/5 singers exceeded 0.75 s mean word duration (median 1.003 s, range 0.776-1.223 s) and stayed <= 1.088 words/sec (median 0.788 wps), stretched emotional content words 1.344x longer than weak grammatical function words (range 1.108-1.596x), decelerated 2.041x at phrase endings, stretched interior focal words 2.128x over phrase median, breathed across 1.00 s inter-phrase pockets, achieved 10.12 dB macro swell, and tapered final-stanza vibrato straight (0.0c). Pure-stdlib apply_intra_phrase_elastic_rubato(anchor_stretch=1.18, function_compress=0.86) (1.372x ratio, exact 0.000 ms chord barline drift) shipped in PR #47.**
- **Implication:** Replace uniform constant phrase-start shifts with zero-drift intra-phrase elastic syllable weighting (~1.35x content-to-function duration ratio) and gate ballad prompts to >= 0.75 s/word (<= 1.35 wps).
- **Identifier:** `rnd:2026-12-19-wave22-danny-boy-5singer-elastic-rubato-study`
- **Verify:** Verified 2026-12-19 directly on Robot rig via run_danny_boy_ballad_study.py across 5 PD/CC-BY-SA human recordings (581 words: 1.003 s median, 0.788 wps, 1.344x content/function, 2.041x decel, 1.00 s breath gap, 10.12 dB swell) and merged PR #47 (b0a5a80, 174 pytest).
- **Sources:** [5-Singer Human Ballad Study (Danny Boy): 1.003 s Mean Word Duration, 1.344x Content-to-Function Rubato & 2.041x Cadence Deceleration](https://github.com/dogfood-lab/dogfood-vocals/pull/47)

### English Stress-to-Meter Alignment, Syllable Weight Duration Floors, and Syncopation Anticipation · `load-bearing`
**Palmer & Kelly (J. Memory & Language 1992, DOI:10.1016/0749-596x(92)90027-u), Temperley (Popular Music 1999, DOI:10.1017/S0261143000008710; Annual Review of Linguistics 2022, DOI:10.1146/annurev-linguistics-031220-121126), and Ryan (English Language and Linguistics 2022, DOI:10.1017/s1360674322000156) establish that English vocal music aligns lexically stressed and heavy syllables with strong metrical positions, treats eighth-note anticipations tied across strong beats as salient syncopated alignments, and preserves natural syllable-weight duration ratios.**
- **Implication:** Explains why Celeste sounded markedly better at 0.75x speed: invariant consonant onset clusters starve vowels when note durations drop below ~190 ms. Enforce CMUdict stress-to-beat salience, intra-word stressed/unstressed duration ratio >= 1.35, a >= 105-110 ms vowel-nucleus floor above consonant duration, and a <= 3.3 syl/s local rate cap.
- **Identifier:** `DOI:10.1017/s1360674322000156`
- **Verify:** Retrieval-oracle verified 2026-12-15 against primary upstream record (DOI:10.1017/s1360674322000156); see waves/wave-16-natural-english-svs-melody-and-gates/verification.md.
- **Sources:** [English Stress-to-Meter Alignment, Syllable Weight Duration Floors, and Syncopation Anticipation](https://doi.org/10.1017/s1360674322000156)

### ExpressiveSinger · `load-bearing`
**High MOS still lacks musicality without explicit performance control of onset deviations, F0 curves, and amplitude envelopes from score+style.**
- **Implication:** MIDI is the skeleton; performance is predicted around it.
- **Identifier:** `DOI:10.1145/3664647.3681642`
- **Verify:** Crossref on 10.1145/3664647.3681642: Dai, Liu, Valle, Gururani; ACM MM 2024, pp.3229-3238. Paper generates performance control signals - phoneme timing, F0 curves, amplitude envelopes - against a stated musicality gap at high audio quality.
- **Sources:** [ExpressiveSinger](https://doi.org/10.1145/3664647.3681642)

### Generative Score-Conditioned SVS Bebop/Scat Falsification (PAT-039), Crooner Monotony Ceiling (PAT-046) & Arrangement Breathing Room (PAT-044) · `load-bearing`
**Even at 0.0% Whisper WER ('doo-dah, doo-bop, shoo-dah.'), 1.000 staccato pocket ratio, and 5.6c cadence hold MAE, both Director producer audition (crit_339be27283f2: Not a PASS — 'It's too much without room to breathe, the skatting and bee bop don't really hit properly. Also the voice or the emotion is too monotone for the expressive emotes') and blind Gemini 4 Carbon audits (Swing & Scat Groove 5/10) falsified score-conditioned flow-matching SVS for bebop/scat vocables (PAT-039 flipped to FALSIFIED in catalog/patterns.json), demonstrating that placid sustained crooner conditioning hits an emotional monotony ceiling on high-emote blues/jazz (PAT-046) while continuous Bar-1-to-end 4-to-the-bar comping plus gap fills suffocates vocal phrasing without breathing room (PAT-044).**
- **Implication:** Hold generative bebop/scat vocal synthesis until articulation/timbre-conditioned scat transfer is solved, reserve placid sustained crooner prompts for intimate lyric ballads, and always preserve sparse acoustic breathing windows (PAT-015/PAT-033/PAT-044).
- **Identifier:** `rnd:2026-12-19-wave27-bebop-scat-falsification-and-breathing-room`
- **Verify:** Verified 2026-12-19 via Director critique crit_339be27283f2 in patterns.db (70 patterns, 27 critiques across 13 songs), blind Gemini 4 Carbon sessions 1xeZrebZLR4jRQYk0YAztybLCwphreodE & 1En-CZXsY0BD_QzmfCK6OKS10AoCkNFlk (Swing & Scat Groove 5/10), and merged dogfood-vocals#57 (7746eb1, v0.3.0: PAT-039 flipped to FALSIFIED, PAT-044 & PAT-046 codified).
- **Sources:** [Generative Score-Conditioned SVS Bebop/Scat Falsification (PAT-039), Crooner Monotony Ceiling (PAT-046) & Arrangement Breathing Room (PAT-044)](https://github.com/dogfood-lab/dogfood-vocals/pull/57)

### Melodic Arch Contour, Stepwise Motion Economy, and Tessitura-Driven Post-Skip Reversal · `load-bearing`
**Huron (Computing in Musicology 10:3-23, 1996) documents the dominance of convex/descending melodic arches in Western vocal phrases, and von Hippel & Huron (Music Perception 2000, DOI:10.2307/40285901) show that melodic skips predominantly reverse direction afterward due to tessitura regression toward a comfortable vocal median.**
- **Implication:** Provides exact quantitative targets for a deterministic Viterbi vocal-melody composer: A-A'-B-A'' motif economy, 65-78% stepwise intervals (<= 2 st), mandatory stepwise reversal after leaps >= 4 st, and convex phrase arches peaking near 60% phrase duration.
- **Identifier:** `DOI:10.2307/40285901`
- **Verify:** Retrieval-oracle verified 2026-12-15 against primary upstream record (DOI:10.2307/40285901); see waves/wave-16-natural-english-svs-melody-and-gates/verification.md.
- **Sources:** [Melodic Arch Contour, Stepwise Motion Economy, and Tessitura-Driven Post-Skip Reversal](https://doi.org/10.2307/40285901)

### NHSS: A Speech and Singing Parallel Database · `load-bearing`
**Sung English vowels average 830.5 ms vs 148.0 ms spoken (~5.6×); sung F0 histograms show discrete note peaks speech lacks.**
- **Implication:** Speech-TTS duration/F0 cannot be copied onto lyrics.
- **Identifier:** `arXiv:2012.00337`
- **Verify:** ar5iv arXiv:2012.00337 Table 10: sung vowels 830.5 ms vs spoken 148.0 ms. Sung F0 histograms show prominent peaks where speech is relatively flat. arXiv v1 is Dec 2020; 2021 is the Speech Communication version, so the year stands.
- **Sources:** [NHSS: A Speech and Singing Parallel Database](https://arxiv.org/abs/2012.00337)

### NNSVS · `load-bearing`
**Joint DNNs overweight spectrum vs F0; DiffSinger retrain produced discontinuous F0 and unstable vibrato.**
- **Implication:** Keep F0 as its own residual stream.
- **Identifier:** `arXiv:2210.15987`
- **Verify:** ar5iv arXiv:2210.15987 Sec 3.3.2: a DNN tends to prioritize higher dimensional spectral features over F0. Sec 4.3, on the retrained DiffSinger: discontinuous F0 and unstable vibrato. Verbatim match to the claim.
- **Sources:** [NNSVS](https://arxiv.org/abs/2210.15987)

### PAT-038 & PAT-039: 1.61x-1.71x Swing Bounce & 85%-94% Staccato Pocket Release Separate Human Scat/A Cappella From TTS Speech Patter · `load-bearing`
**Profiling three 100% unaccompanied Public-Domain a cappella ensembles singing Good News, the Chariot's Coming! (1914 Tuskegee Institute Singers, 1916 Fisk University Jubilee Quartet, 1921 The Southern Four; 513.2 s) alongside three 1924 Public-Domain jazz/scat recordings (Cliff Edwards 'Ukulele Ike' It Had to Be You improvised scat chorus & Fascinating Rhythm effer-scat solo, plus Marion Harris It Had to Be You; 615.8 s) revealed why rapid human scat/a cappella (2.49-3.20 Hz onset rate, 0.26-0.34 s words — 3x faster than Danny Boy's 1.003 s) sounds musical rather than like rushed TTS patter (PAT-031): (1) consecutive inter-onset intervals alternate long-short at a 1.614x median swing bounce in syncopated spiritual a cappella (1.542-1.871x) and a tightly locked 1.714x triplet swing bounce across all three 1924 jazz/scat tracks (1.655-1.727x); and (2) 84.9% of a cappella bounces (84.3%-90.7%) and 91.6%-94.0% of Cliff Edwards scat bounces drop >= 4.5 dB into a clean staccato release pocket before the next attack, with scat adding a +4.14..4.37 dB percussive consonant crest (+1.0..1.3 dB above Marion Harris's 3.11 dB torch vocal).**
- **Implication:** Condition rapid upbeat a cappella and scat vocals (> 2.0 syllables/sec) with 1.58x-1.75x swing IOI asymmetry, +3.5..4.5 dB consonant attack crests, and >= 4.5 dB inter-syllable staccato release pockets across >= 85% of bounces.
- **Identifier:** `rnd:2026-12-19-wave24-pat038-039-swing-bounce-and-staccato-pocket`
- **Verify:** Verified 2026-12-19 directly across 6 Public-Domain archival recordings (1914 Tuskegee, 1916 Fisk Jubilee, 1921 Southern Four, 1924 Cliff Edwards x2, 1924 Marion Harris; acapella_scat_study_summary.json, task-46635.log) and merged PR #52 (c27ae80, 192 pytest).
- **Sources:** [PAT-038 & PAT-039: 1.61x-1.71x Swing Bounce & 85%-94% Staccato Pocket Release Separate Human Scat/A Cappella From TTS Speech Patter](https://github.com/dogfood-lab/dogfood-vocals/pull/52)

### Singing F0 Micro-Dynamics (Overshoot, Preparation, Fine Fluctuation) and Obstruent Onset F0 Perturbation · `load-bearing`
**Saitou, Unoki & Akagi (Speech Communication 2005, DOI:10.1016/j.specom.2005.01.010) model natural sung F0 via note-transition overshoot, preparation, vibrato, and fine fluctuation; Hanson (JASA 2009, DOI:10.1121/1.3021306) quantifies systematic F0 elevation at vowel onset after voiceless obstruents relative to voiced obstruents in English.**
- **Implication:** Human singing is never a flat piecewise-constant MIDI staircase. Pitch-accuracy gates must trim ~70 ms note onsets and ~50 ms releases when measuring RPA, and flag suspiciously rigid (>98.5% RPA or <8 cent sustained std) renders as robotic.
- **Identifier:** `DOI:10.1016/j.specom.2005.01.010`
- **Verify:** Retrieval-oracle verified 2026-12-15 against primary upstream record (DOI:10.1016/j.specom.2005.01.010); see waves/wave-16-natural-english-svs-melody-and-gates/verification.md.
- **Sources:** [Singing F0 Micro-Dynamics (Overshoot, Preparation, Fine Fluctuation) and Obstruent Onset F0 Perturbation](https://doi.org/10.1016/j.specom.2005.01.010)

### Sinsy · `load-bearing`
**Time-lag model: consonants start before notated onset; vowel onset tracks the beat; without pitch-norm F0-RMSE jumps ~74 to 264 cents.**
- **Implication:** Anticipatory coarticulation is a time-lag around the score, not ToBI.
- **Identifier:** `arXiv:2108.02776`
- **Verify:** ar5iv arXiv:2108.02776 Table II: F0-RMSE 74.00 cents vs 264.07 without pitch normalisation. Text: humans begin consonants earlier than the note onset, and vowel onset timing is closest to the note timing in the score.
- **Sources:** [Sinsy](https://arxiv.org/abs/2108.02776)

### TechSinger · `load-bearing`
**L1/FFT F0 cannot capture technique-dependent contours; a pitch predictor conditioned on notes+lyrics+technique beats DiffSinger/VISinger 2 on FFE.**
- **Implication:** Speech variance-adaptor F0 is the wrong family.
- **Identifier:** `arXiv:2502.12572`
- **Verify:** arXiv:2502.12572 HTML: L1-only F0 makes the technique-to-F0 mapping hard; FFE 0.245 beats DiffSinger 0.255 and VISinger2 0.296; FMPP conditions on score+technique+phoneme. Note the contrast is L1 vs flow matching, not FFT.
- **Sources:** [TechSinger](https://arxiv.org/abs/2502.12572)

### UniVoice · `load-bearing`
**Naïve shared melody conditioning causes gradient conflict (speech PER 12.31%/singing 23.45% vs 5.26%/16.22% with factorization).**
- **Implication:** Do not reuse speech-TTS prosody as singing melody.
- **Identifier:** `arXiv:2606.05852`
- **Verify:** arXiv:2606.05852 resolves (Zheng, Xue, Ren, Ding, Liu, Chen; 4 Jun 2026). Table 2 ablation without factorized conditioning: speech PER 12.31%, singing 23.45%, against 5.26%/16.22% for the full model; negative gradient correlation argued.
- **Sources:** [UniVoice](https://arxiv.org/abs/2606.05852)

### VocalMelodyComposer v2: Bimodal Jazz-Soul Phrasing, Meyer-Huron Chorus Hooks, and Gospel-Jazz Turnaround Harmony · `load-bearing`
**Replacing square 0.38-0.72 s Viterbi note grids (dur CV=0.28) with VocalMelodyComposer v2 bimodal phrasing (0.250-0.325 s swung pickups launching into 1.000-1.850 s anchors, dur CV=0.634, 7.4x ratio, 15-st span), signature +7/+8 st Meyer-Huron Chorus leaps, full-octave Verse-to-Chorus register bloom, upgraded Gospel-Jazz harmony (V7#5b9 half-cadences, Bar 8 Dorian IV13 guide-tone lift, bVImaj9 Chorus lift), and sustained-only note_type=3 melismas (0.50-0.65 s) beat our 3-for-3 v1 Champion blind in Practice Run 10B (celeste_10b_v2_pure_fm9 WINNER: MixPQ 8.028, MixCE 7.634, PQ Cohesion Delta +1.201, NARPA 90.0%, r=0.965, std=38.6c).**
- **Implication:** Enforce VocalMelodyComposer v2 constraints (dur CV >= 0.52, max/min >= 4.5, mandatory +7/+8 st Chorus hook leap, full-octave Verse-Chorus bloom, sustained-only note_type=3 >= 425 ms) on all future vocal jazz/soul compositions.
- **Identifier:** `rnd:2026-12-16-vocal-melody-composer-v2`
- **Verify:** Verified 2026-12-16 against primary upstream record (rnd:2026-12-16-vocal-melody-composer-v2) and local blind RTX 5090 receipts; see waves/wave-17-sembridge-voicedesign-empirical-validation/verification.md.
- **Sources:** [VocalMelodyComposer v2: Bimodal Jazz-Soul Phrasing, Meyer-Huron Chorus Hooks, and Gospel-Jazz Turnaround Harmony](https://aistudio.google.com/prompts/1D7DIw4QbhYZSEN9rtwEMIgr5Fdqb4V-g)

### XiaoiceSing · `load-bearing`
**Residual log-F0 around MIDI notes won 97.3% A/B vs independent LSTM F0 (RMSE 10.45 vs 13.74 Hz).**
- **Implication:** F0 is a residual around the score, not a text-predicted contour.
- **Identifier:** `arXiv:2006.06261`
- **Verify:** ar5iv full text of arXiv:2006.06261: Table 2 gives F0 RMSE 10.45 vs baseline 13.74 Hz; abstract gives the 97.3% A/B rate, and the baseline is named as a separate LSTM-based F0 model. Authors and year exact.
- **Sources:** [XiaoiceSing](https://arxiv.org/abs/2006.06261)

### VISinger · `directional`
**Oracle VITS with speech-style duration is off-key and unintelligible on singing; VISinger uses frame-level prior + phoneme-to-note duration ratio.**
- **Implication:** Speech-TTS free duration fails because rhythm is score-locked.
- **Identifier:** `arXiv:2110.08813`
- **Verify:** no external verdict — not yet swept
- **Sources:** [VISinger](https://arxiv.org/abs/2110.08813)

