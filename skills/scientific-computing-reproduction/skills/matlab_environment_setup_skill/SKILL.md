---
name: matlab-environment-setup-skill
description: Use when the user requests MATLAB or MATLAB MCP environment configuration for reproduction through the shared matlab-runner skill.
---


## Skill Version Check

Before using this Skill for a research task, resolve this SKILL.md to its actual source file (follow installation symlinks). The shared checker is `../../../../scripts/check_skill_version.py` relative to this file's directory. Run it with Python 3.10+ and Git; use one absolute task-record directory outside the installed repository for the entire research task:

    python "<absolute checker path>" --skill "<absolute SKILL.md path>" --task-dir "<absolute task record directory>"

If `pinned=true`, use that version and keep it unchanged; repeat this check when reloading the Skill. For `update_available`, `different_version`, `local_ahead`, `stale`, or `locally_modified`, briefly show the upstream status and available change summary, then ask whether to keep the current version or update. Never overwrite local modifications or automatically update. After the user chooses the version, rerun with `--pin` and the same task directory. An approved update must be checked again from the updated checkout before pinning. For `unknown`, report the reason; if a local Git snapshot is available and the user chooses to proceed, pin it without claiming it is current. If the checker or Git checkout is unavailable, report that version verification is unavailable. On `task_version_changed`, stop using the changed Skill for the current task. Never delete or replace an existing task record to bypass this check.

# MATLAB Environment Setup

Configure MATLAB access only when the user requests setup. Ordinary MATLAB
inspection and execution go through `matlab_runtime_skill` to the shared
[matlab-runner](https://github.com/VeryMath/AI4Math-MathTool/tree/main/skills/matlab-runner).

1. Identify the agent host, requested MATLAB installation, and concrete setup
   problem. Read the installed runner's `references/client-setup.md` for its
   current setup guidance; keep platform-specific commands there.
2. During this requested setup task, inspect only the relevant installation
   paths and visible environment variables. The optional
   `scripts/detect_matlab_environment.py` reports these local signals; it cannot
   establish whether the host exposes MATLAB MCP tools.
3. Configure the requested installation or MCP connection using the host's
   supported method and the user's existing authorization. Do not infer MATLAB
   execution availability from an executable on PATH or substitute Octave.
4. Return to `matlab_runtime_skill` and let `matlab-runner` inspect the host's
   actual MCP capabilities and perform the requested MATLAB work. Report any
   unresolved installation, connection, toolbox, or license issue.

Do not run repository code or duplicate the runner's execution checks in this
setup module. See [setup context](references/INDEX.md).
