---
name: film-scene-analysis
description: Analyze film scenes and shots, build evidence-based shot logs, and map approved narration to exact source timecodes.
---

# Film Scene Analysis

## Purpose

Produce a verifiable, edit-ready analysis of a supplied film copy. Separate observable evidence from interpretation and avoid inventing timecodes, production facts, or shot details.

## Required inputs

- Exact video file/version and its runtime.
- Subtitle files or transcript, if available.
- User's research question and intended output.
- Approved narration/script when mapping narration to footage.
- Frame rate and timecode convention when frame-accurate work is required.

If the source video is not available, provide a conceptual scene analysis only and clearly state that precise shot boundaries and timecodes remain unverified.

## Analysis workflow

1. Inspect file metadata: duration, frame rate, resolution, audio streams, and time base.
2. Detect candidate shot boundaries with PySceneDetect or FFmpeg scene detection.
3. Generate numbered contact sheets and retain source timestamps.
4. Review each candidate boundary against the actual footage; automated detection is provisional.
5. Build a shot log with:
   - shot number;
   - in/out timecode;
   - shot duration;
   - shot scale and camera movement, only when observable;
   - visible action, composition, lighting, setting, and objects;
   - dialogue or sound cues;
   - relation to adjacent shots;
   - confidence and unresolved questions.
6. Analyze sequence structure: spatial continuity, rhythm, repetition, pauses, transitions, sound-image relations, and narrative function.
7. Map approved narration to exact shots only after reviewing the actual film copy.

## Evidence discipline

- Distinguish direct observation, interpretation, and externally sourced production history.
- Do not infer a camera movement from a static frame.
- Do not assign character identity or location unless supported by the footage or reliable source material.
- Mark uncertain shot boundaries and ambiguous details.
- Cite external research when used; do not present inference as documented fact.

## Deliverables

- `shot_log.csv` with timecodes and shot descriptions.
- `contact_sheet/` with numbered representative frames.
- `sequence_analysis.md` with scene-level interpretation.
- `narration_to_shot_map.csv` when an approved narration script exists.
- `uncertainties.md` listing unresolved evidence and verification needs.

## Quality control

Check timecodes against the exact supplied file, confirm every shot number maps to the contact sheet, and verify all narration-to-shot assignments by playback. Never claim frame accuracy without source-video verification.
