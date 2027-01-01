# Film

电影研究、纪录片脚本、镜头分析、字幕制作与视频剪辑工作库。

本仓库保存可复用的 Skills、项目配置、工作模板和版本记录。影片、音频、字幕等受版权保护或体积较大的原始素材默认保存在本地，不上传到公开仓库。

## Repository structure

```text
Film/
├── README.md
├── skills/
│   ├── documentary-narration/SKILL.md
│   ├── documentary-subtitle-editor/SKILL.md
│   ├── film-scene-analysis/SKILL.md
│   ├── film-project-manager/SKILL.md
│   ├── film-research/SKILL.md
│   └── video-editing/SKILL.md
├── projects/
│   └── the-killers/
│       ├── PROJECT.md
│       ├── ASSET_REGISTER.md
│       └── EDIT_LOG.md
├── templates/
│   ├── PROJECT_TEMPLATE.md
│   ├── ASSET_REGISTER_TEMPLATE.md
│   └── SHOT_LOG_TEMPLATE.md
└── changelog/
    └── CHANGELOG.md
```

## Skills index

| Skill | Responsibility |
|---|---|
| [Film Research](skills/film-research/SKILL.md) | Source-based film history, production research, interpretation and evidence tracking |
| [Film Scene Analysis](skills/film-scene-analysis/SKILL.md) | Shot segmentation, timecode verification, shot logs and narration-to-picture mapping |
| [Documentary Narration](skills/documentary-narration/SKILL.md) | Narration structure, factual checks, recording and audio asset management |
| [Documentary Subtitle Editor](skills/documentary-subtitle-editor/SKILL.md) | Subtitle preparation, bilingual layout, timing and subtitle QA |\n| [Russian Subtitle Revision](skills/russian-subtitle-revision/SKILL.md) | Russian source verification/transcription and literary-faithful Chinese translation |
| [Video Editing](skills/video-editing/SKILL.md) | Media inspection, editing workflow, rendering and final QA |
| [Film Project Manager](skills/film-project-manager/SKILL.md) | Project isolation, task tracking, approvals, assets and version control |

## How to use the Skills in ChatGPT

These files are documented workflows; storing them in GitHub does **not** automatically load or execute them in every ChatGPT conversation.

For a task that needs a Skill:
1. Open the relevant `SKILL.md` from this repository, or provide its GitHub URL to a connected workflow that can read repository files.
2. Ask ChatGPT to read and follow that Skill for the current task.
3. Provide the project brief and the actual source materials required by that task.
4. Require evidence-based outputs: distinguish verified observations from assumptions, and never invent timecodes, quotations, media properties or file availability.
5. Record accepted decisions and deliverables in the relevant project folder.

Suggested combined workflows:
- **Film analysis/editing:** Film Project Manager → Film Scene Analysis → Documentary Narration → Documentary Subtitle Editor → Video Editing.
- **Film research:** Film Project Manager → Film Research → Documentary Narration (only if a narration script is required).
- **Subtitle-only work:** Russian Subtitle Revision → Documentary Subtitle Editor, with Film Scene Analysis when source timing must be checked.\n- **The Killers subtitle pilot:** follow [SUBTITLE_REVISION_PLAN](projects/the-killers/SUBTITLE_REVISION_PLAN.md).

## Project separation

Each film must have its own project folder, asset register, decisions and deliverables. Do not transfer facts, timecodes, subtitles or production claims between different films unless independently verified.

The `the-killers` folder is for the 1956 film *The Killers* (Убийцы). It is a video-editing project. Research for *There Will Be No Leave Today* (Сегодня увольнения не будет) is a separate project and must not be mixed into this folder.

## Asset and copyright policy

- Keep large source videos and copyrighted source files in local storage unless there is a clear, authorized reason to share them.
- Store filenames, formats, durations, checksums and local paths in a private/local asset register where appropriate. Do not commit personal absolute paths or credentials.
- Do not commit API keys, passwords, access tokens, private keys or 2FA recovery codes.
- A filename or prior upload mention is not proof that a file is currently accessible. Verify access before analysis.
- Use low-resolution proxies for analysis when appropriate; confirm that proxy and master are the same cut before transferring timecodes.

## Quality gates

1. **Intake:** confirm source files can actually be opened.
2. **Media inspection:** record duration, frame rate, dimensions, audio streams and relevant timebase details.
3. **Analysis:** verify timecodes against the supplied source; label uncertain observations.
4. **Edit preparation:** lock narration text and use measured audio duration for still-frame timing.
5. **Assembly:** keep original dialogue and documentary narration as separate tracks/files.
6. **QA:** check sync, subtitle coverage, spelling, font coverage, audio peaks, black frames and export integrity.
7. **Delivery:** provide final media, editable project assets and a concise change log where feasible.


## Local subtitle utilities

- [SRT translation batcher](tools/README_SUBTITLE_BATCHER.md): split Russian SRT into context-aware ChatGPT batches, then validate and merge translated SRT locally. The utility uses Python's standard library only and does not call an API.

See [CHANGELOG](changelog/CHANGELOG.md) for repository updates.
