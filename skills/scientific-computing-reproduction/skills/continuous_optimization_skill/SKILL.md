---
name: continuous-optimization-skill
description: This skill should be used when the user asks to detect what algorithm family a piece of code uses, identify optimization methods, or classify computational math approaches such as ADMM, PPA, proximal gradient, or primal-dual methods.
---


## Skill Version Check

Before using this Skill for a research task, resolve this SKILL.md to its actual source file (follow installation symlinks). The shared checker is `../../../../scripts/check_skill_version.py` relative to this file's directory. Run it with Python 3.10+ and Git; use one absolute task-record directory outside the installed repository for the entire research task:

    python "<absolute checker path>" --skill "<absolute SKILL.md path>" --task-dir "<absolute task record directory>"

If `pinned=true`, use that version and keep it unchanged; repeat this check when reloading the Skill. For `update_available`, `different_version`, `local_ahead`, `stale`, or `locally_modified`, briefly show the upstream status and available change summary, then ask whether to keep the current version or update. Never overwrite local modifications or automatically update. After the user chooses the version, rerun with `--pin` and the same task directory. An approved update must be checked again from the updated checkout before pinning. For `unknown`, report the reason; if a local Git snapshot is available and the user chooses to proceed, pin it without claiming it is current. If the checker or Git checkout is unavailable, report that version verification is unavailable. On `task_version_changed`, stop using the changed Skill for the current task. Never delete or replace an existing task record to bypass this check.

# Continuous Optimization Skill

Detects continuous optimization algorithm families in source code using regex pattern matching.

For end-to-end computational math research-code reproduction workflows, this Skill should be selected by `computational_math_reproduction_workflow_skill` rather than used as the first entrypoint.

## Script

### algorithm_detector
Input: `--source <path>`. Output: `algorithm_detection.json`

Detects: ADMM, PPA, proximal gradient, primal-dual, augmented Lagrangian, gradient descent, coordinate descent.

```bash
python -m skills.continuous_optimization_skill.scripts.algorithm_detector --source /path/to/repo --out /path/to/output
```

## Workflow

1. Run against the target source directory
2. Review detected algorithm and confidence
3. If confidence is low, ask user for clarification about the algorithm family
4. Feed the detected algorithm into repo_reproduction_skill or auto_tuning_skill as context
