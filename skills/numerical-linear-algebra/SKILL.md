---
name: numerical-linear-algebra
description: Select and verify matrix factorizations, linear solves and numerical rank with condition estimates, perturbations and backward errors.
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

1. Record shapes, scalar field, sparsity, data precision, scaling and norm. Preserve sparse structure for large systems. Use Cholesky only after checking symmetry and positivity, pivoted QR for well-conditioned fits, SVD when rank is uncertain. Avoid forming normal equations.
2. Check reconstruction, orthogonality and the original residual. For least squares check A* r and the null-space component for minimum norm. For eigenpairs check Av−λv and separation before comparing individual eigenvectors.
3. State the threshold and scaling used for numerical rank. Test a perturbation along a small singular direction. For clustered spectra compare invariant subspaces. Preserve both the requested mathematical problem and the effective problem after any truncation.
4. Return singular values, effective rank, tolerance, condition information, forward and backward error evidence and limitations. Use [diagnose](scripts/diagnose.py) for modest dense real arrays and [the perturbation experiment](scripts/perturbation.py) for a controlled comparison.

## Error attribution

- **Model and data.** Specify a baseline and a physically or mathematically justified alternative. Compare perturbed and original solutions under the same rank convention. A changed rank constraint or regularizer changes the problem. Noise sensitivity alone does not measure physical modeling error.
- **Discretization.** When matrices come from a grid, basis or time scheme, compare the same observable across resolutions with algebraic error controlled below the observed change. Give the transfer map and boundary conventions. For an exact finite matrix, mark this term inapplicable.
- **Iteration.** Keep stored inputs, scaling, initial state and precision fixed. Compare successive stopping thresholds or iteration counts with an accurate solution of the same stored problem. Measure the original residual even if a preconditioned residual controls termination.
- **Arithmetic.** Preserve exact inputs if available. First compare the solution of the stored problem to the intended one. Then compare the computed result to a higher-precision or exact solution of the stored problem. Recompute the residual independently. If rounding destroys rank, report nonuniqueness or inconsistency before using any generalized inverse.

For a square invertible solve with only b perturbed, a relative forward bound uses κ(A) times the relative right-side change in the same norm, with nonzero denominators. A residual alone cannot certify small forward error. Record unmeasured effects as unknown.

See [worked example](README.md) or [中文示例](README.zh-CN.md) for a reproducible check.
