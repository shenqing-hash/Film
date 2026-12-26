---
name: video-editing
description: Execute and quality-check documentary film edits using shot maps, narration audio, subtitle tracks, FFmpeg, and a non-linear editor.
---

# Video Editing

## Purpose

Turn verified source footage, approved narration, and separate subtitle tracks into an editable documentary sequence and a checked final export.

## Required inputs

- Exact source video copy.
- Approved shot log and narration-to-shot map, if available.
- Approved narration script and actual voiceover audio files.
- Dialogue and narration subtitle files as separate tracks.
- Target aspect ratio, resolution, frame rate, codec, and delivery format.
- Editing application and local environment details.

Do not begin frame-accurate assembly from an unverified shot list or guessed timecodes.

## Project organization

Use a non-destructive structure such as:

```text
project/
  source/
  research/
  scripts/
  audio/
    voiceover/
    music/
    effects/
  subtitles/
    dialogue/
    narration/
  stills/
  exports/
  project_files/
  logs/
```

Keep source media unchanged. Store generated intermediates separately and use clear versioned filenames.

## Assembly workflow

1. Inspect source media with FFprobe; record duration, frame rate, resolution, codecs, and audio layout.
2. Verify shot boundaries and source timecodes against the actual file.
3. Build an edit decision list mapping narration units to source shots.
4. Choose moving footage, cutaways, or freeze frames deliberately; document the reason for each freeze frame.
5. For freeze frames, use the actual narration audio duration to set the hold, then review visual rhythm and transitions.
6. Import voiceover WAV files and align them to the approved narration units.
7. Maintain separate dialogue and narration subtitle tracks.
8. Add music and effects only when licensed or supplied for the project; keep levels subordinate to speech.
9. Review the sequence in the target NLE (for example, CapCut/Jianying) and retain the editable project.
10. Export a review copy, perform technical and content QA, then create the final export after approval.

## Tool responsibilities

- FFmpeg/FFprobe: media inspection, extraction, conversion, audio measurement, muxing, and repeatable render operations.
- PySceneDetect: candidate shot-boundary detection; manually verify results.
- Subtitle Edit: subtitle correction and synchronization.
- Aegisub: optional advanced subtitle styling.
- Jianying/CapCut or another NLE: timeline assembly, transitions, audio mixing, and editable project management.

Do not assume paid features are required. Check the user's installed version and available functions before prescribing a subscription.

## Export quality control

Verify:
- output duration and frame rate;
- resolution, aspect ratio, and codec;
- audio-video synchronization;
- voiceover continuity, clipping, loudness, and unwanted silence;
- subtitle encoding, glyph coverage, position, readability, and timing;
- no black frames, accidental gaps, unintended freeze frames, or missing media;
- no unlicensed or unapproved assets;
- exported file plays from beginning to end.

Watch the complete export, not only a short preview. Record any known limitations.

## Deliverables

- editable NLE project and required linked assets;
- final video export;
- `edit_decision_list.csv`;
- `export_qc_report.md`;
- subtitle files kept separately from the burned-in export;
- asset and version manifest.

## Safety and change control

Never overwrite the only source copy. Ask before deleting media, replacing approved narration, changing the final aspect ratio, publishing publicly, or using assets with unclear rights. Record export settings and version identifiers.
