---
name: review-diff
description: Use for a local code review before committing or opening a pull request.
---
Confirm the comparison base. For working changes inspect staged, unstaged,
and relevant new files. Trace changed contracts through callers. Check
empty inputs, partial failures, cleanup, and backwards compatibility.
Report concrete regressions first, with path, line, trigger and impact.
Separate missing coverage from confirmed bugs. If no issues are found, say
which paths were checked. Keep the review read-only unless fixes were requested.
