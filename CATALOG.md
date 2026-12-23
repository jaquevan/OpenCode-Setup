# Helper catalog

[Quick start](README.md) · [Agents](opencode/agents) · [Skills](opencode/skills)

## Choose a workflow

Select **personal-orchestrator** for multi-step work. Example: “Finish the
settings form. Ask personal-ui to review the empty state, then prepare a PR
draft. Don't publish.” For a single task, name a skill directly in chat.

- **Start or resume** · `personal-planner` scopes work with `project-map`.
  Ask the primary agent to use `dev-handoff` and `project-notes` to save or
  recall a checkpoint. `finish-line` separates blockers from optional ideas.
- **Build and debug** · The primary agent implements and tests. `debug-local`
  isolates a failure. `split-changes` drafts commit boundaries.
- **Design** · `personal-ui` uses `ui-check` for visual and accessibility
  feedback. Pass a task and screenshot or relevant component paths.
- **Release** · `personal-release` uses `review-diff` and `release-draft`.
  The primary agent supplies Git ranges, diffs and test results.
- **Style** · Explicitly request `caveman` for a compressed answer.

Other specialists: `personal-architect` recommends boundaries, `personal-developer`
edits assigned files, `personal-reviewer` finds regressions, `personal-tester`
designs cases, `personal-documentation` drafts instructions and `personal-coach`
recommends a small next step. All specialists deny shell and delegation.
Only the developer allows editing; its file scope is a prompt instruction.
The orchestrator handles integration and verification.

## Commands and skills

- **Focus skills:** `resume`, `focus-mode`, `unstuck`, `parking-lot`,
  `brain-dump`, `daily-brief`, `ship-it`.
- **Conversation:** `/focus`, `/teach`, `/pair`, `/challenge`, `/normal`.
  These steer the current conversation, not application settings.
  `/caveman` applies to one response.
- **Build:** `/new-project`, `/prototype`, `/refactor`, `/test`, `/document`.
- **Deliver:** `/commit`, `/release`, `/deploy`. These prepare drafts or
  guidance; they do not authorize pushing, publishing or remote changes.

## Conventions

- **Agent = who.** Use `opencode/agents/personal-<role>.md`. Include a
  description, primary/subagent mode, scope, permissions, inputs and expected
  output. Add a specialist to the orchestrator's allowlist before using it.
- **Skill = how.** Use `opencode/skills/<kebab-case-id>/SKILL.md`. Match the
  folder ID and name, describe when to use it, define steps and finish criteria.
  Mark style switches explicit-only with `metadata.opencode/autoinvoke: false`.
- **Instructions = defaults.** Keep global preferences in `opencode/AGENTS.md`.
  Put project conventions in the project's own `AGENTS.md`. Use `.opencode/`
  inside a project for project-only agents and skills.
- **Settings = environment.** `cli.json` handles terminal appearance;
  `opencode.jsonc` handles runtime settings. Keep local paths, provider keys,
  personal notes and machine-specific overrides outside the starter kit.
- **Command = shortcut.** Put a Markdown prompt in `opencode/commands/<id>.md`.
  Include `$ARGUMENTS` for the request. Check for conflicts with client commands.
- **Adding helpers.** The installer discovers these folder patterns.
  Update this catalog and README counts.
  Preview with `--dry-run` before installing.
