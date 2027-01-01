---
name: russian-subtitle-revision
description: Prepare source-faithful Russian transcripts and literary-faithful Chinese subtitles for Tarkovsky film projects, with provenance, terminology control, timing QA, and human review.
---

# Russian Subtitle Revision

## Purpose
Create reliable Chinese subtitles for Russian-language films, beginning with Andrei Tarkovsky's *The Killers* (Убийцы, 1956). The default Chinese style is **literary-faithful**: preserve meaning, tone, ambiguity, pauses, and register without embellishing or replacing the director's language with the translator's interpretation.

This Skill is a workflow specification. It does not itself run Whisper, inspect local media, or prove that a subtitle is official.

## Non-negotiable source hierarchy
1. **Verified official Russian subtitles matching the exact film edition/cut**: primary text source.
2. **Russian audio transcription**: fallback only when a suitable official Russian subtitle file is unavailable.
3. **Unofficial Russian subtitles**: comparison/reference only; never silently treat them as authoritative.
4. **Existing Chinese fan subtitles**: comparison/reference only; useful for identifying alternative readings, not a source of truth.

"Official" must be evidenced by a distributor, rights-holder, restoration/publisher, or an official release package. A subtitle file merely labelled "official" by an upload page is unverified.

Never overwrite source files. Preserve provenance and record any timing offset between subtitle and video.

## Workflow

### Phase 0 — Intake and edition matching
Record film title/year/original title/edition, exact video filename and technical properties, subtitle filename/language/format/encoding/provenance, audio stream, and timeline basis. Check opening, middle, ending, shot order, and several dialogue cues against the exact cut. If the subtitle is from another cut, identify offsets or edits before using it. Do not globally shift timestamps until tested.

### Phase 1 — Establish the Russian text
**If a verified official Russian subtitle exists:**
- Preserve it unchanged as the source.
- Convert only a working copy to UTF-8 when needed.
- Correct timing/encoding in a separate copy; retain original cue IDs and text for traceability.
- Compare dialogue against audio, especially where the source appears truncated, mistranscribed, or mismatched.
- Mark uncertain discrepancies for review; do not silently rewrite the official source.

**If no suitable official Russian subtitle exists:**
- Extract Russian audio with FFmpeg; preserve the original audio.
- Run faster-whisper / Whisper large-v3 with Russian explicitly selected and transcription (not translation) as the task.
- Save raw JSON plus initial SRT/TXT. Record model/version/parameters and source audio hash.
- Use WhisperX forced alignment only as an optional timing refinement after verifying that a suitable Russian alignment model is available and performs acceptably on a sample. Do not assume Russian word-level alignment is supported by the default configuration.
- Listen against the film and manually correct Russian text. Pay particular attention to names, idioms, low-volume speech, overlapping voices, music, and incomplete sentences.
- If a phrase remains uncertain, retain an uncertainty marker in the working transcript and log its time range; never invent a plausible line.

### Phase 2 — Russian transcript proofreading
For each cue, maintain original recognized/source Russian, corrected Russian, confidence/status (verified / probable / uncertain / inaudible), time range, and contextual notes. Correct spelling and punctuation only when supported. Preserve repetitions, hesitations, ellipses, unusual syntax, and deliberate ambiguity where meaningful. Do not "improve" Russian into conventional prose.

### Phase 3 — Chinese translation
Translate from corrected Russian, not from an existing fan translation.

Use a two-pass method:
1. **Semantic draft:** establish speaker, referents, negation, tense/aspect, idioms, metaphor, and logic. Keep a close literal gloss in notes for difficult phrases.
2. **Literary-faithful revision:** produce idiomatic, restrained Chinese while preserving register, rhythm, ambiguity, and emotional temperature.

Rules:
- Do not add philosophical explanations absent from the dialogue.
- Do not flatten a concrete image into an abstract concept.
- Do not make ambiguous wording artificially definite.
- Do not modernize character speech without reason.
- Avoid ornate Chinese phrasing that sounds more literary than the Russian.
- Keep rhetorically meaningful repetitions; remove only accidental ASR duplication.
- When two Chinese readings are plausible, record alternatives and rationale.
- Research cultural/historical references and annotate them in the review log; do not silently resolve them.

Each cue must link to its Russian source cue. Keep translator notes outside the display subtitle file.

### Phase 4 — Terminology and continuity
Maintain a glossary with Russian term/name, preferred Chinese rendering, transliteration/alternatives, context/evidence, first occurrence/cue IDs, and status (proposed / approved / rejected). Check names, forms of address, pronouns, repeated motifs, philosophical terms, and references across the film. Allow contextual variants where Russian meaning changes.

### Phase 5 — Segmentation and timing
- Preserve source timing initially; adjust only after checking exact video/audio.
- Segment by syntactic and semantic units.
- Avoid splitting names, fixed phrases, negation, or tightly connected clauses.
- Keep reading speed and line length comfortable for bilingual display.
- Default to two lines: Chinese first, Russian second.
- If bilingual density makes a cue unreadable, propose an alternative and obtain approval rather than silently dropping a language.
- Check cue duration, gaps, overlaps, shot cuts, and synchronization in a subtitle editor.
- Do not claim word-level timing precision unless verified.

### Phase 6 — Human review
Review every cue against the film. Prioritize uncertain/low-confidence Russian, names, cultural references, metaphors, philosophical or religious language, irony, pronouns, negation, long/rapid exchanges, overlapping speech, music-covered speech, source/audio discrepancies, and major differences from existing Chinese subtitles.

For difficult passages, present Russian audio/context, source text, literal gloss, proposed Chinese, alternatives, and rationale for approval.

### Phase 7 — QA and delivery
Required deliverables:
- dialogue_ru_source.srt — untouched source subtitle or raw ASR output, labelled by provenance.
- dialogue_ru_corrected.srt — proofread Russian dialogue.
- dialogue_zh-ru_draft.srt — bilingual working draft.
- dialogue_zh-ru_final.srt — approved bilingual subtitle.
- subtitle_glossary.csv — approved terminology.
- subtitle_revision_log.csv — cue ID, issue, source, decision, reviewer/status.
- subtitle_qc_report.md — provenance, edition match, encoding, timing, readability, overlap, missing glyphs, and unresolved issues.
- Raw ASR JSON and processing metadata when ASR was used.

Project display convention for *The Killers*: white text, black outline, bottom-centred; Chinese line above Russian line. Verify Chinese and Cyrillic glyph coverage. Keep original-film dialogue and documentary narration in separate tracks/files. Do not burn in until approval.

## Suggested local toolchain
- FFmpeg: inspect streams and extract audio.
- faster-whisper: Russian ASR fallback.
- WhisperX: optional alignment experiment only; verify Russian model support and alignment quality before relying on it.
- Subtitle Edit: encoding, correction, synchronization, and visual review.
- Aegisub: optional advanced styling/positioning.
- Git: version workflow, glossary, and logs; keep film media and large copyrighted assets local.

## Reproducibility and privacy
Record tool/model versions and parameters. Keep API keys and credentials out of files/logs/commits. Do not upload copyrighted film media, extracted audio, or full subtitle files to a public repository. Store only workflow instructions, empty templates, and non-sensitive project metadata in the public Film repository. Never claim a source is official, a transcript verified, or a subtitle synchronized without checking it.
