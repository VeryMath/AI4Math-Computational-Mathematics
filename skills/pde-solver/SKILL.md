---
name: pde-solver
description: Discretize and verify boundary or initial value PDEs with mesh refinement, consistency checks and manufactured solutions.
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

1. State the differential operator with signs, domain, dimensions, coefficient regularity, source, initial data and boundary types. For pure Neumann Poisson, check compatibility and fix a gauge. State any assumed units.
2. Choose a grid or weak space, write the stencil or bilinear form and show how each boundary term enters. For time stepping give stability restrictions and separate temporal and spatial refinement.
3. Check the linear solve residual and boundary mismatch. Use an independent analytic solution or manufactured source, report error norms on at least three nested grids and estimate log(error ratio)/log(mesh ratio). For nonsmooth data justify the norm and expected order.
4. Return reproducible solver inputs, table of mesh sizes, residuals, errors and observed orders. Residual alone cannot establish convergence. [Poisson reference](scripts/poisson.py) covers a square with uniform spacing and Dirichlet data only.

See [worked example](README.md) or [中文示例](README.zh-CN.md) for a reproducible check.
