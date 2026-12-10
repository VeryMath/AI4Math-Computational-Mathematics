---
name: report-generation-skill
description: This skill should be used when the user asks to generate a report, summarize results, write up findings, or create documentation for a computational math reproduction or tuning experiment.
---


## Skill Version Check

Before using this Skill for a research task, resolve this SKILL.md to its actual source file (follow installation symlinks). The shared checker is `../../../../scripts/check_skill_version.py` relative to this file's directory. Run it with Python 3.10+ and Git; use one absolute task-record directory outside the installed repository for the entire research task:

    python "<absolute checker path>" --skill "<absolute SKILL.md path>" --task-dir "<absolute task record directory>"

If `pinned=true`, use that version and keep it unchanged; repeat this check when reloading the Skill. For `update_available`, `different_version`, `local_ahead`, `stale`, or `locally_modified`, briefly show the upstream status and available change summary, then ask whether to keep the current version or update. Never overwrite local modifications or automatically update. After the user chooses the version, rerun with `--pin` and the same task directory. An approved update must be checked again from the updated checkout before pinning. For `unknown`, report the reason; if a local Git snapshot is available and the user chooses to proceed, pin it without claiming it is current. If the checker or Git checkout is unavailable, report that version verification is unavailable. On `task_version_changed`, stop using the changed Skill for the current task. Never delete or replace an existing task record to bypass this check.

# Report Generation Skill

Generates compact Markdown reports for the Skill-first Codex workflow.

For end-to-end computational math research-code reproduction workflows, this Skill should be selected by `computational_math_reproduction_workflow_skill` rather than used as the first entrypoint.

## Report Types

Four compact Markdown report types:

### 1. plan.md

```markdown
# Reproduction Plan

## Goal

## Selected Source

## Minimal Command To Run

## Expected Outputs

## Risks

## Approval Scope

Reply with approve / revise / reject / skip.
```

### 2. repair_plan.md

```markdown
# Repair Plan

## Failure Summary

## Evidence

## Proposed Minimal Repair

## Files To Modify

## What Will Not Be Changed

## Patch / Rollback Plan

Reply with approve / revise / reject / skip.
```

### 3. RUN_SUMMARY.md

```markdown
# Run Summary

## Status

## Source

## Commands Run

## Evidence

## Results

## Figures

## Patches

## Limitations

## Optional Tuning Recommendation
```

### 4. tuning/TUNING_SUMMARY.md

```markdown
# Tuning Summary

## Status

## Budget

## Search Method

## Best Parameters

## Baseline vs Best

## Evidence

## Limitations
```

## Workflow

1. Draft `plan.md` before execution when a durable plan is useful.
2. After reproduction, write `RUN_SUMMARY.md` with status, evidence, limits, and next options.
3. If tuning was approved and run, write `tuning/TUNING_SUMMARY.md`.
4. Ask the user if conclusions are acceptable or if sections need revision.

## Optional Helper

### report_writer
Input: `--run <path>` — run directory with execution logs, optional tuning outputs, and figures.

```bash
python -m skills.report_generation_skill.scripts.report_writer --run /path/to/output
```
