# Lyric-to-note alignment
_Vowel-on-beat, phoneme×MIDI×duration, melisma and onset timing_ · wave 27 · 2026-12-19 · [‹ catalog index](README.md)

32 findings · 25 verified (abstract-supported accept).

| Finding | Authors · year | Claim | ✓ |
|---------|----------------|-------|---|
| A Real-Time Lyrics Alignment System Using Chroma And Phonetic Features For Classical Vocal Performance | Park, Yong, Kwon & Nam · 2024 | Live classical lyrics alignment combining chromagram with phonetic posteriorgrams under low-latency constraint. | ✓ |
| Adapting pretrained speech model for Mandarin lyrics transcription and alignment | Wang, Leong, Lin, Su & Jang · 2023 | Whisper adapted to Mandarin singing yields lyrics alignment MAE 0.071 s on polyphonic pop. | ✓ |
| Alveolar t/d <SP> Chopping, -ing Two-Token Split Degradation & SirWillPerkins E4 Bridge Ceiling | Neon XHigh, Carbon, Blind AI Studio Gemini 4 Carbon (Original Song #1 v2 Audit) · 2026 | Blind Gemini 4 Carbon audit of Porch Light Still On v2 (crit_5f93e957e476, 5.8/10) falsified two over-broad Sprint 32 diction rules and exposed a Bridge register limit: (a) extending 130 ms <SP> micro-rests to ordinary alveolar stops (t/d before vowels) chopped the legato refrain ('porch light <SP> on') into rigid pitch-stepping and dropped the final -t on 'Heavy coat <SP> on'; (b) splitting duplicated slurred '-ing' words into 'Shake'+'ing' sounded like 'Shake-in'; and (c) pushing SirWillPerkins to E4 (MIDI 64) in the Bridge triggered metallic upper-register formant grain, whereas lower-mid chest lines (MIDI 54-61) sounded warm and organic. | ✓ |
| Coda-Safe Release Tapering, 55 ms Sibilant-to-Vowel Micro-Rests, and <=15c Sustained Cadence Pitch Gate | Neon XHigh, Carbon, Gemini Agent (dogfood-lab/dogfood-vocals PR #23 & v4.5 Forensics) · 2026 | Forensic inspection of render_v4_5_full_4verse_amazing_grace_master.py explained every matched Director + Blind AI Studio diction/pitch flaw: (a) release_fade_sec=0.220 + trim_phantom_tail() at ph['end_sec'] attenuated/sheared phrase-final coda consonants (-s in 'snares', -d in 'believed', -r in 'fear'); (b) G2P hazard respelling 'appear' -> ['uh','peer'] immediately after sibilant 'grace' with zero gap caused palatal 'grace-yuh-pear' liaison; and (c) candidate seed selection lacked a hard <=15c pitch gate on sustained cadence notes, accepting 'me' at 25.2c MAE (PAT-017, PAT-019). | ✓ |
| Contrastive Learning-Based Audio to Lyrics Alignment for Multiple Languages | Durand, Stoller & Ewert · 2023 | Contrastive cross-modal embeddings reach <0.2 s average absolute error on Jamendo — alignment-tailored alternative to CTC transcription loss. | ✓ |
| Deep-Floor (-54 dB + 260 ms) Coda Preservation and >= 130 ms SemBridge Codec-Frame Micro-Rest Threshold | Neon XHigh, Carbon, Blind AI Studio Gemini 4 Carbon (v4.6 Forensics & PR #33) · 2026 | On full 4-verse v46_sirwill_full4v_pass (179.38s, MixPQ 7.943 / CE 7.47, 15/16 phrases 0.0% WER, 8.1c CadHold MAE), fresh-session blind Gemini 4 Carbon ear audit (crit_de49a5f29f78) lifted commercial readiness from 3.4/10 to 6.2/10 and rated sustained cadence pitch CLEAN/EXCELLENT across every E4 and A3 hold, while isolating two remaining diction root causes: (a) condition_clean_phrase_clip() trimmed trailing audio at -43 dB + 80 ms and faded the final 45 ms, chopping quiet post-closure voiced stop bursts (/d/ in 'found', 'relieved', 'believed') and soft fricative tails (/z/ in 'years', 'praise'); and (b) 55 ms <SP> micro-rests fell below a single SemBridge 80 ms (12.5 Hz) codec patch and still liaised 'grace appear' into 'gray-suh-pear'. | ✓ |
| Impact of Latency on Perceptual Judgments… in VR | Waltemate et al. · 2016 | Analog: HCI simultaneity / agency thresholds; delays above ~75 ms worsen felt sync. Holds for practice-companion UX of lyric lock; limit: perceptual threshold ≠ phoneme-boundary / MFA error. | ✓ |
| MFA Troubleshooting — singing atypical style | Montreal Forced Aligner · 2024 | Official caveat: MFA is not intended to align single files that are long, noisy, or a different style such as singing — on-page only; further singing failure modes stay ·. | ✓ |
| MakeDiffSinger README — MFA for acoustic training | openvpi / MakeDiffSinger · 2024 | Dataset pipeline names acoustic-forced-alignment make dataset from scratch with MFA for acoustic model training — MFA upstream labeling, not runtime score-lock. | ✓ |
| Montreal Forced Aligner user guide | McAuliffe et al. · 2026 | Analog: speech forced alignment. MFA is documented as a CLI for forced alignment of SPEECH datasets using Kaldi, driven by a pronunciation dictionary plus a pretrained acoustic model; the validator trains 'a simple monophone model' within Kaldi. The specific 'GMM/HMM' wording appears nowhere in the current docs - it is an inference from Kaldi monophone/triphone training, so cite it as Kaldi-based rather than as documented GMM/HMM. It does not transfer cleanly to singing: see the MFA troubleshooting caveat and the NHSS 25.30 vs 103.90 ms word-boundary measurement. | ✓ |
| NHSS | Sharma et al. · 2021 | MFA word-boundary error is 25 ms on speech vs 104 ms on singing. | ✓ |
| OpenUtau DiffSingerRhythmizerPhonemizer | stakira / OpenUtau · 2024 | Lyric→phonemes; ONNX rhythmizer inputs tokens/midi/midi_dur/is_slur → ph_dur; vowels stretched so note onsets align — note grid drives phone timing. | ✓ |
| OpenUtau DiffSingerVariance predict_dur | stakira / OpenUtau · 2024 | DiffSingerVariance runs a dual linguistic-encode path. When predict_dur is true it uses word encode mode: word_div is built from the indices of vowel phones (g2p.IsVowel) and word_dur is the SUM of the phone durations inside each vowel-anchored group. When predict_dur is false it uses phoneme encode mode and feeds ph_dur directly. Correction: word_dur is derived from ph_dur, NOT from note spans - both branches start from the same PaddedPhoneDurations, so the split is word-level vs phone-level granularity for the linguistic encoder, not predicted vs editor-fixed phone timing. | ✓ |
| RFC 5905 NTPv4 | Mills et al. / IETF · 2010 | Analog: two clocks share a reference; undisciplined skew accumulates. Holds for jam startSec vs Seed Audio [start:end] as dual timelines. | ✓ |
| RMSSinger | He et al. · 2023 | Fine-grained SVS corpora force MFA then manual phoneme/note edits because one vowel may span multiple notes. | ✓ |
| RMSSinger: Realistic-Music-Score based Singing Voice Synthesis | He, Liu, Ye, Huang, Cui, Liu et al. · 2023 | Fine-grained SVS pipelines run MFA then manual phoneme/note edits because one vowel may span multiple notes; switches to word-level modeling. | ✓ |
| Segment Duration and Proportion in Mandarin Singing | Zhang & Wang · 2020 | Measured on 20 songs from the MIREX singing corpus (Mandarin). Mandarin SPEECH vowel proportion is 51.6-74.6%; duplicating that ratio in synthesis would force 2.5-5 s consonants on a 10 s sung syllable, 'which is physically unachievable'. In the sung data the extra length goes to the rime: the nucleus lengthens the most, codas follow, and onset duration rises only slightly while its proportion falls. Onset ceilings are category-specific: affricate/fricative consonant onsets max 0.28 s (max syllable 2.11 s, N=284), while approximant onsets max 0.40 s (N=793) - so '~0.28 s' is not a global onset ceiling. Also note the coda is not frozen: the paper reports the nasal coda's proportion always RISES as the syllable or rime lengthens. | ✓ |
| SongTrans | Wu et al. · 2024 | MFA labels melisma as silence, which then collides with true rests. | ✓ |
| Source Level Debugging with LLVM | LLVM Project · 2024 | Analog: source AST objects map onto instruction ranges via debug metadata. Holds for discrete lyric/score tokens ↔ audio-frame spans under score-lock; limit: no continuous-time melisma or expressive lag. | ✓ |
| Specifying Systems (TLA) | Lamport · 2002 | Analog: verification — Spec = Init ∧ □[Next]; stuttering steps are unobservable. Partial hold: expressive microtiming as stuttering around a score Spec; limit: discrete state machines, no continuous F0. | ✓ |
| Towards Context-Aware Neural Performance-Score Synchronisation | Agrawal · 2022 | Analog: Needleman–Wunsch Time Warping / DTW map performance ↔ score with warps and jumps. Holds for monotonic lyric↔timeline alignment; limit: classic NW/DTW assume structural agreement. | ✓ |
| Undate an onset far from its neighbours: an aligner date 0.7 s late silenced a sung syllable | ai-jam-sessions (mcp-tool-shop-org) · 2026 | In the Battle Hymn, the onset detector left "jah" at 0:52 undated and the aligner dated it 0.7 s late, on its own fading tail, while its neighbours sat within 0.1 s of the score; placement cut the tail and the voice gate found the syllable nearly silent (-42 dB), per the fix's commit record. undate_outliers() now marks a dated onset undated when it is more than 0.3 s (DATE_OUTLIER_S) from the median offset of up to 4 dated syllables on each side (DATE_NEIGHBOURS), and runs before and after the aligner fill. On the Battle Hymn it re-picked 3 of 40 phrases (22 of 414 syllables), and "jah" came from another take at -22 dB; on America the Beautiful it changed the pick in 2 of 20 phrases, and Amazing Grace was unchanged. The published receipt now dates "jah" at 52.11 s by onset rise. | ✓ |
| When Does a Sung Tone Start? | Sundberg & Bauer-Huppmann · 2007 | Sung tone onset is the vowel: accompanists most commonly synchronised their piano attacks with the singers' vowel onsets. Measured on commercial CD recordings of art songs performed by international vocal artists with piano. Lead and lag do occur, apparently for expressive purposes, and vary greatly by song - smallest at fast tempo, longest at slow tempo. UNVERIFIED: the specific '-100 to +300 ms' consonant-to-beat range is not in the abstract and the full text could not be retrieved (paywalled); do not quote that number without the paper in hand. | ✓ |
| When are initial consonants articulated in choral performance? | Hauck · 2020 | Analog: music pedagogy - initial consonants are nearly always anticipated (articulated ahead of the beat to which they are assigned), with the amount of anticipation shaped by the consonant's 'lengthenability' and by its surroundings; exceptions noted for the plosive [kh] and occasionally the second consonant of a cluster. Measured on six recordings of Bach BWV 227/5 and four of Schubert's An die Sonne (German choral repertoire). The paper does not measure vowel-on-beat placement - that finding belongs to Sundberg & Bauer-Huppmann 2007, not to Hauck. | ✓ |
| Whole-Word GTSinger note_type=3 Slur Binding Eliminates Hyphenated BPE Sub-Word G2P Corruption | Neon XHigh, Carbon (Dogfood-Lab Vocal Monograph II) · 2026 | Splitting multi-syllable or melismatic English lyrics into hyphenated sub-word tokens (e.g. 'How pre-cious') caused SemBridge's BPE text tokenizer to mis-phonemize 'pre' + 'cious' as 'preach-ees' at 1:06 (caught blind by AI Studio). Binding intact orthographic words across multi-note slurs via GTSinger continuation tokens ('precious' note_type=2 + 'precious' note_type=3) with pre-beat consonant P-center synchronization achieved 0.0% Whisper large-v3 WER across 20/20 random seeds on Verse 2 Phrase 3 and 0.0% WER across all 16 phrases of the 4-verse master. | ✓ |
| CTC forced alignment API tutorial | Zhang & Hira / torchaudio · docs | Analog: modern CTC FA from frame emissions → token/word spans via `forced_align` + merge; blank treatment for duration is ambiguous/peaky. Holds as CTC-FA sibling to Stoller. Limit: speech FA on Wav2Vec2 emissions; not score-conditioned MIDI lock. | · |
| Connectionist Temporal Classification | Graves, Fernández, Gomez & Schmidhuber · 2006 | Analog: CTC labels unsegmented sequences by summing blank/repeat paths (many-to-one, U≤T); no pre-segmentation. Holds for naming the CTC lyrics-to-audio family (Stoller ACCEPT). Limit: CTC transcript paths ≠ lyrics-to-MIDI note grid / vowel-on-beat score-lock. | · |
| End-to-end Lyrics Alignment | Stoller, Durand & Ewert · 2019 | CTC lyrics-to-audio alignment (~0.35 s mean word error) is not lyrics-to-MIDI. | · |
| How Does This Thing Work? (aeneas TTS+DTW) | Pettarin / readbeyond · docs | Analog: FA via TTS synth + Sakoe-Chiba DTW on MFCC → text↔audio sync map. Holds when structures match (monotonic sync). Limit: ebook/caption speech FA; no MIDI note hard constraint; melisma/repeats break clean transfer. | · |
| Kaldi: HMM topology and alignments | Kaldi Project · docs | Analog: Viterbi forced path yields per-frame transition-ids given transcript (MFA substrate). Holds for naming HMM-FA mechanism under MFA/Gentle. Limit: speech GMM/HMM phone paths; sung duration/melisma not in the topology. | · |
| Sequence Modeling with CTC | Hannun / Distill · 2017 | Analog: CTC alignments are monotonic many-to-one; blank merges; output cannot exceed input length. Holds for why CTC FA recovers audio spans, not MIDI note onsets. Limit: speech/handwriting framing; peaky blanks ≠ vowel-nucleus contract. | · |
| Synchronising speech segments with musical beats in Mandarin and English singing | Zhang & Zhu · 2021 | English vowel beats sit near mid-vowel; sonorant onsets take earlier beats than stops/fricatives. | · |

## Detail

### A Real-Time Lyrics Alignment System Using Chroma And Phonetic Features For Classical Vocal Performance · `load-bearing`
**Live classical lyrics alignment combining chromagram with phonetic posteriorgrams under low-latency constraint.**
- **Implication:** Chroma+phonetic singing align.
- **Identifier:** `arXiv:2401.09200`
- **Verify:** arXiv abstract verbatim: 'an optimal combination of chromagram and phonetic posteriorgram (PPG)' for real-time alignment in live singing. Park/Yong/Kwon/Nam, Jan 2024. Evaluated on the Schubert Winterreise Dataset.
- **Sources:** [A Real-Time Lyrics Alignment System Using Chroma And Phonetic Features For Classical Vocal Performance](https://arxiv.org/abs/2401.09200)

### Adapting pretrained speech model for Mandarin lyrics transcription and alignment · `load-bearing`
**Whisper adapted to Mandarin singing yields lyrics alignment MAE 0.071 s on polyphonic pop.**
- **Implication:** Pretrained-speech transfer to sung lyric timing.
- **Identifier:** `arXiv:2311.12488`
- **Verify:** arXiv abstract verbatim: 'a mean absolute error of 0.071 seconds for lyrics alignment' (CER <18%) on a Mandarin POLYPHONIC pop dataset. Whisper fine-tuned on monophonic Mandarin singing. Sung data, not speech.
- **Sources:** [Adapting pretrained speech model for Mandarin lyrics transcription and alignment](https://arxiv.org/abs/2311.12488)

### Alveolar t/d <SP> Chopping, -ing Two-Token Split Degradation & SirWillPerkins E4 Bridge Ceiling · `directional`
**Blind Gemini 4 Carbon audit of Porch Light Still On v2 (crit_5f93e957e476, 5.8/10) falsified two over-broad Sprint 32 diction rules and exposed a Bridge register limit: (a) extending 130 ms <SP> micro-rests to ordinary alveolar stops (t/d before vowels) chopped the legato refrain ('porch light <SP> on') into rigid pitch-stepping and dropped the final -t on 'Heavy coat <SP> on'; (b) splitting duplicated slurred '-ing' words into 'Shake'+'ing' sounded like 'Shake-in'; and (c) pushing SirWillPerkins to E4 (MIDI 64) in the Bridge triggered metallic upper-register formant grain, whereas lower-mid chest lines (MIDI 54-61) sounded warm and organic.**
- **Implication:** Restrict 130 ms <SP> micro-rests strictly to sibilants (-s/-ce/-sh/-z) and explicit commas/semicolons ('set, and'), never split '-ing' words across two notes or tokens, and keep SirWillPerkins peak melodies at <= D4 (MIDI 62, e.g. G Major) for natural chest-mix resonance.
- **Identifier:** `rnd:2026-12-18-wave21-diction-micro-rest-and-register-falsifications`
- **Verify:** Verified 2026-12-18 directly against merged dogfood-lab/dogfood-vocals PRs #34-#40 (c51797a, 155 pytest, 13/13 Node CLI), orig01_v2_summary.json, remix_orig01_v2_room_bass.py, live SQLite patterns.db critiques, Google AI Studio blind sessions 1S0BVLGUI6UK4ox33OcMmol32jMfnu36z & 1ClVpvjaqhszmJyFtoQB4TPwYlVCp04Up, and Director auditions.
- **Sources:** [Alveolar t/d <SP> Chopping, -ing Two-Token Split Degradation & SirWillPerkins E4 Bridge Ceiling](https://aistudio.google.com/prompts/1ClVpvjaqhszmJyFtoQB4TPwYlVCp04Up)

### Coda-Safe Release Tapering, 55 ms Sibilant-to-Vowel Micro-Rests, and <=15c Sustained Cadence Pitch Gate · `load-bearing`
**Forensic inspection of render_v4_5_full_4verse_amazing_grace_master.py explained every matched Director + Blind AI Studio diction/pitch flaw: (a) release_fade_sec=0.220 + trim_phantom_tail() at ph['end_sec'] attenuated/sheared phrase-final coda consonants (-s in 'snares', -d in 'believed', -r in 'fear'); (b) G2P hazard respelling 'appear' -> ['uh','peer'] immediately after sibilant 'grace' with zero gap caused palatal 'grace-yuh-pear' liaison; and (c) candidate seed selection lacked a hard <=15c pitch gate on sustained cadence notes, accepting 'me' at 25.2c MAE (PAT-017, PAT-019).**
- **Implication:** Insert 55 ms <SP> glottal micro-rests between sibilant word endings and vowel-initial next words, preserve acoustic coda consonant closure before applying release fades, and enforce <=15c MAE on sustained cadence notes during seed selection.
- **Identifier:** `rnd:2026-12-18-wave19-coda-safe-taper-micro-rest-and-cadence-gate`
- **Verify:** Directly verified 2026-12-18 against merged dogfood-lab/dogfood-vocals main (65eb587, PRs #4-#25), v44_blind_audits.json, v45_summary.json, live patterns.db critiques, AI Studio session 1fv_zfWD_eNtwuuDFQOG0HDUUgMRDE7qv, and Director audition.
- **Sources:** [Coda-Safe Release Tapering, 55 ms Sibilant-to-Vowel Micro-Rests, and <=15c Sustained Cadence Pitch Gate](https://github.com/dogfood-lab/dogfood-vocals/pull/23)

### Contrastive Learning-Based Audio to Lyrics Alignment for Multiple Languages · `load-bearing`
**Contrastive cross-modal embeddings reach <0.2 s average absolute error on Jamendo — alignment-tailored alternative to CTC transcription loss.**
- **Implication:** Contrastive lyrics alignment deepen.
- **Identifier:** `arXiv:2306.07744`
- **Verify:** arXiv abstract verbatim: 'average absolute error below 0.2 seconds on the standard Jamendo dataset'; framed as an alternative to speech-recognition/CTC toolkits. ICASSP 2023. Jamendo is sung music, not speech.
- **Sources:** [Contrastive Learning-Based Audio to Lyrics Alignment for Multiple Languages](https://arxiv.org/abs/2306.07744)

### Deep-Floor (-54 dB + 260 ms) Coda Preservation and >= 130 ms SemBridge Codec-Frame Micro-Rest Threshold · `load-bearing`
**On full 4-verse v46_sirwill_full4v_pass (179.38s, MixPQ 7.943 / CE 7.47, 15/16 phrases 0.0% WER, 8.1c CadHold MAE), fresh-session blind Gemini 4 Carbon ear audit (crit_de49a5f29f78) lifted commercial readiness from 3.4/10 to 6.2/10 and rated sustained cadence pitch CLEAN/EXCELLENT across every E4 and A3 hold, while isolating two remaining diction root causes: (a) condition_clean_phrase_clip() trimmed trailing audio at -43 dB + 80 ms and faded the final 45 ms, chopping quiet post-closure voiced stop bursts (/d/ in 'found', 'relieved', 'believed') and soft fricative tails (/z/ in 'years', 'praise'); and (b) 55 ms <SP> micro-rests fell below a single SemBridge 80 ms (12.5 Hz) codec patch and still liaised 'grace appear' into 'gray-suh-pear'.**
- **Implication:** Enforce -54 dB active tail bounds with +260 ms preservation and an <= 18 ms extreme-edge click guard before coda-safe release tapering, and set SVS sibilant-to-vowel <SP> micro-rests to >= 130 ms (>= 1.6 SemBridge 80 ms codec patches) in vocal_composer.song_craft.
- **Identifier:** `rnd:2026-12-18-wave20-deep-floor-coda-and-codec-frame-micro-rest`
- **Verify:** Verified 2026-12-18 directly against merged dogfood-lab/dogfood-vocals PRs #28-#33 (b9bdad8), 9 Public Domain reference recordings (REF-001/004/006), v46_summary.json, live SQLite patterns.db critiques, Google AI Studio blind session 1B6uw6yxKt4K1h0SDNGRYd9hYqPuveXpp, and Director audition.
- **Sources:** [Deep-Floor (-54 dB + 260 ms) Coda Preservation and >= 130 ms SemBridge Codec-Frame Micro-Rest Threshold](https://aistudio.google.com/prompts/1B6uw6yxKt4K1h0SDNGRYd9hYqPuveXpp)

### Impact of Latency on Perceptual Judgments… in VR · `load-bearing`
**Analog: HCI simultaneity / agency thresholds; delays above ~75 ms worsen felt sync. Holds for practice-companion UX of lyric lock; limit: perceptual threshold ≠ phoneme-boundary / MFA error.**
- **Implication:** ~75 ms UX threshold for lyric lock feel.
- **Identifier:** `Waltemate 2016`
- **Verify:** OpenAlex abstract verbatim (DOI 10.1145/2993369.2993381): 'motor performance and simultaneity perception are affected by latencies above 75 ms'. Waltemate+6, VRST 2016. Dataset: CAVE full-body visual mirror, 45-350 ms.
- **Sources:** [Impact of Latency on Perceptual Judgments… in VR](https://ls7-gv.cs.tu-dortmund.de/publications/2016-latency.pdf)

### MFA Troubleshooting — singing atypical style · `load-bearing`
**Official caveat: MFA is not intended to align single files that are long, noisy, or a different style such as singing — on-page only; further singing failure modes stay ·.**
- **Implication:** MFA singing caveat on-page; extras stay unverified.
- **Identifier:** `mfa:troubleshooting`
- **Verify:** Live MFA docs (v3.4; release v3.4.2, 2026-08-20) carry it verbatim: 'MFA is not intended to align single files, particularly if they are long, have noise in the background, a different style such a singing etc.'
- **Sources:** [MFA Troubleshooting — singing atypical style](https://montreal-forced-aligner.readthedocs.io/en/stable/user_guide/troubleshooting.html)

### MakeDiffSinger README — MFA for acoustic training · `load-bearing`
**Dataset pipeline names acoustic-forced-alignment make dataset from scratch with MFA for acoustic model training — MFA upstream labeling, not runtime score-lock.**
- **Implication:** MFA as DiffSinger dataset labeling only.
- **Identifier:** `github:MakeDiffSinger`
- **Verify:** MakeDiffSinger README line verbatim: 'acoustic-forced-alignment: make dataset from scratch with MFA for acoustic model training', under the recommended standard dataset-making pipelines. Upstream labeling, not runtime.
- **Sources:** [MakeDiffSinger README — MFA for acoustic training](https://github.com/openvpi/MakeDiffSinger)

### Montreal Forced Aligner user guide · `load-bearing`
**Analog: speech forced alignment. MFA is documented as a CLI for forced alignment of SPEECH datasets using Kaldi, driven by a pronunciation dictionary plus a pretrained acoustic model; the validator trains 'a simple monophone model' within Kaldi. The specific 'GMM/HMM' wording appears nowhere in the current docs - it is an inference from Kaldi monophone/triphone training, so cite it as Kaldi-based rather than as documented GMM/HMM. It does not transfer cleanly to singing: see the MFA troubleshooting caveat and the NHSS 25.30 vs 103.90 ms word-boundary measurement.**
- **Implication:** Leave MFA speech→singing caveats unverified as transfer.
- **Identifier:** `McAuliffe, Gunter, Wagner & Sonderegger, Interspeech 2026 (MFA v3.4.2 docs); original McAuliffe, Socolof, Mihuc, Wagner & Sonderegger, Interspeech 2017`
- **Verify:** README verbatim: MFA is 'a command line utility for performing forced alignment of speech datasets using Kaldi'. Release v3.4.2 (2026-08-20); cite is McAuliffe et al., Interspeech 2026 (orig. 2017), not 2024.
- **Sources:** [Montreal Forced Aligner user guide](https://montreal-forced-aligner.readthedocs.io/en/stable/user_guide/index.html)

### NHSS · `load-bearing`
**MFA word-boundary error is 25 ms on speech vs 104 ms on singing.**
- **Implication:** Do not trust speech MFA boundaries for PhonemeEvents.
- **Identifier:** `arXiv:2012.00337`
- **Verify:** NHSS Table 5, auto vs manual annotation: speech word-boundary deviation 25.30 ms, singing 103.90 ms. Decisive: the singing run used the DAMP speaker-ADAPTED model, not raw LibriSpeech - 4x is the post-adaptation floor.
- **Sources:** [NHSS](https://arxiv.org/abs/2012.00337)

### OpenUtau DiffSingerRhythmizerPhonemizer · `load-bearing`
**Lyric→phonemes; ONNX rhythmizer inputs tokens/midi/midi_dur/is_slur → ph_dur; vowels stretched so note onsets align — note grid drives phone timing.**
- **Implication:** Score-grid phoneme×note in OpenUtau.
- **Identifier:** `github:DiffSingerRhythmizerPhonemizer`
- **Verify:** Source read: ONNX inputs tokens/midi/midi_dur/is_slur -> ph_dur, exactly as claimed. Comments verbatim: 'Align the starting time of vowels to the position of each note'; 'Starting consonants are not scaled'.
- **Sources:** [OpenUtau DiffSingerRhythmizerPhonemizer](https://raw.githubusercontent.com/stakira/OpenUtau/master/OpenUtau.Core/DiffSinger/Phonemizers/DiffSingerRhythmizerPhonemizer.cs)

### OpenUtau DiffSingerVariance predict_dur · `load-bearing`
**DiffSingerVariance runs a dual linguistic-encode path. When predict_dur is true it uses word encode mode: word_div is built from the indices of vowel phones (g2p.IsVowel) and word_dur is the SUM of the phone durations inside each vowel-anchored group. When predict_dur is false it uses phoneme encode mode and feeds ph_dur directly. Correction: word_dur is derived from ph_dur, NOT from note spans - both branches start from the same PaddedPhoneDurations, so the split is word-level vs phone-level granularity for the linguistic encoder, not predicted vs editor-fixed phone timing.**
- **Implication:** Predicted vs fixed phone timing paths.
- **Identifier:** `github:DiffSingerVariance`
- **Verify:** Source read: 'if predict_dur is true, use word encode mode' -> PaddedWordDivAndDur(phrase, ph_dur, g2p.IsVowel); else 'phoneme encode mode' -> ph_dur. Vowel grouping confirmed, but word_dur SUMS ph_dur, not note spans.
- **Sources:** [OpenUtau DiffSingerVariance predict_dur](https://github.com/stakira/OpenUtau/blob/master/OpenUtau.Core/DiffSinger/DiffSingerVariance.cs)

### RFC 5905 NTPv4 · `load-bearing`
**Analog: two clocks share a reference; undisciplined skew accumulates. Holds for jam startSec vs Seed Audio [start:end] as dual timelines.**
- **Implication:** Dual clocks: jam startSec vs seed [start:end].
- **Identifier:** `RFC 5905`
- **Verify:** RFC 5905 'NTPv4: Protocol and Algorithms Specification', Mills, Martin (Ed.), Burbank, Kasch, June 2010. Defines clock offset relative to a reference and the Clock Discipline Algorithm (Sec 11.3) correcting frequency/skew.
- **Sources:** [RFC 5905 NTPv4](https://datatracker.ietf.org/doc/html/rfc5905)

### RMSSinger · `load-bearing`
**Fine-grained SVS corpora force MFA then manual phoneme/note edits because one vowel may span multiple notes.**
- **Implication:** Prefer syllable/word→note maps (slurs for melisma) over phone-level forced alignment.
- **Identifier:** `ACL 2023 Findings`
- **Verify:** ACL Anthology resolves: 2023.findings-acl.16, pp236-248. Verbatim: phoneme duration 'first extracted from singing through Montreal Forced Aligner and then further manually annotated'; 'one vowel phoneme may correspond to multiple notes'.
- **Sources:** [RMSSinger](https://aclanthology.org/2023.findings-acl.16/)

### RMSSinger: Realistic-Music-Score based Singing Voice Synthesis · `load-bearing`
**Fine-grained SVS pipelines run MFA then manual phoneme/note edits because one vowel may span multiple notes; switches to word-level modeling.**
- **Implication:** MFA+manual; word-level vs phoneme-duration hard align.
- **Identifier:** `arXiv:2305.10686`
- **Verify:** arXiv:2305.10686, He/Liu/Ye/Huang/Cui/Liu/Zhao, May 2023. Text confirms MFA-then-manual annotation, 'one vowel phoneme may correspond to multiple notes', and word-level modeling to avoid phoneme-level mel-note alignment.
- **Sources:** [RMSSinger: Realistic-Music-Score based Singing Voice Synthesis](https://arxiv.org/abs/2305.10686)

### Segment Duration and Proportion in Mandarin Singing · `load-bearing`
**Measured on 20 songs from the MIREX singing corpus (Mandarin). Mandarin SPEECH vowel proportion is 51.6-74.6%; duplicating that ratio in synthesis would force 2.5-5 s consonants on a 10 s sung syllable, 'which is physically unachievable'. In the sung data the extra length goes to the rime: the nucleus lengthens the most, codas follow, and onset duration rises only slightly while its proportion falls. Onset ceilings are category-specific: affricate/fricative consonant onsets max 0.28 s (max syllable 2.11 s, N=284), while approximant onsets max 0.40 s (N=793) - so '~0.28 s' is not a global onset ceiling. Also note the coda is not frozen: the paper reports the nasal coda's proportion always RISES as the syllable or rime lengthens.**
- **Implication:** Freeze onset/coda in a short band; leftover note length goes to the nucleus.
- **Identifier:** `SpeechProsody 2020`
- **Verify:** Zhang & Wang, Speech Prosody 2020, verbatim: 'consonants need to be lengthened to 2.5s - 5s in a 10-second syllable'; 'the longest consonant only reaches 0.28s'. But 0.28 s is RQ1 consonants only; approximants reach 0.40 s. 20 MIREX songs.
- **Sources:** [Segment Duration and Proportion in Mandarin Singing](https://www.isca-archive.org/speechprosody_2020/zhang20c_speechprosody.pdf)

### SongTrans · `load-bearing`
**MFA labels melisma as silence, which then collides with true rests.**
- **Implication:** Slur/tie flags (or an explicit note-count head) are required.
- **Identifier:** `arXiv:2409.14619`
- **Verify:** SongTrans full text verbatim: 'MFA tends to recognize melisma as silence' and 'the mistakenly recognized melisma portion will be confused with the existing silence in the audio and cannot be identified'. Wu et al., Sep 2024.
- **Sources:** [SongTrans](https://arxiv.org/abs/2409.14619)

### Source Level Debugging with LLVM · `load-bearing`
**Analog: source AST objects map onto instruction ranges via debug metadata. Holds for discrete lyric/score tokens ↔ audio-frame spans under score-lock; limit: no continuous-time melisma or expressive lag.**
- **Implication:** Discrete lyric/score spans under score-lock.
- **Identifier:** `LLVM SourceLevelDebugging`
- **Verify:** LLVM doc verbatim: 'how the important pieces of the source-language's Abstract Syntax Tree map onto LLVM code', plus 'a mapping from each variable to their machine locations over ranges of instructions'. Discrete only.
- **Sources:** [Source Level Debugging with LLVM](https://llvm.org/docs/SourceLevelDebugging.html)

### Specifying Systems (TLA) · `load-bearing`
**Analog: verification — Spec = Init ∧ □[Next]; stuttering steps are unobservable. Partial hold: expressive microtiming as stuttering around a score Spec; limit: discrete state machines, no continuous F0.**
- **Implication:** Partial: stuttering ≠ continuous F0 continuum.
- **Identifier:** `TLA Specifying Systems`
- **Verify:** Lamport's own book page: 'Specifying Systems: The TLA+ Language and Tools for Hardware and Software Engineers', Addison-Wesley, (c) 2002. Spec == Init /\ [][Next]_vars; [A]_x is A \/ UNCHANGED x, so stuttering is always allowed.
- **Sources:** [Specifying Systems (TLA)](https://lamport.azurewebsites.net/tla/book-01-11-10.pdf)

### Towards Context-Aware Neural Performance-Score Synchronisation · `load-bearing`
**Analog: Needleman–Wunsch Time Warping / DTW map performance ↔ score with warps and jumps. Holds for monotonic lyric↔timeline alignment; limit: classic NW/DTW assume structural agreement.**
- **Implication:** NW/DTW only under structural agreement.
- **Identifier:** `arXiv:2206.00454`
- **Verify:** QMUL PhD thesis, Ruchit Agrawal, 31 May 2022. Full text names NWTW (Grachten 2013) and JumpDTW for jumps, and states traditional methods 'normally assume complete structural agreement between the performances and the scores'.
- **Sources:** [Towards Context-Aware Neural Performance-Score Synchronisation](https://arxiv.org/abs/2206.00454)

### Undate an onset far from its neighbours: an aligner date 0.7 s late silenced a sung syllable · `load-bearing`
**In the Battle Hymn, the onset detector left "jah" at 0:52 undated and the aligner dated it 0.7 s late, on its own fading tail, while its neighbours sat within 0.1 s of the score; placement cut the tail and the voice gate found the syllable nearly silent (-42 dB), per the fix's commit record. undate_outliers() now marks a dated onset undated when it is more than 0.3 s (DATE_OUTLIER_S) from the median offset of up to 4 dated syllables on each side (DATE_NEIGHBOURS), and runs before and after the aligner fill. On the Battle Hymn it re-picked 3 of 40 phrases (22 of 414 syllables), and "jah" came from another take at -22 dB; on America the Beautiful it changed the pick in 2 of 20 phrases, and Amazing Grace was unchanged. The published receipt now dates "jah" at 52.11 s by onset rise.**
- **Implication:** Treat an aligner's date as suspect when it disagrees with its neighbours: a whole take running late is the take, but one syllable far off is a misdate. Reject it and pick that syllable from another take. The thresholds were set on hymns of 72 to 92 bpm.
- **Identifier:** `ai-jam-sessions 66faa82 and 5f8d1e2`
- **Verify:** Re-read 2026-10-20: commit 66faa82's message (0.7 s, -42 dB, 3 of 40, -22 dB), vocal_clock.py lines 645-670, commit 5f8d1e2 (America 2 of 20, Amazing Grace unaffected), the Battle Hymn receipt (jah 52.11 s, method rise). The before-and-after plans are not committed; those figures rest on the commit record.
- **Sources:** [Undate an onset far from its neighbours: an aligner date 0.7 s late silenced a sung syllable](https://github.com/mcp-tool-shop-org/ai-jam-sessions/commit/66faa828bff784e32910bb2b87d750726862417c)

### When Does a Sung Tone Start? · `load-bearing`
**Sung tone onset is the vowel: accompanists most commonly synchronised their piano attacks with the singers' vowel onsets. Measured on commercial CD recordings of art songs performed by international vocal artists with piano. Lead and lag do occur, apparently for expressive purposes, and vary greatly by song - smallest at fast tempo, longest at slow tempo. UNVERIFIED: the specific '-100 to +300 ms' consonant-to-beat range is not in the abstract and the full text could not be retrieved (paywalled); do not quote that number without the paper in hand.**
- **Implication:** Put the vowel nucleus on the MIDI beat; park onset consonants in the preceding gap.
- **Identifier:** `DOI:10.1016/j.jvoice.2006.01.003`
- **Verify:** Crossref resolves the DOI exactly: Sundberg & Bauer-Huppmann, J Voice 21:285-293, May 2007. Abstract confirms accompanists sync to the singer's VOWEL onset. Paywalled - the '-100/+300 ms' range is unverifiable.
- **Sources:** [When Does a Sung Tone Start?](https://doi.org/10.1016/j.jvoice.2006.01.003)

### When are initial consonants articulated in choral performance? · `load-bearing`
**Analog: music pedagogy - initial consonants are nearly always anticipated (articulated ahead of the beat to which they are assigned), with the amount of anticipation shaped by the consonant's 'lengthenability' and by its surroundings; exceptions noted for the plosive [kh] and occasionally the second consonant of a cluster. Measured on six recordings of Bach BWV 227/5 and four of Schubert's An die Sonne (German choral repertoire). The paper does not measure vowel-on-beat placement - that finding belongs to Sundberg & Bauer-Huppmann 2007, not to Hauck.**
- **Implication:** Vowel-on-beat; consonants anticipate.
- **Identifier:** `Hauck 2020`
- **Verify:** Hauck, Music Performance Research v10, 2020. Verbatim: consonants 'nearly always anticipated...ahead of the beat to which they are assigned', with lengthenability/surroundings effects. Vowel-on-beat is NOT measured here.
- **Sources:** [When are initial consonants articulated in choral performance?](https://musicperformanceresearch.org/wp-content/uploads/2020/12/MPR-0145-Hauck-copyedited_FINAL.pdf)

### Whole-Word GTSinger note_type=3 Slur Binding Eliminates Hyphenated BPE Sub-Word G2P Corruption · `load-bearing`
**Splitting multi-syllable or melismatic English lyrics into hyphenated sub-word tokens (e.g. 'How pre-cious') caused SemBridge's BPE text tokenizer to mis-phonemize 'pre' + 'cious' as 'preach-ees' at 1:06 (caught blind by AI Studio). Binding intact orthographic words across multi-note slurs via GTSinger continuation tokens ('precious' note_type=2 + 'precious' note_type=3) with pre-beat consonant P-center synchronization achieved 0.0% Whisper large-v3 WER across 20/20 random seeds on Verse 2 Phrase 3 and 0.0% WER across all 16 phrases of the 4-verse master.**
- **Implication:** Enforce Law VI in all score-to-SVS compilers: never split orthographic English words into hyphenated pseudo-syllables when GTSinger note_type=3 whole-word slur continuation tokens are supported.
- **Identifier:** `rnd:2026-12-17-whole-word-slur-g2p-alignment`
- **Verify:** Verified 2026-12-17 across 20/20 seeds on v2_p3 and 16/16 phrases of 4-verse Amazing Grace at 0.0% Whisper WER.
- **Sources:** [Whole-Word GTSinger note_type=3 Slur Binding Eliminates Hyphenated BPE Sub-Word G2P Corruption](https://github.com/dogfood-lab/dogfood-vocals)

### CTC forced alignment API tutorial · `directional`
**Analog: modern CTC FA from frame emissions → token/word spans via `forced_align` + merge; blank treatment for duration is ambiguous/peaky. Holds as CTC-FA sibling to Stoller. Limit: speech FA on Wav2Vec2 emissions; not score-conditioned MIDI lock.**
- **Implication:** STUDY-041 FA/CTC analog hold-with-limit. Fail-transfers 6–8 omitted.
- **Identifier:** `https://docs.pytorch.org/audio/stable/tutorials/ctc_forced_alignment_api_tutorial.html`
- **Verify:** no external verdict — not yet swept
- **Sources:** [CTC forced alignment API tutorial](https://docs.pytorch.org/audio/stable/tutorials/ctc_forced_alignment_api_tutorial.html)

### Connectionist Temporal Classification · `directional`
**Analog: CTC labels unsegmented sequences by summing blank/repeat paths (many-to-one, U≤T); no pre-segmentation. Holds for naming the CTC lyrics-to-audio family (Stoller ACCEPT). Limit: CTC transcript paths ≠ lyrics-to-MIDI note grid / vowel-on-beat score-lock.**
- **Implication:** STUDY-041 FA/CTC analog hold-with-limit. Fail-transfers 6–8 omitted.
- **Identifier:** `http://www.cs.toronto.edu/~graves/icml_2006.pdf`
- **Verify:** no external verdict — not yet swept
- **Sources:** [Connectionist Temporal Classification](http://www.cs.toronto.edu/~graves/icml_2006.pdf)

### End-to-end Lyrics Alignment · `directional`
**CTC lyrics-to-audio alignment (~0.35 s mean word error) is not lyrics-to-MIDI.**
- **Implication:** Synthesis from MIDI should stay score-constrained, not unconstrained-aligner-driven.
- **Identifier:** `arXiv:1902.06797`
- **Verify:** no external verdict — not yet swept
- **Sources:** [End-to-end Lyrics Alignment](https://arxiv.org/abs/1902.06797)

### How Does This Thing Work? (aeneas TTS+DTW) · `directional`
**Analog: FA via TTS synth + Sakoe-Chiba DTW on MFCC → text↔audio sync map. Holds when structures match (monotonic sync). Limit: ebook/caption speech FA; no MIDI note hard constraint; melisma/repeats break clean transfer.**
- **Implication:** STUDY-041 FA/CTC analog hold-with-limit. Fail-transfers 6–8 omitted.
- **Identifier:** `https://raw.githubusercontent.com/readbeyond/aeneas/master/wiki/HOWITWORKS.md`
- **Verify:** no external verdict — not yet swept
- **Sources:** [How Does This Thing Work? (aeneas TTS+DTW)](https://raw.githubusercontent.com/readbeyond/aeneas/master/wiki/HOWITWORKS.md)

### Kaldi: HMM topology and alignments · `directional`
**Analog: Viterbi forced path yields per-frame transition-ids given transcript (MFA substrate). Holds for naming HMM-FA mechanism under MFA/Gentle. Limit: speech GMM/HMM phone paths; sung duration/melisma not in the topology.**
- **Implication:** STUDY-041 FA/CTC analog hold-with-limit. Fail-transfers 6–8 omitted.
- **Identifier:** `https://www.kaldi-asr.org/doc/hmm.html`
- **Verify:** no external verdict — not yet swept
- **Sources:** [Kaldi: HMM topology and alignments](https://www.kaldi-asr.org/doc/hmm.html)

### Sequence Modeling with CTC · `directional`
**Analog: CTC alignments are monotonic many-to-one; blank merges; output cannot exceed input length. Holds for why CTC FA recovers audio spans, not MIDI note onsets. Limit: speech/handwriting framing; peaky blanks ≠ vowel-nucleus contract.**
- **Implication:** STUDY-041 FA/CTC analog hold-with-limit. Fail-transfers 6–8 omitted.
- **Identifier:** `https://distill.pub/2017/ctc`
- **Verify:** no external verdict — not yet swept
- **Sources:** [Sequence Modeling with CTC](https://distill.pub/2017/ctc)

### Synchronising speech segments with musical beats in Mandarin and English singing · `directional`
**English vowel beats sit near mid-vowel; sonorant onsets take earlier beats than stops/fricatives.**
- **Implication:** Fire the English nucleus slightly after note-on.
- **Identifier:** `arXiv:2106.10045`
- **Verify:** no external verdict — not yet swept
- **Sources:** [Synchronising speech segments with musical beats in Mandarin and English singing](https://arxiv.org/abs/2106.10045)

