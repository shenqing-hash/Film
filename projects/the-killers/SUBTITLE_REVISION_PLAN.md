# The Killers — Russian-to-Chinese Subtitle Revision Plan

## Editorial decision
- Film: *The Killers* (Убийцы, 1956).
- Chinese style: **literary-faithful**.
- Source hierarchy: verified official Russian subtitle matching the exact cut; if unavailable, transcribe and proofread Russian audio.
- Existing fan Chinese subtitles: reference/comparison only, not authoritative.
- Display: Chinese above Russian, white text with black outline, bottom-centred.
- Original-film dialogue and documentary narration remain separate tracks/files.

## Pipeline and gates

| Stage | Action | Output | Gate |
|---|---|---|---|
| 0. Edition intake | Identify exact video edition, duration, fps/timebase, audio streams and subtitle provenance | MEDIA_INSPECTION.md; asset register | Confirm source subtitle/video match |
| 1. Russian source | Preserve verified official Russian subtitle; otherwise extract audio and run Russian ASR | dialogue_ru_source.srt; raw ASR JSON if applicable | Provenance recorded |
| 2. Russian proofreading | Correct transcription against audio; retain uncertainty markers | dialogue_ru_corrected.srt | Every cue verified or marked uncertain |
| 3. Chinese translation | Semantic draft, then restrained literary-faithful revision | dialogue_zh-ru_draft.srt | Difficult lines have alternatives/rationale |
| 4. Terminology | Standardize names, forms of address, recurring motifs and concepts | subtitle_glossary.csv | User approves proposed terminology |
| 5. Timing/layout | Segment for reading, align to exact cut, bilingual two-line layout | dialogue_zh-ru_final.srt | Sync/readability checked in video |
| 6. QA/delivery | Full-film review and issue log | subtitle_revision_log.csv; subtitle_qc_report.md | No unresolved critical errors; user approves burn-in |

## Source decision tree
1. Search the supplied release package and verified distributor/restoration sources for Russian subtitles.
2. Confirm provenance and exact edition/cut. A filename or fan-site label is not proof of official status.
3. If a matching official Russian subtitle exists, preserve it as immutable source and work on a copy.
4. If not, extract Russian audio with FFmpeg and run faster-whisper with Russian explicitly selected.
5. Proofread the transcript against audio before translation. ASR output is a draft, not a transcript of record.
6. Use WhisperX alignment only after a short Russian sample proves the selected alignment model works. Russian word-level alignment must not be assumed from general feature descriptions.

## Translation protocol
For every difficult cue, retain Russian source and corrected Russian, close literal gloss (internal note), proposed Chinese, alternative(s), context (speaker/preceding/following line/image/tone), rationale, and approval status.

Principle: preserve what the Russian says and leaves unsaid. Do not add philosophical interpretation, over-poeticize, or eliminate ambiguity.

## Recommended local layout

    projects/the-killers/
      subtitles/
        source/
          dialogue_ru_official_original.srt
          dialogue_ru_asr_raw.srt
          dialogue_ru_asr_raw.json
        working/
          dialogue_ru_corrected.srt
          dialogue_zh-ru_draft.srt
          subtitle_glossary.csv
          subtitle_revision_log.csv
        final/
          dialogue_zh-ru_final.srt
          subtitle_qc_report.md
      audio/
        extracted/
          dialogue_reference.wav

Create only the relevant source file; do not create a fake official subtitle when none exists. Keep media, extracted audio, full subtitles and other copyrighted assets local; do not commit them to the public GitHub repository. Commit only the Skill, this plan, blank templates, and non-sensitive metadata.

## Required local software
- FFmpeg for stream inspection and audio extraction.
- faster-whisper for Russian ASR fallback.
- Subtitle Edit for proofreading and sync review.
- WhisperX is optional for alignment experiments, not a required dependency.
- Git for versioning text assets and workflow changes.

Choose exact installation commands and model settings after checking Windows hardware, Python environment, and current upstream documentation. Do not assume CUDA/GPU availability.

## First pilot
Do not process the entire film until the pipeline passes a representative sample:
- one clear dialogue passage;
- one low-volume or music-covered passage;
- one multiple-speaker or rapid-exchange passage, if present.

For each sample, compare source Russian, audible Russian, Chinese draft, and timing. Record error types and adjust the workflow before full-film processing.

## Acceptance criteria
- Source provenance and edition match documented.
- Russian text verified against source subtitles or audio.
- No unmarked guesses in Russian or Chinese.
- Terminology consistent or contextual variation explained.
- Chinese restrained, natural, and faithful; no added interpretation.
- Bilingual cues readable and synchronized.
- Dialogue and documentary narration remain separate.
- User approves final subtitle before burn-in.
