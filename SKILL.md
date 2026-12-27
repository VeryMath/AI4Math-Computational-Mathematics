---
name: ai4math-computational-mathematics
description: Route AI4Math computational mathematics tasks to the appropriate bundled skill package.
---


## Skill Version Check

Before using this Skill for a research task, resolve this SKILL.md to its actual source file (follow installation symlinks). The shared checker is `scripts/check_skill_version.py` relative to this file's directory. Run it with Python 3.10+ and Git; use one absolute task-record directory outside the installed repository for the entire research task:

    python "<absolute checker path>" --skill "<absolute SKILL.md path>" --task-dir "<absolute task record directory>"

If `pinned=true`, use that version and keep it unchanged; repeat this check when reloading the Skill. For `update_available`, `different_version`, `local_ahead`, `stale`, or `locally_modified`, briefly show the upstream status and available change summary, then ask whether to keep the current version or update. Never overwrite local modifications or automatically update. After the user chooses the version, rerun with `--pin` and the same task directory. An approved update must be checked again from the updated checkout before pinning. For `unknown`, report the reason; if a local Git snapshot is available and the user chooses to proceed, pin it without claiming it is current. If the checker or Git checkout is unavailable, report that version verification is unavailable. On `task_version_changed`, stop using the changed Skill for the current task. Never delete or replace an existing task record to bypass this check.

# AI4Math Computational Mathematics

Use this repository as a routing layer for computational mathematics workflows.

## Packages

- [example-lab](skills/example-lab/SKILL.md) for families of examples, superfluous hypotheses and boundary cases.
- [model-formulation](skills/model-formulation/SKILL.md) for observables, competing mechanisms and identifiability.
- [statistical-inference](skills/statistical-inference/SKILL.md) for sampling units and scope of statistical inference.
- [certified-computation](skills/certified-computation/SKILL.md) for exact bounds with a separately checkable certificate.

- [algorithm-to-code](skills/algorithm-to-code/SKILL.md) for translating update equations and verifying traces.
- [numerical-linear-algebra](skills/numerical-linear-algebra/SKILL.md) for matrix diagnostics.
- [pde-solver](skills/pde-solver/SKILL.md) for PDE discretization and mesh checks.
- [Mathematical visualization](skills/scientific-computing-reproduction/skills/visualization_skill/SKILL.md) for level sets and trajectories.

- `skills/invariant-computation/`: route, compute, and validate algebraic,
  topological, geometric, TDA, and certified numerical invariants. Read its
  `SKILL.md`, README, and references before use.
- `skills/least-squares/`: least-squares regression, curve fitting, and
  parameter estimation. Read its `SKILL.md`, `README.md`, and examples before
  use.
- `skills/scientific-computing-reproduction/`: computational mathematics
  research-code reproduction, runtime planning, failure diagnosis, tuning,
  visualization, and evidence-backed reporting. Read its `SKILL.md`, README,
  and nested `skills/registry.yaml` before use.

Prefer package-local instructions over this router when running a concrete
workflow.
