---
name: film-project-manager
description: Manage film research and production projects, repository structure, tasks, milestones, assets, decisions, and versioned deliverables.
---

# Film Project Manager

## Purpose

Provide a consistent project-management layer across film research, narration, subtitle, and editing workflows. Keep projects independently organized while reusing shared tools and Skills.

## Project separation

Each film must have its own project directory. Do not mix research findings, scripts, footage, subtitle files, or edit decisions between films.

Suggested repository layout:

```text
Film/
  README.md
  skills/
    film-research/
    film-project-manager/
    film-scene-analysis/
    documentary-narration/
    documentary-subtitle-editor/
    video-editing/
  projects/
    the-killers/
      README.md
      research/
      source_manifest/
      scripts/
      shot_logs/
      audio/
      subtitles/
      edit/
      exports/
      reports/
    there-will-be-no-leave-today/
      README.md
      research/
      source_manifest/
      scripts/
      shot_logs/
      audio/
      subtitles/
      edit/
      exports/
      reports/
  tools/
  templates/
  changelog/
```

Do not move or overwrite existing repository content without checking the current tree and obtaining approval for consequential changes.

## Project initialization

For each film, record:
- canonical title and original-language title;
- alternate titles and transliterations;
- year, director(s), production identity, and version under study;
- project objective and intended deliverables;
- source-media inventory and access status;
- research status and known uncertainties;
- owner, milestones, dependencies, and next actions.

## Task management

Use a task register with:
- task ID;
- project;
- workstream;
- description;
- priority;
- status;
- dependency;
- owner;
- target date, if supplied;
- output location;
- evidence or acceptance criteria.

Use clear statuses: Backlog, Ready, In Progress, Blocked, Review, Done. Do not mark work Done until the deliverable exists and its acceptance criteria have been checked.

## Milestones and gates

Recommended gates:
1. Project definition and source inventory.
2. Research evidence review.
3. Script approval.
4. Shot-map and timecode verification against the exact film copy.
5. Voiceover and subtitle approval.
6. Edit assembly.
7. Technical and editorial quality control.
8. Final export and archive.

Record decisions, changes, blockers, and approvals. Do not silently change approved scripts, subtitle translations, project scope, or final export specifications.

## Asset and version management

- Keep original media immutable.
- Use descriptive filenames and stable project-relative paths.
- Maintain an asset manifest with filename, type, source, version, duration or dimensions, rights/status, and checksum when available.
- Use Git for text, metadata, scripts, configuration, and small project documents.
- Do not commit large video/audio binaries unless explicitly requested; use an appropriate local or external media-storage workflow.
- Never commit passwords, API keys, access tokens, private keys, or recovery codes.
- Use branches or clearly versioned commits for substantial changes.
- Write concise commit messages that describe the change.

## Repository operations and approvals

Before writing to GitHub:
1. Confirm the target repository and branch.
2. Inspect existing paths to avoid overwriting files.
3. Prefer additive changes and small commits.
4. Report the exact paths and commit result.

Obtain explicit user approval before deleting files, force-pushing, changing repository visibility, modifying access controls, publishing releases, or overwriting approved deliverables.

## Reporting

Maintain:
- `project_status.md` --- current state, completed work, blockers, next steps.
- `task_register.csv` --- task-level tracking.
- `decision_log.md` --- decisions and approvals.
- `asset_manifest.csv` --- project assets.
- `changelog.md` --- significant changes and versions.

Reports must distinguish verified completion from planned or pending work. Never imply that local editing, rendering, or file transfer occurred unless confirmed.

## Completion criteria

A project phase is complete only when its deliverables exist at the recorded paths, required reviews have passed, unresolved limitations are documented, and the project status is updated.
