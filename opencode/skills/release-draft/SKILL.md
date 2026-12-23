---
name: release-draft
description: Draft commit messages, pull requests, changelogs or release notes from actual Git changes.
---
For a commit, inspect the staged diff; if empty, label any suggestion based
on unstaged work. Match the project's recent subject style. For a PR, compare
the current branch against the target merge base. For a release, confirm
the previous release tag and target ref; don't assume the latest tag belongs
to this package. If ambiguous, ask for the range.

Read the diff as well as commit subjects. Group changes by user impact,
combine duplicates, and distinguish breaking changes from fixes. Include
migration steps only when supported by the changes. Omit internal paths,
private links, secrets and author emails. For PRs give test evidence and
untested cases. Draft only; don't stage, tag, push or publish by default.
