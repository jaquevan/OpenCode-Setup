---
name: ui-check
description: Review a screen or component for visual hierarchy, responsive design and accessibility.
---
Identify the primary task and whether the evidence is a screenshot, source,
or a running UI. Check if the next action is visible, labels are specific,
and loading, empty, error and success states explain what to do.

In a running UI, try keyboard-only completion, visible focus, dialog escape
and focus return. Check control names, error associations, status updates,
200% zoom and reflow at 320 CSS pixels. Check text contrast (4.5:1 for
normal text, 3:1 for large) and non-color cues. Never claim keyboard or
screen-reader verification from a screenshot.

Report task blockers first. Give the affected control, evidence, smallest
fix and a retest step. Separate unverified checks from failures. Avoid
declaring conformance from a spot check.
