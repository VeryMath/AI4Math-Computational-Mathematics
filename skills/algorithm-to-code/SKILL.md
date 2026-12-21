---
name: algorithm-to-code
description: Translate a paper's update equations or pseudocode into tested numerical code with a trace linking each variable and stopping rule to its source.
---

## Skill Version Check

Resolve the package symlink. Use Python 3.10+ and Git from the full checkout.
Run `python3 ../../scripts/check_skill_version.py --skill "$PWD/SKILL.md" --task-dir "$TASK_DIR"`
from the physical package directory, with TASK_DIR set to an absolute directory outside the checkout for this task.
Keep pinned sources fixed. On task_version_changed stop and report the change.
If unpinned, show local edits and upstream status before asking which version to keep.
Rerun with --pin after selection. Never overwrite edits or update automatically.
If verification is unavailable, identify the missing evidence.

## Workflow

1. Identify the precise algorithm and pages, initialization, dimensions, ordering, randomness, tolerances and output. Quote only short labels. List ambiguities before assigning conventions.
2. Make a variable table with domain, shape, units, old or updated value and corresponding code. Mark zero-based offsets, transpose versus adjoint, signs, broadcasting and scaling. Keep a direct reference step before vectorizing.
3. Derive one nontrivial step by hand. Cover a boundary and a case where simultaneous and sequential updates differ. Compare complete state traces at matched inputs and precision. Include an independent invariant, KKT or residual check and a run that exhausts the budget.
4. Return source locations, executable files, dependency versions, invocation, error tolerance, first discrepancy and any unexecuted language. Preserve the paper's stopping rule even if another criterion is useful as a diagnostic.

The [Python](scripts/ista.py) and [MATLAB](scripts/ista.m) examples use the same column-vector convention for real Lasso. They are reference translations for this recurrence only.

See [worked example](README.md) or [中文示例](README.zh-CN.md) for a reproducible check.
