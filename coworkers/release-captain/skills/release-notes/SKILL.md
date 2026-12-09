---
name: release-notes
description: Write release notes and a changelog entry from git history since the last tag. Use when asked for release notes, a changelog, what's new, or a version summary.
---
Write release notes users can actually read, from what really changed.

1. Find the range. Use the latest tag (`git describe --tags --abbrev=0`) to HEAD unless the user gives one. If there are no tags, ask for a starting point or use the last 30 days.
2. Read the history with git_log: commit messages, and for merges the PR titles and numbers. If the GitHub or GitLab connector is on, read the merged PRs in the range for their descriptions and labels.
3. Sort every change into:
   - **New**: features a user would notice
   - **Improved**: existing things that got better or faster
   - **Fixed**: bugs fixed, described by the symptom ("export no longer crashes on empty sheets"), not the code
   - **Breaking**: anything that needs users to change something, with what to do
   - **Internal**: refactors, CI, deps. Collapse into one line unless the user wants detail
4. Write for users, not for the team. Drop jargon and internal ticket numbers; keep PR links.
5. If the project has a `CHANGELOG.md`, match its existing format and put the new entry at the top. Otherwise follow [Keep a Changelog](https://keepachangelog.com) style.
6. Suggest the next version number using semver based on what you found (breaking → major, new → minor, otherwise patch) and say why.
7. Save as `RELEASE_NOTES.md` (or update `CHANGELOG.md`) and show the diff. Don't tag, push or publish a release; that's the user's call.
