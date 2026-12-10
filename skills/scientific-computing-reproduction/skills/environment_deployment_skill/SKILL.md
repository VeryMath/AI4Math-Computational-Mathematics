---
name: environment-deployment-skill
description: This skill should be used when the user asks to set up an environment, check dependencies, prepare deployment, or analyze how to run code in a specific computational environment.
---


## Skill Version Check

Before using this Skill for a research task, resolve this SKILL.md to its actual source file (follow installation symlinks). The shared checker is `../../../../scripts/check_skill_version.py` relative to this file's directory. Run it with Python 3.10+ and Git; use one absolute task-record directory outside the installed repository for the entire research task:

    python "<absolute checker path>" --skill "<absolute SKILL.md path>" --task-dir "<absolute task record directory>"

If `pinned=true`, use that version and keep it unchanged; repeat this check when reloading the Skill. For `update_available`, `different_version`, `local_ahead`, `stale`, or `locally_modified`, briefly show the upstream status and available change summary, then ask whether to keep the current version or update. Never overwrite local modifications or automatically update. After the user chooses the version, rerun with `--pin` and the same task directory. An approved update must be checked again from the updated checkout before pinning. For `unknown`, report the reason; if a local Git snapshot is available and the user chooses to proceed, pin it without claiming it is current. If the checker or Git checkout is unavailable, report that version verification is unavailable. On `task_version_changed`, stop using the changed Skill for the current task. Never delete or replace an existing task record to bypass this check.

# Environment Deployment Skill

Analyzes a repository's dependencies and recommends a deployment strategy.

For end-to-end computational math research-code reproduction workflows, this Skill should be selected by `computational_math_reproduction_workflow_skill` rather than used as the first entrypoint.

## Script

### environment_reporter
Input: `--source <path>`, `--out <path>`, `--run-role <controller|reproduction>`
- `controller`: uses shared `ai4math` conda environment
- `reproduction`: uses isolated venv

Output: `deployment_plan.json` and `environment_report.md`

```bash
python -m skills.environment_deployment_skill.scripts.environment_reporter --source /path/to/repo --out /path/to/output --run-role controller
```

## Workflow

1. Run against the source repository
2. Review deployment plan and warnings
3. Ask user to confirm or adjust the deployment strategy
4. Propose installation commands for user approval
