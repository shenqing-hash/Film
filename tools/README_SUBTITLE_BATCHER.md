# Local subtitle batch workflow

This utility is for manual ChatGPT-assisted translation. It does not call an API and needs no API key. Local ASR and subtitle processing do not consume ChatGPT tokens.

## Requirements
- Python 3.10 or newer (standard library only).
- A Russian SRT file from a verified source subtitle or locally proofread ASR.
- ChatGPT for translation and literary revision.

## 1. Split the Russian SRT

Run from the repository root:

\x60\x60\x60powershell
py tools/subtitle_batcher.py split "D:\\FilmProjects\\The_Killers\\subtitles\\working\\dialogue_ru_corrected.srt" --output "D:\\FilmProjects\\The_Killers\\subtitles\\translation_batches" --size 40 --context 2
\x60\x60\x60

Each Markdown batch contains up to 40 target cues and two read-only context cues before and after. Context is for continuity and must not be translated again.

## 2. Translate each batch in ChatGPT

Open one batch Markdown file, copy its contents into ChatGPT, and ask it to follow the Russian Subtitle Revision Skill. Save the response as UTF-8 SRT files:

\x60\x60\x60text
subtitles/
  translation_batches/
    batch_001.md
    batch_002.md
  translated/
    batch_001.srt
    batch_002.srt
\x60\x60\x60

Do not include Markdown fences or commentary in the SRT. Each response must contain exactly the target cue IDs and preserve their timestamp lines.

## 3. Merge and validate

\x60\x60\x60powershell
py tools/subtitle_batcher.py merge "D:\\FilmProjects\\The_Killers\\subtitles\\working\\dialogue_ru_corrected.srt" "D:\\FilmProjects\\The_Killers\\subtitles\\translated" --output "D:\\FilmProjects\\The_Killers\\subtitles\\working\\dialogue_zh-ru_draft.srt" --size 40
\x60\x60\x60

The merge command checks that every batch exists, cue counts match, IDs are unchanged, and timestamps exactly match the Russian source. It stops rather than silently producing an incomplete or retimed file.

## Token control
- FFmpeg extraction, faster-whisper transcription, SRT splitting, validation, and merging are local and use no ChatGPT tokens.
- Only the text in each batch is sent to ChatGPT.
- Start with 30–40 cues per batch. Reduce the batch size for dense or difficult dialogue.
- Context cues provide continuity without duplicating translation work.
- Do not send the full-film transcript in one request.

## Limitations
- This script is a deterministic file utility, not a translation engine.
- It does not verify Russian transcription or translation quality.
- It expects sequential numeric SRT cue IDs starting at 1.
- It preserves timestamp lines exactly. Intentional timing edits should be made separately in Subtitle Edit after translation review.
