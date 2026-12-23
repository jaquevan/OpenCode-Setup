---
name: dev-handoff
description: Use to pause a project, summarize development progress, or resume on another computer.
---
For a handoff, record the goal, branch, short commit, uncommitted work,
key decisions, checks run, blockers and one concrete next step. Include
relative paths and commands, not credentials, logs or machine-specific paths.
Warn if work exists only locally. Return the note in chat unless asked to
save it. If asked to save a checkpoint, use project-notes and mark it
Checkpoint. On resume, use the latest checkpoint for this workspace only.
Compare it with current Git status and files before acting; call out drift.
If no note exists, reconstruct from the diff and mark assumptions.

Start the response with three lines: **Goal**, **Last confirmed**, and
**Do next** (one action, under five minutes if possible). Put any extra
context below. Don't restart a full planning session unless the goal changed.
