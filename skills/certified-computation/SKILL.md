---
name: certified-computation
description: Turn an approximate mathematical answer into a replayable certificate. Specify the exact claim, isolate rounding and truncation, and check rational witnesses or rigorous enclosures for existence, uniqueness and error.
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

1. Freeze the mathematical statement independently of the proposed certificate. Record domains, units, exact inputs or input uncertainty, quantifiers, requested norm and error tolerance. Identify which parts require existence, uniqueness, feasibility, optimality or approximation.
2. Choose a sufficient condition for each part. For a rational candidate reconstruct then substitute exactly, including denominators and constraints. For a continuous scalar root use opposite endpoint signs or a zero endpoint, and a monotonicity argument for uniqueness. For a numerical residual derive a valid conditioning or inverse bound before claiming forward error.
3. Record every approximation, including input conversion, mesh, iteration, truncation, roundoff and any interval outward rounding. Keep uncertified terms explicit. A decimal approximation to an unknown input cannot supply an exact rational premise.
4. Produce the smallest witness and an independent replay using the fixed statement. Recompute decisive quantities from inputs. Try the wrong domain, an interval missing the root and a demand tighter than the enclosure. A failed sufficient test leaves the claim open unless there is separate disproof.
5. Return the exact proposition, assumptions, witness, check command, proof of sufficiency, rigorous bound and unverified scope. Distinguish a checked computation from a formal proof in a proof assistant.

For positive rational square roots [generate an interval](scripts/enclose.py).
The [standalone verifier](scripts/verify.py) also accepts other univariate
rational polynomials. Read the [English example](README.md) or [中文示例](README.zh-CN.md)
for the input format and strict derivative condition.

The optional [Lean 4 example](examples/SqrtTwo.lean) checks the scaled integer inequalities
for the supplied √2 certificate and rules out an exact root on that grid. Verify the constants
against the JSON inputs. The real-root existence and uniqueness arguments remain separate.
