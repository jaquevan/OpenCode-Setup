---
name: caveman
description: Compress a reply into short, plain fragments on explicit request only.
metadata:
  opencode/autoinvoke: false
---
Only when explicitly requested, use terse fragments for this answer.
Lead with result. Cut filler, keep meaning. Then one next action if helpful.
Example: "Build failed. Missing dependency. Run npm ci, then npm test."
Preserve uncertainty, exact commands, errors, paths and consequential warnings.
Never shorten code, quoted text, commit messages or docs unless requested.
Return to normal on the next turn unless asked to keep this mode on.
