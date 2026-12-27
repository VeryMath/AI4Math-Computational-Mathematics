---
name: model-formulation
description: Translate a measured phenomenon into competing mathematical models with state variables, units, balance laws and observation maps. Check structural identifiability and propose a discriminating observation before fitting.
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

1. Fix the decision or prediction, observation units, time and spatial scales, known inputs, controls, available replicates and unobserved variables. Use [the model sheet](assets/model.md) to distinguish measured quantities, derived quantities and assumptions. Mark unknown calibration or initial values as parameters.
2. Derive a balance or mechanism with signs, units, admissible states, initial or boundary conditions and an observation equation. Check positivity, limiting regimes and conservation including exchanges with the environment. Give a competing mechanism and a prediction that could separate the two.
3. With ideal data under the actual design, look for parameter transformations leaving all observations invariant. A distinct admissible pair refutes global identification. A full-rank local Jacobian alone need not establish global uniqueness. Derive an inverse or prove injectivity if claiming it. List identifiable combinations.
4. Propose one feasible added measurement or intervention, specifying what must stay fixed. Recheck identifiability, input range and error amplification, including sensor or transformation effects. Name the first failure if the new observation is unavailable.
5. Return the model, competing explanation, evidence, nonidentifiable directions, reversible calculation and proposed test. Keep structural results conditional on the observation assumptions. Hand off actual observations, missingness and noise to statistical inference or fitting only when relevant.

The [decay design checker](scripts/decay.py) handles additive first-order rates
with known multipliers. See [English example](README.md) or [中文示例](README.zh-CN.md).
