---
name: visualization-skill
description: This skill should be used when the user asks to plot results, visualize convergence, generate charts, or create figures for optimization algorithms and tuning experiments.
---


## Skill Version Check

Before using this Skill for a research task, resolve this SKILL.md to its actual source file (follow installation symlinks). The shared checker is `../../../../scripts/check_skill_version.py` relative to this file's directory. Run it with Python 3.10+ and Git; use one absolute task-record directory outside the installed repository for the entire research task:

    python "<absolute checker path>" --skill "<absolute SKILL.md path>" --task-dir "<absolute task record directory>"

If `pinned=true`, use that version and keep it unchanged; repeat this check when reloading the Skill. For `update_available`, `different_version`, `local_ahead`, `stale`, or `locally_modified`, briefly show the upstream status and available change summary, then ask whether to keep the current version or update. Never overwrite local modifications or automatically update. After the user chooses the version, rerun with `--pin` and the same task directory. An approved update must be checked again from the updated checkout before pinning. For `unknown`, report the reason; if a local Git snapshot is available and the user chooses to proceed, pin it without claiming it is current. If the checker or Git checkout is unavailable, report that version verification is unavailable. On `task_version_changed`, stop using the changed Skill for the current task. Never delete or replace an existing task record to bypass this check.

# Visualization Skill

Generates SVG plots for convergence and tuning results.

For end-to-end computational math research-code reproduction workflows, this Skill should be selected by `computational_math_reproduction_workflow_skill` rather than used as the first entrypoint.

## Scripts

### convergence_plotter
Input: `--convergence-csv <path>`. Output: SVG files under `figures/`

```bash
python -m skills.visualization_skill.scripts.convergence_plotter --convergence-csv convergence.csv --out /path/to/output
```

### tuning_plotter
Input: `--tuning-csv <path>`. Output: SVG files under `tuning/tuning_figures/` for approved tuning runs, or another agent-selected figure directory for one-off plotting.

```bash
python -m skills.visualization_skill.scripts.tuning_plotter --tuning-csv tuning_results.csv --out /path/to/output
```

## Workflow

1. After running experiments or tuning, generate convergence plots
2. Present figures to user
3. Ask if user wants different metrics visualized
