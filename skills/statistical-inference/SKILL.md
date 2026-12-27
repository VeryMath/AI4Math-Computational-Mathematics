---
name: statistical-inference
description: Audit what existing data can support. Define the estimand, sampling and independent units, handle repeated observations and selection, quantify uncertainty and sensitivity, and bound descriptive, predictive or causal claims.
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

1. State the question, target population, outcome, direction, unit, time window and estimand before computing. Distinguish mean change, probability of improvement, equivalence within a stated margin and improvement for every case. Give each claim its own test or counterexample.
2. Reconstruct sampling, assignment, exclusions, dependence, stopping, tuning and multiplicity from raw records. Identify the unit independently sampled or randomized. Keep paired observations together. A hundred measurements from one individual cannot supply a hundred independent individuals.
3. Reconcile expected and observed units and repeats. Count missing values by group and reason, including failures and timeouts. Check what a complete-pair analysis would target. If nonrandom absence is plausible, use defensible bounds or vary the missing outcomes explicitly. Never silently drop them.
4. Report unit-level effects with units and a transparent weighting rule. Choose uncertainty for the actual estimand and sampling mechanism. Resample independent clusters for clustered data when justified. For the [paired checker](scripts/paired.py), use [the input and interpretation guide](references/paired.md). It estimates conditional sign probability, with no interval for the mean.
5. Check sensitivity to influential units, ties, weighting, missingness, selection and alternative plausible assumptions. Keep tuned data descriptive. Reserve causal language for a specified intervention and defensible identification argument. Failure to reject a null cannot establish equivalence.
6. Return the source revision, counts, estimates, uncertainty and its assumptions, sensitivity, strongest supported wording and unresolved limitations. Separate a future design proposal from current evidence.

See the [English example](README.md) or [中文示例](README.zh-CN.md) for public tuning data.
