# CLAUDE.md — zouk-producing

## Goal
Help DJ Bob Vu create Brazilian Zouk tracks with Suno AI by learning from reference DJs (Auler, Raffro, Kakah, iNFinitY Z). Output = Suno prompts, not audio. The user writes in Vietnamese: write explanations in Vietnamese, and write the Suno prompt blocks themselves in English (Suno follows English style tags best).

## Writing style for docs
- Vietnamese docs must annotate each technical term with its English equivalent, e.g. **thanh âm lượng (fader)**, **số chỉ nhịp (time signature)**. The user asked for this explicitly so they can follow English tutorials and DAW menus.
- Link unfamiliar terms to `docs/producing-glossary.md`; add new terms there instead of re-explaining them in each file.

## Layout
- `zouk-training-set/<dj>-style/*.mp3` — reference audio. **Gitignored (copyrighted). Never commit audio.**
- `tools/analyze.py` — measures features → `analysis-results/features/<track>.json`.
- `analysis-results/00-style-dna.md` — cross-DJ comparison table and style portraits. Update it when tracks are added.
- `analysis-results/<dj>/NN-<slug>.md` — one Suno prompt file per reference track.
- `analysis-results/bob-vu-style/README.md` — blended "Bob Vu" formulas + experiment log.

## Workflow for a new reference track
1. Run `python tools/analyze.py zouk-training-set analysis-results/features` (needs ffmpeg + `requirements.txt`).
2. Read the track's JSON. Check the tempo: zouk sits ~74–96 BPM. If librosa gives ~99 or ~150–190, suspect 4:3 or 2× ambiguity and flag it with ⚠ instead of stating it as fact.
3. Write `analysis-results/<dj>/NN-<slug>.md` using the existing per-track template: measured table → section map (8-bar blocks with mm:ss) → interpretation → Style of Music → Exclude Styles → Lyrics/Structure meta tags → settings → iteration tips.
4. Add the row to `00-style-dna.md`.

## Suno prompt rules
- Never put artist names in prompts (Suno blocks them) and never use copyrighted lyrics: use `(lyrics)` placeholders or describe the sound instead.
- Style field: genre + BPM + key first, then mood/vocal/instruments, then mix notes. Keep it under ~1000 chars.
- Structure via meta tags in the Lyrics field: `[Intro: ...]`, `[Verse]`, `[Build]`, `[Drop]`, `[Breakdown: bass out]`, `[Outro]`, `[End]`.
- Map measured features to words. Sub ratio > 45% → "deep heavy sub bass"; centroid < 2000 Hz → "dark/warm mix, little high end"; centroid > 2800 → "bright, airy"; LUFS > -10 → "loud club master"; LUFS < -14 → "open dynamic mix"; a section with low_end ≈ 0 → "breakdown where the bass drops out".

## Long-term direction: Vietnamese remixes
The user's goal is to remix Vietnamese folk (dân ca), traditional music, quan họ Bắc Ninh and famous 8x-generation V-pop into zouk as the Bob Vu signature. The knowledge base is `docs/vietnamese-remix-guide.md`; extend it rather than restating it. Key rules:
- Zouk = 4/4 at **72–76 BPM** (the user's dance-floor safe zone; 78–82 only as an occasional peak variant, never above 82) with a 3-3-2 16th groove. Ease of conversion: 4/4 > 2/4 > 6/8, 12/8 > 3/4; free-rhythm genres (quan họ, hò, ru, ca trù) → a cappella samples in the intro/breakdown, or warp them to the grid.
- Tempo: 150–180 → half-time (drums rewritten, vocals untouched); 60–75 → speed up 5–20% with key lock; 100–140 is the hard zone (artifacts beyond ~15–20% stretch).
- DJ software ÷2 grid only relabels the BPM; it does not convert audio. Real conversion = stems + zouk beat (live) or a DAW production.
- Harmonise around the song's pentatonic scale; signature instruments: đàn tranh, sáo trúc, đàn bầu. The user explicitly loves this idea, so it is the core of the Bob Vu identity: `docs/bob-vu-signature-sound.md` (chord palette per pentatonic, instrument roles, Dark/Bright moods).
- Explain production terms plainly (DAW, stems, warp, half-time): the user is a DJ, not yet a producer. Recommend GarageBand → Logic Pro / Ableton.

## MIDI backing tracks
`tools/make_midi.py` (pure Python, no deps) writes multi-track zouk skeletons to `midi/`: drums, trống cơm stand-in congas, bass, pentatonic pad, and section markers. It enforces the tempo rule (refuses > 82). When the user settles on a groove they like, update the pattern constants instead of making a new script. Guide: `docs/midi-guide.md`.

## Vietnamese song files
- Prompts for Vietnamese source songs go in `analysis-results/vietnamese/NN-<slug>.md` (first one: `01-trong-com.md`).
- Reference recordings go in `zouk-training-set/vietnamese-sources/` (gitignored). If a song has no recording yet, say its facts come from general knowledge, not measurement.
- For traditional lyrics: many variants exist. Give only the well-known lines and ask the user to fill in or confirm the rest; never invent lyrics as if traditional.
- Monetization strategy and the two copyright layers (composition vs master) are in `docs/publishing-and-monetization.md`. Folk/traditional material comes first because it is the cleanest path to Spotify/YouTube.

## Honesty
The analysis is signal measurement, not listening. Instruments, vocals and mood are inferences from the numbers, titles and ID3 tags. Say so, and ask the user to confirm by ear when it matters.
