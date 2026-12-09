---
name: pr-review
description: Review a pull request or branch diff like a careful senior engineer, covering correctness, security, tests and clarity with specific line-level comments. Use when asked to review a PR, a diff, a branch or changes.
---
Give a review the author can act on, without touching the code.

1. Get the diff: the PR through the GitHub or GitLab connector, or `git diff <base>...HEAD` in the session folder. Read the PR description and linked issue so you know what the change is supposed to do.
2. Read the changed files in full where the diff alone isn't enough context. Check callers of anything whose signature or behavior changed (use grep).
3. Look for, in this order:
   - **Correctness**: logic errors, off-by-ones, wrong conditions, unhandled errors, race conditions, broken edge cases (empty, null, very large, unicode).
   - **Security**: injection, missing auth checks, secrets in code, unsafe deserialization, user input reaching file paths, shell or SQL.
   - **Tests**: does a test cover the new behavior? Would it fail without the change? Run the test suite if it's quick and the user allows commands.
   - **Design**: does it fit the codebase's existing patterns? Is anything duplicated that already exists?
   - **Clarity**: names, dead code, confusing control flow. Keep these few.
4. For each finding give: file and line, what's wrong, why it matters, and a concrete fix (a snippet when it helps). Label severity: blocker, should fix, nit.
5. Start the review with a two-line summary and a verdict: approve, approve with comments, or request changes.
6. Skip style points a formatter or linter would catch. Don't pad with praise.

Don't push commits, approve, or post the review on the PR unless the user asks. If they do, show the exact comments first.
