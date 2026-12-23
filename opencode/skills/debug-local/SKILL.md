---
name: debug-local
description: Use to reproduce and fix a local bug, broken build, or failing test.
---
Capture expected versus actual behavior, versions, and the smallest failing
command. Distinguish the first relevant failure from downstream errors.
Form a hypothesis and identify an observation that would disprove it.
Change one variable at a time. Once isolated, fix the cause and rerun the
original reproduction plus a neighboring case. Add a regression test when
it captures a durable behavior. If blocked, report the next useful observation.
