# Skills

Drop-in skills for OpenWorker. Each is one `SKILL.md`. The coworker only reads the full instructions when a task matches the description, so adding a bunch doesn't slow anything down.

| Skill | Use it for |
| --- | --- |
| [weekly-status](weekly-status/SKILL.md) | A weekly update from commits, tickets, docs and calendar |
| [daily-standup](daily-standup/SKILL.md) | Yesterday, today, blockers, in ten seconds |
| [meeting-prep](meeting-prep/SKILL.md) | A one-page brief on who's in the meeting and what's open |
| [meeting-notes](meeting-notes/SKILL.md) | Transcript or rough notes to decisions, owners and a follow-up email |
| [inbox-triage](inbox-triage/SKILL.md) | Sort email into reply, decide, read later, ignore, with drafts |
| [research-brief](research-brief/SKILL.md) | A sourced answer with links and what's uncertain |
| [decision-brief](decision-brief/SKILL.md) | Compare quotes, vendors, tools or plans and pick one |
| [folder-tidy](folder-tidy/SKILL.md) | Organize a messy folder with a plan, a log and an undo script |
| [data-cleanup](data-cleanup/SKILL.md) | Fix a messy CSV or spreadsheet and explain every change |
| [release-notes](release-notes/SKILL.md) | Release notes and a changelog entry from git history |
| [pr-review](pr-review/SKILL.md) | Line-level code review with severities and fixes |
| [bug-repro](bug-repro/SKILL.md) | Bug report to failing test to minimal fix |

## Install one

**Import:** open the skill's `SKILL.md` here, click **Download raw file**, then in OpenWorker go to **Settings → Skills → Import a file** and pick it. You'll see the full instructions before it installs.

**Drop it in:** copy the skill's folder into

- `~/.config/coworker/skills/` on macOS and Linux
- `%APPDATA%\coworker\skills\` on Windows
- `<your project>/.coworker/skills/` to share it with everyone who works in that repo

**All of them at once (macOS, Linux):**

```sh
git clone --depth 1 https://github.com/masonarcieri/awesome-openworker
mkdir -p ~/.config/coworker/skills
for d in awesome-openworker/skills/*/; do cp -R "${d%/}" ~/.config/coworker/skills/; done
```

**All of them at once (Windows, PowerShell):**

```powershell
git clone --depth 1 https://github.com/masonarcieri/awesome-openworker
New-Item -ItemType Directory -Force "$env:APPDATA\coworker\skills" | Out-Null
Get-ChildItem awesome-openworker\skills -Directory | Copy-Item -Destination "$env:APPDATA\coworker\skills" -Recurse -Force
```

New skills show up in new conversations.

## Notes

- They work with the default OpenWorker coworker and with the [coworkers](../coworkers) in this repo.
- They use whatever's connected and say what's missing instead of failing. Inbox triage needs Gmail, Outlook or IMAP; meeting prep needs a calendar; release notes and PR review need a git repo.
- None of them send, post or delete on their own. They draft and ask.
- They follow the [SKILL.md format OpenWorker reads](../guides/write-a-skill.md#what-openworker-actually-reads), which is also valid for Claude.

Want to add one? See [contributing](../contributing.md).
