---
name: bug-repro
description: Turn a bug report into a minimal reproduction and a failing test, then propose a fix. Use when given a bug report, an issue, an error message or a crash to investigate.
---
Prove the bug exists before fixing it.

1. Read the report (issue via connector, pasted text, or a file). Write down: expected behavior, actual behavior, steps, environment, and any error or stack trace.
2. Find the relevant code. Start from the stack trace or the error message (grep for it), then follow the call path.
3. Reproduce it the smallest way you can: a unit test if the code is testable, otherwise a short script. Run it and confirm it fails the way the report says. If you can't reproduce it, stop and report what you tried and what extra information would help.
4. Find the root cause, not just where it crashes. Explain it in two or three sentences.
5. Write the fix, as small as possible, matching the code style around it.
6. Run the new test (it should pass now) and the existing tests near the change. Show both results.
7. Report: root cause, the fix (diff), the test, and anything related you noticed but didn't change.

Work on a new branch if the folder is a git repo. Don't push or open a PR unless the user asks.
