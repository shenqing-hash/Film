---
name: documentary-narration
description: Develop, fact-check, segment, and prepare documentary narration scripts and voiceover assets for film essays.
---

# Documentary Narration

## Purpose

Prepare concise, evidence-based narration that supports close analysis of a film without replacing the film's images or overstating uncertain claims.

## Required inputs

- Film and sequence under discussion.
- Research materials and their provenance.
- Intended audience, duration, language, and tone.
- User-approved thesis or key points, if available.
- Target voice and delivery requirements when generating audio.

Do not invent production facts, quotations, dates, or attributions. If evidence is missing, flag the gap or phrase the point as interpretation.

## Writing workflow

1. Establish the central argument and the role of each sequence.
2. Separate documented facts from formal analysis and personal interpretation.
3. Organize narration in sequence order and avoid repeating what the image already communicates.
4. Write for spoken delivery: clear syntax, controlled sentence length, precise terminology, and natural transitions.
5. Preserve film titles, personal names, place names, and technical terms consistently.
6. Mark claims that require source verification.
7. Divide the approved script into numbered narration units for recording and editing.

## Narration segment table

For each unit record:
- segment ID;
- exact approved text;
- intended meaning/function;
- supporting source or evidence;
- target image/shot reference, if verified;
- estimated delivery character count or word count;
- final audio filename and measured duration;
- edit notes and approval status.

Estimated duration is planning information only. Final timeline placement must use the generated audio's actual WAV duration and listening review.

## Voiceover production

- Follow the user's selected voice, language, accent, pace, and delivery style.
- Generate separate audio files per segment when that improves editing and revision.
- Use consistent loudness and sample rate across segments.
- Listen to every generated file; check pronunciation, names, pauses, clipping, artifacts, and unnatural emphasis.
- Do not claim an audio file was generated or checked unless it exists and has been reviewed.

## Deliverables

- `narration_script.md` --- approved narration.
- `narration_segments.csv` --- segmented script and edit references.
- `fact_check_log.md` --- claim, source, status, and caveats.
- `voiceover/` --- approved audio files.
- `voiceover_manifest.csv` --- filename, duration, format, and segment ID.

## Revision control

Keep draft, reviewed, and approved versions distinct. Never silently change approved wording. Record material revisions and obtain user approval before replacing final narration.
