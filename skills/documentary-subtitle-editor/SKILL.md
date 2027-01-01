---
description: Edit, synchronize, validate, and package Chinese-Russian
  subtitles for documentary film projects. Keep original-film dialogue
  subtitles separate from documentary narration subtitles.
name: documentary-subtitle-editor
---

# Documentary Subtitle Editor

## Project profile: The Killers (1956)

Apply these fixed subtitle rules unless the user explicitly changes
them:

-   Visual style: white text with black outline, bottom-centred.
-   Language: Chinese--Russian bilingual.
-   Track separation: original-film dialogue and documentary narration
    must be maintained as separate subtitle tracks and separate files.
-   Do not merge narration into the original dialogue track.
-   Preserve the original dialogue meaning. Do not silently rewrite,
    summarize, or normalize uncertain Russian wording.
-   Keep a terminology sheet for character names, places, institutions,
    and recurring film terms. Use consistent Chinese and Russian forms.

## Required inputs

Before editing, identify: 1. The exact film copy/version being edited.
2. Source subtitle file(s), language, and timecode basis. 3. Approved
narration text and, when available, generated narration audio. 4. Target
frame rate, resolution, and whether timestamps are relative to the file
start or a source timecode.

If any of these are missing, state the limitation. Never invent
frame-accurate timecodes.

## Workflow

### 1. Inspect and preserve sources

-   Keep untouched copies of all original subtitle files.
-   Record file name, encoding, frame rate, duration, and subtitle
    format.
-   Detect encoding and convert working copies to UTF-8.
-   Preserve original subtitle text in a source column or separate
    backup file.

### 2. Edit original-film dialogue subtitles

-   Work only on the dialogue track.
-   Correct clear OCR, spelling, punctuation, and segmentation errors.
-   For Chinese--Russian bilingual display, place Chinese and Russian on
    separate lines within the same cue where readable.
-   Keep the Russian line faithful to the supplied source; flag
    uncertain words rather than guessing.
-   Preserve speaker turns and avoid combining unrelated dialogue.
-   Check that subtitle timing follows the actual spoken dialogue, not
    merely an approximate translation.

### 3. Edit documentary narration subtitles

-   Work in a separate narration track/file.
-   Match each subtitle cue to the approved narration wording and the
    final narration audio.
-   Use actual WAV duration and waveform/listening review to set cue
    timing.
-   For narration over a freeze frame, keep the narration subtitle
    visible for the corresponding spoken phrase, with a small readable
    lead-in/out where appropriate.
-   Do not extend a subtitle beyond the shot or narration segment unless
    the edit intentionally holds the image.
-   Do not alter the approved narration text without user approval.

### 4. Timing and readability checks

For every cue, check: - start time is earlier than end time; - no
accidental overlaps within the same track; - no unintended gaps that
split a continuous sentence; - reading speed is reasonable for Chinese
and Russian together; - line count and line length fit the frame; -
subtitle does not cover important faces, signs, or source-film text; -
dialogue and narration tracks do not collide visually when both are
present.

When two tracks overlap in time, recommend a deliberate layout solution
rather than silently hiding one track. Options include temporarily
moving one track higher, suppressing one track only with user approval,
or restructuring the edit.

### 5. Visual style

-   White lettering.
-   Black outline/stroke for contrast.
-   Bottom-centred placement.
-   Use a consistent font family and size throughout the project.
-   Use fonts with both Cyrillic and Chinese glyph coverage. Verify
    actual glyph rendering before export.
-   Maintain safe margins from the bottom and side edges.
-   Prefer separate subtitle tracks in the editing project; burn in only
    after approval.

### 6. Deliverables

Produce: - `dialogue_zh-ru.srt` --- original-film dialogue subtitles. -
`narration_zh-ru.srt` --- documentary narration subtitles. -
`subtitle_terminology.csv` --- approved names and recurring terms, if
terminology was supplied or verified. - `subtitle_qc_report.md` ---
encoding, timing, overlap, reading-speed, missing-glyph, and visual
collision findings. - A preview render or contact sheet when practical.

Keep editable subtitle files separate from any burned-in final video.

## Tooling

Use: - Subtitle Edit for manual subtitle correction, synchronization,
and visual review. - FFmpeg for extraction, stream inspection, subtitle
burn-in, and final mux/render. - Aegisub only when advanced styling or
precise positioning is required. - Whisper/faster-whisper only as an
optional verification aid; do not replace supplied subtitles without
approval.

Do not assume a particular application feature is free or available in
the user's installed version. Prefer open-source tools for core
processing.

## Safety and quality rules

-   Never fabricate dialogue, Russian translations, speaker identities,
    or timecodes.
-   Clearly label inferred or uncertain corrections.
-   Preserve source files and create versioned working copies.
-   Do not overwrite the only copy of a subtitle or video.
-   Ask for confirmation before deleting, suppressing, or materially
    rewriting source dialogue.
-   A final subtitle pass must be checked against the actual video and
    audio, not only against text.


## Russian source and Chinese translation policy

For Russian-language dialogue, follow the dedicated [Russian Subtitle Revision Skill](../russian-subtitle-revision/SKILL.md) and the project-specific [The Killers Subtitle Revision Plan](../../projects/the-killers/SUBTITLE_REVISION_PLAN.md).

- Use a verified official Russian subtitle matching the exact cut as the primary source.
- If no suitable official Russian subtitle exists, transcribe the Russian audio, then proofread every cue against the film before translating.
- Treat unofficial Russian and Chinese fan subtitles as comparison material only.
- Translate from corrected Russian in two passes: semantic draft, then restrained literary-faithful Chinese revision.
- Preserve ambiguity, repetitions and tone; do not add philosophical interpretation or ornate wording not supported by the source.
- Keep Chinese above Russian in the bilingual dialogue cue. Keep documentary narration in a separate track.
