<div align="center">

# AI4Math · Computational Mathematics

Computational workflows for numerical evidence, symbolic structure, and
mathematical invariant computation.

[中文说明](README.zh-CN.md) · [Contributors](CONTRIBUTORS.md) · [Skill packages](#skill-packages) · [Installation](#installation) · [Quick start](#quick-start) · [Security model](#security-and-scope)

![version](https://img.shields.io/badge/version-0.1.0-blue)
![skills](https://img.shields.io/badge/skills-10-2ea44f)
![license](https://img.shields.io/badge/license-MIT-green)

</div>

<p align="center">
  If this project helps your work, please consider giving the repository a Star ⭐
  <a href="https://github.com/VeryMath/AI4Math-Computational-Mathematics"><img alt="GitHub stars" src="https://img.shields.io/github/stars/VeryMath/AI4Math-Computational-Mathematics?style=social"></a>
</p>

## Changelog
- **2026-12-27** — Index concentrations, rate measurements, repeated observations and sample-size terminology.
- **2026-12-27** — Add bilingual task discovery, individual preview versions, dependency-aware change reports and offline checks. See the [task catalog](scripts/skill-catalog.json) and [method versions](scripts/skill-version.json).
- **2026-12-21** — Add algorithm translation, numerical linear algebra, PDE verification and [trajectory plots](skills/scientific-computing-reproduction/skills/visualization_skill/SKILL.md).

- **2026-12-10** — Add a host-independent Skill Version Check Protocol with Git Tree SHA update checks, local-change protection, research task version records, and CI validation.

## What This Repository Is

This repository is the AI4Math home for computational mathematics skills. It
collects packages for turning mathematical objects, equations, data, or paper
excerpts into reviewed computational representations and reproducible evidence.

Use the root page as the public map, then open the package that matches your
task.

## Skill Packages

| Package | Use it for | Start here |
| --- | --- | --- |
| [example-lab](skills/example-lab/) | Explore positive, negative and boundary cases | [Hamilton cycles](skills/example-lab/README.md) |
| [model-formulation](skills/model-formulation/) | Decide which parameters observations identify | [Decay](skills/model-formulation/README.md) |
| [statistical-inference](skills/statistical-inference/) | Check sampling units and defensible inferences | [Paired observations](skills/statistical-inference/README.md) |
| [certified-computation](skills/certified-computation/) | Prepare and verify rational bounds | [Enclose √2](skills/certified-computation/README.md) |
| [algorithm-to-code](skills/algorithm-to-code/) | Translate update equations and compare traces | [ISTA](skills/algorithm-to-code/README.md) |
| [numerical-linear-algebra](skills/numerical-linear-algebra/) | Estimate numerical rank and solution sensitivity | [SVD](skills/numerical-linear-algebra/README.md) |
| [pde-solver](skills/pde-solver/) | Verify discretizations under refinement | [Poisson](skills/pde-solver/README.md) |
| [`invariant-computation`](skills/invariant-computation/) | Route and validate algebraic, topological, geometric, TDA, and certified numerical invariant computations. | [`README`](skills/invariant-computation/README.md) · [`SKILL`](skills/invariant-computation/SKILL.md) |
| [`least-squares`](skills/least-squares/) | Fit linear, polynomial, nonlinear, regularized, constrained, and Bayesian least-squares models. | [`README`](skills/least-squares/README.md) · [`SKILL`](skills/least-squares/SKILL.md) |
| [`scientific-computing-reproduction`](skills/scientific-computing-reproduction/) | Reproduce, diagnose, tune, visualize, and report computational mathematics research code with human approval checkpoints. | [`README`](skills/scientific-computing-reproduction/README.md) · [`SKILL`](skills/scientific-computing-reproduction/SKILL.md) |

## Installation

The recommended path is AI-assisted installation: ask your coding agent to clone or update this repository, read the Skill instructions, install the entrypoints, and verify discovery.

```text
Please install these AI4Math Skills for me.

Repository: https://github.com/VeryMath/AI4Math-Computational-Mathematics.git
Branch: main
Skill paths:
- skills/example-lab
- skills/model-formulation
- skills/statistical-inference
- skills/certified-computation
- skills/algorithm-to-code
- skills/numerical-linear-algebra
- skills/pde-solver
- skills/invariant-computation
- skills/least-squares
- skills/scientific-computing-reproduction

Steps:
1. Clone or update the repository locally.
2. Read README.md, SKILL.md, AGENTS.md if present, and each target Skill entrypoint.
3. If this environment supports local Skill discovery, link each directory that contains SKILL.md into the local skills directory.
4. Keep shared sibling support directories in place when a Skill depends on them.
5. Verify that the installed Skills are discoverable.
6. Tell me the installed paths, whether a restart is needed, and give me one test prompt.
```

Manual fallback for Codex-style local discovery:

```bash
git clone https://github.com/VeryMath/AI4Math-Computational-Mathematics.git
cd AI4Math-Computational-Mathematics
mkdir -p ~/.codex/skills
ln -s "$PWD/skills/example-lab" ~/.codex/skills/example-lab
ln -s "$PWD/skills/model-formulation" ~/.codex/skills/model-formulation
ln -s "$PWD/skills/statistical-inference" ~/.codex/skills/statistical-inference
ln -s "$PWD/skills/certified-computation" ~/.codex/skills/certified-computation
ln -s "$PWD/skills/algorithm-to-code" ~/.codex/skills/algorithm-to-code
ln -s "$PWD/skills/numerical-linear-algebra" ~/.codex/skills/numerical-linear-algebra
ln -s "$PWD/skills/pde-solver" ~/.codex/skills/pde-solver
ln -s "$PWD/skills/invariant-computation" ~/.codex/skills/invariant-computation
ln -s "$PWD/skills/least-squares" ~/.codex/skills/least-squares
ln -s "$PWD/skills/scientific-computing-reproduction" ~/.codex/skills/scientific-computing-reproduction
```

If your agent uses a different local Skill directory, replace `~/.codex/skills` with that configured path.

## Quick Start

Clone the repository and choose a package:

```bash
git clone https://github.com/VeryMath/AI4Math-Computational-Mathematics.git
cd AI4Math-Computational-Mathematics
```

For invariant workflows, start with:

```text
skills/invariant-computation/SKILL.md
```

For least-squares modeling, start with:

```text
skills/least-squares/SKILL.md
```

For scientific-computing reproduction and tuning, start with:

```text
skills/scientific-computing-reproduction/SKILL.md
```

## Repository Layout

Install `requirements-numerics.txt` in the test environment. Run `python -m unittest discover -s tests -p test_numerical_examples.py` for the numerical examples. The MATLAB check is documented in [algorithm-to-code](skills/algorithm-to-code/README.md).

The [router](SKILL.md) selects a package under [skills](skills/). Keep the full checkout when linking an entrypoint. The [version manifest](scripts/skill-version.json) lists source paths and shared dependencies.

Package-local examples are illustrative fixtures. Computation outputs,
environment caches, and large generated artifacts should stay outside git unless
they are intentionally curated examples.

## Validation

There is no root build step. Validate changed standard skill packages with the
local skill validator.

## Security and Scope

Do not commit private datasets, unpublished paper excerpts, solver credentials,
API keys, `.env` files, generated caches, or large local outputs. Public
examples should be source-attributed and safe to redistribute.


## Skill Version Check Protocol

Run `python3 scripts/check_skill_version.py --batch --offline` for a local inventory. Omit
`--offline` to compare with the configured upstream once per repository. To compare two
commits locally, use `python3 scripts/check_skill_version.py --report --base HEAD^1`.
Catalog changes alone keep the selected method. Verify protocol, method and dependency
changes separately. The [project version tool](https://github.com/VeryMath/AI4Math-MathTool)
supports isolated trials, exact project selections and task-specific restoration. Preview
entries require explicit selection. Each check lists its command. The trial record stores execution evidence.

For Co-Math, run `co-math skill-source add --repo /path/to/this/checkout` in the research
project and then `co-math suggest-skills --query "your research question"`. Direct use of a
package remains independent of Co-Math.

Codex, OpenCode, and other coding agents follow the version-check instructions in `SKILL.md` and run the shared checker on first use of a Skill in each research task. No Skillshare installation, agent plugin, or native hook configuration is required. This instruction-based protocol does not guarantee host-enforced invocation; report a version check only when the checker returns a result.

Keep the full Git checkout and existing linked installation. Run `scripts/check_skill_version.py` with Python 3.10+ and Git, passing `--skill` with the absolute SKILL.md path and `--task-dir` with a task record directory outside the installed repository. Checks only fetch Git objects; updates require approval and the selected version remains fixed during a task. Copies without Git history cannot establish a source version. Add one dated changelog sentence to every root README when changing Skills; CI verifies coverage and changelog entries.
