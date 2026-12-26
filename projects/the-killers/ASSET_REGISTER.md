# The Killers — Asset Register

This register tracks required assets. Update status only after verifying the file in the active working environment.

| Asset ID | Asset | Expected format | Role | Status | Verified properties / notes |
|---|---|---|---|---|---|
| KIL-MOV-PROXY | Low-resolution film copy | MP4/MKV/other | Shot analysis and timecode reference | Previously supplied; current access unverified | User states it is the same cut/timeline as the master |
| KIL-MOV-MASTER | High-resolution film copy | MP4/MKV/other | Final picture source | Previously supplied; current access unverified | Verify alignment with proxy before editing |
| KIL-SUB-ORIG | Original film subtitles | SRT/ASS/other | Dialogue subtitle reference | Previously supplied; current access unverified | Language, encoding and timing to verify |
| KIL-NAR-TEXT | Approved documentary narration | DOCX/TXT/other | Script basis | Prior conversation reference; source file access unverified | Do not silently rewrite |
| KIL-NAR-AUDIO | Documentary narration recording | WAV/MP3 | Measured narration timing | Not yet confirmed | Record actual duration and sample rate |
| KIL-EDIT-PROJ | Editing project | Software-native | Editable final assembly | Not yet created | Record software and version |

## Required metadata when an asset is accessible

- Exact filename and extension.
- File size.
- Duration (for audio/video).
- Video frame rate and timebase (for video).
- Frame dimensions and pixel aspect ratio (for video).
- Audio sample rate, channel count and codec (for audio/video).
- Subtitle encoding, language and timestamp format (for subtitles).
- SHA-256 checksum where practical.

## Local path handling

Keep private local paths on the user's computer. Do not commit absolute paths, usernames, mounted-drive details or credentials to this public repository.
