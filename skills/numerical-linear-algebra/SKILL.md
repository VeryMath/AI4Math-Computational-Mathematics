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
3. State the threshold and scaling used for numerical rank. Distinguish backward error from error against an independent reference. For clustered spectra compare invariant subspaces. Test a perturbation along a small singular direction.
4. Use [diagnose](scripts/diagnose.py) for modest dense real arrays. Return singular values, effective rank, tolerance, condition information and limitations. A truncated solve changes the effective model.

See [worked example](README.md) or [中文示例](README.zh-CN.md) for a reproducible check.
