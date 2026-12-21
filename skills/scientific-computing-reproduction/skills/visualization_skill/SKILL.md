---
name: visualization-skill
description: Plot mathematical functions, geometric sets, iteration paths, convergence and tuning data with explicit domains and scales.
---


## Skill Version Check

Before using this Skill for a research task, resolve this SKILL.md to its actual source file (follow installation symlinks). The shared checker is `../../../../scripts/check_skill_version.py` relative to this file's directory. Run it with Python 3.10+ and Git; use one absolute task-record directory outside the installed repository for the entire research task:

    python "<absolute checker path>" --skill "<absolute SKILL.md path>" --task-dir "<absolute task record directory>"

If `pinned=true`, use that version and keep it unchanged; repeat this check when reloading the Skill. For `update_available`, `different_version`, `local_ahead`, `stale`, or `locally_modified`, briefly show the upstream status and available change summary, then ask whether to keep the current version or update. Never overwrite local modifications or automatically update. After the user chooses the version, rerun with `--pin` and the same task directory. An approved update must be checked again from the updated checkout before pinning. For `unknown`, report the reason; if a local Git snapshot is available and the user chooses to proceed, pin it without claiming it is current. If the checker or Git checkout is unavailable, report that version verification is unavailable. On `task_version_changed`, stop using the changed Skill for the current task. Never delete or replace an existing task record to bypass this check.

# Visualization Skill

Generates SVG plots for convergence and tuning results.

For end-to-end computational math research-code reproduction workflows, this Skill should be selected by `computational_math_reproduction_workflow_skill` rather than used as the first entrypoint.

## Scripts

### mathematical-visualization

Record the function, domain, units, scale and sampling rule. Split curves at singularities, use equal axis units for Euclidean geometry and keep iteration order. Check extrema and invariants analytically. Identify samples outside the viewport. Do not infer convergence from an image. For measured data preserve source rows and distinguish missing, censored and zero values.

> Plot the level sets of (x²+4y²)/2 and overlay eight gradient steps from (2,1) at h=0.4.

Run `python3 skills/visualization_skill/scripts/level_path.py path.svg` from the public package with NumPy and Matplotlib. The y coordinate alternates in sign. Energy decreases at every step. At h=0.5 the y amplitude stays constant. The script checks both cases.

> 绘制 (x²+4y²)/2 的等高线，从 (2,1) 出发叠加步长 0.4 的八步梯度下降轨迹。

在公开包目录运行上面的命令。纵坐标交替变号，能量逐步下降。步长改为 0.5 后纵坐标绝对值保持不变，不能据此宣称迭代收敛。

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
