---
name: algorithm-discovery-skill
description: This skill should be used when the user asks to search for external algorithms, find related implementations, discover alternative approaches, or look up papers and code for computational math optimization methods.
---


## Skill Version Check

Before using this Skill for a research task, resolve this SKILL.md to its actual source file (follow installation symlinks). The shared checker is `../../../../scripts/check_skill_version.py` relative to this file's directory. Run it with Python 3.10+ and Git; use one absolute task-record directory outside the installed repository for the entire research task:

    python "<absolute checker path>" --skill "<absolute SKILL.md path>" --task-dir "<absolute task record directory>"

If `pinned=true`, use that version and keep it unchanged; repeat this check when reloading the Skill. For `update_available`, `different_version`, `local_ahead`, `stale`, or `locally_modified`, briefly show the upstream status and available change summary, then ask whether to keep the current version or update. Never overwrite local modifications or automatically update. After the user chooses the version, rerun with `--pin` and the same task directory. An approved update must be checked again from the updated checkout before pinning. For `unknown`, report the reason; if a local Git snapshot is available and the user chooses to proceed, pin it without claiming it is current. If the checker or Git checkout is unavailable, report that version verification is unavailable. On `task_version_changed`, stop using the changed Skill for the current task. Never delete or replace an existing task record to bypass this check.

# Algorithm Discovery Skill

Use this Skill when Codex needs to search external sources such as papers, project pages, and GitHub repositories for algorithm implementations relevant to a computational math task.

For end-to-end computational math research-code reproduction workflows, this Skill should be selected by `computational_math_reproduction_workflow_skill` rather than used as the first entrypoint.

## Codex-Native Workflow

1. Restate the problem type, algorithm family, target metrics, and implementation constraints from the user goal or existing reproduction evidence.
2. Search with Codex-native browser, web, or GitHub tools first.
3. Rank candidates by algorithm match, runnable code availability, license or access risk, likely entrypoints, dependencies, and expected reproduction effort.
4. Write compact candidate notes under the run directory when durable evidence is useful.
5. Present ranked candidates to the human and wait for selection before fetching, cloning, or executing any external source.

## Optional Helper

`skills/algorithm_discovery_skill/scripts/external_search.py` is an optional helper for structured persistence or batch querying. It is not a workflow driver.

The helper can write `algorithm_candidates.json` with ranked candidates when Codex already has a structured task description and wants a repeatable artifact. Prefer native search in conversation unless the helper makes the evidence easier to reproduce.
