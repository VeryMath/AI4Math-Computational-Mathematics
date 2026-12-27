---
name: pde-solver
description: Discretize and verify boundary or initial value PDEs. Use mesh, time-step, solver and precision studies to separate modeling changes, discretization error and numerical error.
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
3. Fix a physical quantity, norm, comparison location and final time. Check boundary mismatch and the original discrete equation. Use analytic, manufactured or independently resolved references. At common points on at least three nested grids report log(error ratio)/log(mesh ratio). For nonsmooth data justify the norm and expected order.
4. Separate the error sources below. Keep comparison inputs, changed variable, reference and remaining confounders beside each estimate. Where a component cannot be identified, mark it unknown. Return the commands, values, observed orders and any instability or stagnation.

## Error sources

- **Model.** Compare to a validated reference or independent observation with uncertainty. A controlled coefficient or boundary change measures sensitivity only. A manufactured solution checks the chosen equation.
- **Discretization.** Compare the spatially discrete evolution to the continuum at fixed time, then the time scheme to the spatially discrete evolution. If no such reference exists, reduce the competing error below the scale being measured and demonstrate this with an extra run. Do not infer an order from a plateau or cancellation.
- **Iteration.** Hold grid, time step and precision fixed. Tighten stopping tolerances or increase sweeps, check all step residuals and compare with a direct solve when feasible. Relate residual to solution error only with a stability or inverse estimate.
- **Arithmetic.** Hold algorithm and iteration count fixed. Change precision and recompute sensitive quantities independently. Record initialization, coefficients, storage and summation effects. Label differences to a finite-precision reference as estimates.

Use [Poisson](scripts/poisson.py) for a square with Dirichlet data.
For a time-dependent study use [the heat experiment](scripts/heat_budget.py)
and [the reference derivation](references/heat.md).

See [worked example](README.md) or [中文示例](README.zh-CN.md) for a reproducible check.
