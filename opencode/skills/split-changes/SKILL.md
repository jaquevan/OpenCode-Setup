---
name: split-changes
description: Use to organize mixed changes into small independently reviewable commits or pull requests.
---
Inventory the working tree and branch diff. Group by user-visible behavior,
keeping each change with its tests and docs. Separate mechanical edits only
when they can stand alone. Identify shared hunks and order dependencies.
Propose commit titles, file groups and a check for each. Do not rewrite
history or change staging when the request is only for a plan.
