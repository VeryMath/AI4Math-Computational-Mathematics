---
name: example-lab
description: Build reusable mathematical example families, vary one assumption, and find positive, boundary and minimal separating cases under a specified equivalence and search budget. Includes exact small graph checks.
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

1. Write the object universe, admissibility predicates, desired properties, equality or equivalence, size ordering and budget. Test that each property survives the proposed equivalence before merging objects. When labels matter, retain labeled instances.
2. Select a constructive family or enumerator. Include an object satisfying the hypotheses and conclusion, an admissible separator if one exists, a case outside the hypotheses, and boundary parameters. Keep infeasible cells and unsearched cells distinct. For a single conjecture requiring refutation, pass the precise witness to counterexample-search if available.
3. Save a reconstructible object, parameter values or seed, generator version, checked premises, each predicate and evidence. Recompute the decisive predicate by a separate method. A heuristic search miss means unknown. Claim minimality only after covering every smaller admissible class.
4. Use missed examples to vary a family parameter. Supply a proof for any extension beyond enumeration, and test a fresh boundary where proposed rules fail. Distinguish cases used to derive a rule from later checks. Return the family, separating table, execution command, finite limits and an unresolved question.

For graphs see [generation and the family proof](references/graph-family.md)
and [the exact checker](scripts/graphs.py). See the [English example](README.md)
or [中文示例](README.zh-CN.md) for the difference between a cycle and a spanning cycle.
