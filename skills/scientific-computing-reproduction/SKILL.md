---
name: scientific-computing-reproduction
description: Use when reproducing, diagnosing or tuning scientific code, plotting mathematical functions, level sets or iteration paths, or reporting computational experiments.
---


## Skill Version Check

Before using this Skill for a research task, resolve this SKILL.md to its actual source file (follow installation symlinks). The shared checker is `../../scripts/check_skill_version.py` relative to this file's directory. Run it with Python 3.10+ and Git; use one absolute task-record directory outside the installed repository for the entire research task:

    python "<absolute checker path>" --skill "<absolute SKILL.md path>" --task-dir "<absolute task record directory>"

If `pinned=true`, use that version and keep it unchanged; repeat this check when reloading the Skill. For `update_available`, `different_version`, `local_ahead`, `stale`, or `locally_modified`, briefly show the upstream status and available change summary, then ask whether to keep the current version or update. Never overwrite local modifications or automatically update. After the user chooses the version, rerun with `--pin` and the same task directory. An approved update must be checked again from the updated checkout before pinning. For `unknown`, report the reason; if a local Git snapshot is available and the user chooses to proceed, pin it without claiming it is current. If the checker or Git checkout is unavailable, report that version verification is unavailable. On `task_version_changed`, stop using the changed Skill for the current task. Never delete or replace an existing task record to bypass this check.

# Scientific Computing Reproduction

This repository is a Skill-first computational math reproduction and tuning skill pack for coding agents. This file is a compatibility entrypoint for the shared Skill layer.

## Entry Point

For mathematical-visualization open [the visualization module](skills/visualization_skill/SKILL.md) directly. Preserve the domain, plotting data and axis units.

Start end-to-end work from:

```text
skills/computational_math_reproduction_workflow_skill/SKILL.md
```

Resolve either the public kebab-case `skill_name` or the existing underscore `name` with `python3 -m skills.registry <name>`; both point to the same directory. Use `skills/registry.yaml` to route to domain, runtime, environment, diagnosis, tuning, visualization, review, and reporting Skills.

This root `SKILL.md` is not the workflow driver. It is a compatibility entrypoint for platforms that expect one top-level Skill file.

## Platform Adapters

| Platform | Adapter |
| --- | --- |
| Codex plugin | `.codex-plugin/plugin.json` |
| Codex local skills | `.codex/INSTALL.md` |
| Claude Code | `.claude-plugin/plugin.json`, `CLAUDE.md` |
| Cursor | `.cursor-plugin/plugin.json` |
| OpenCode | `.opencode/INSTALL.md` |
| Gemini CLI | `GEMINI.md` |
| Agent contract | `AGENTS.md` |

All adapters point back to the shared Skill layer under `skills/`. Do not fork workflow behavior into platform-specific files.

## Operating Boundary

- Keep durable artifacts under `outputs/{run_id}/`.
- Ask before consequential execution, source edits, dependency changes, long runs, tuning, or final conclusions.
- Use `matlab_runtime_skill` to pass MATLAB work to the external `matlab-runner`; keep reproduction decisions and result interpretation in this workflow.
- Use scripts and hooks only as optional helpers; they are not the workflow driver.
