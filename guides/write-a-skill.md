# Write a skill

A skill is a folder with a `SKILL.md` in it: a name, a one-line description, and instructions. OpenWorker only puts the name and description in the model's context. When a task matches, the coworker calls `load_skill` and reads the full instructions then. So you can have dozens of skills installed without bloating every prompt.

It's the same format Claude uses, so a lot of skills written for Claude work here too.

```text
weekly-status/
├── SKILL.md
└── template.md        (optional extra files the instructions can point to)
```

```markdown
---
name: weekly-status
description: Write a weekly status update from this week's commits, tickets and calendar. Use when asked for a status update, weekly report or "what did I do this week".
---
Build a weekly status update the reader can skim in under a minute.

1. Work out the date range. Default to Monday through today.
2. Gather what happened ...
```

## What OpenWorker actually reads

OpenWorker's skill parser is simpler than a full YAML parser. It reads the frontmatter one line at a time as `key: value`. That has consequences:

- **Keep `description` on one line.** A folded or multi-line description (`description: >` followed by indented lines) ends up as just `>`.
- **Don't quote values.** `description: "Writes reports"` keeps the quote marks as part of the text.
- **`name`** becomes the folder name on import: letters, digits, `.`, `_` and `-`, starting with a letter or digit, up to 64 characters. If you leave it out, the folder name is used.
- **`allowed-tools`** is optional, comma-separated on one line.
- Any other keys (`license`, `version`...) are ignored, which is fine.

## The description does the heavy lifting

The model decides whether to load a skill from its description alone. Write it like a trigger:

- Bad: `description: Status helper`
- Good: `description: Write a weekly status update from this week's commits, tickets and calendar. Use when asked for a status update, weekly report or "what did I do this week".`

Say what it does and when to use it, with the words people actually type.

## Writing the instructions

- **Numbered steps.** The coworker follows them in order and the progress list maps onto them.
- **Say where the output goes and what it looks like.** "Save as `status-YYYY-MM-DD.md`, under 300 words, sections X, Y, Z."
- **Say what not to do.** "Never send it. Show the draft and ask."
- **Handle the missing-input case.** "If GitHub isn't connected, say so and continue with what you have."
- **Keep it short.** If a skill passes a couple hundred lines, split it or move reference material into extra files the instructions point to.

The built-in security skills are good examples: [semgrep-review](https://github.com/andrewyng/openworker/blob/main/coworker/personas/builtin/appsec-worker/skills/semgrep-review/SKILL.md) is clear about tools, fallbacks, triage and the deliverable.

A skill is instructions, not permission. Writing "send the report to Slack" in a skill doesn't let the coworker send anything. Connectors, folder access and approvals still decide.

## Where skills live

| Scope | Folder |
| --- | --- |
| Everywhere (macOS, Linux) | `~/.config/coworker/skills/<name>/SKILL.md` |
| Everywhere (Windows) | `%APPDATA%\coworker\skills\<name>\SKILL.md` |
| One project | `<project>/.coworker/skills/<name>/SKILL.md` |
| One coworker | `skills/<name>/SKILL.md` next to its `manifest.md` |

Project skills are just files in your repo, so committing `.coworker/skills/` shares them with everyone who opens that repo. Turning a skill off in the app doesn't touch the folder, so your teammates keep it.

Skills are per machine. A skill on your laptop isn't on your [remote machine](linux-and-servers.md) until you add it there too.

## Three ways to add one

**Settings → Skills**:

- **Write it myself**: name, description, instructions, done.
- **Import a file**: a bare `SKILL.md`, or a `.zip` with exactly one `SKILL.md`, either at the top of the zip or inside one folder. You see the full instructions before it installs. Zips made with macOS Finder's Compress are fine.
- **Create with OpenWorker**: starts a conversation where the coworker drafts the skill with you and asks before saving it.

Or just drop the folder into one of the locations above.

## Sharing

- Put each skill in its own folder with its `SKILL.md`.
- For people who want one file: link straight to the `SKILL.md`, which they can import as-is.
- For skills with extra files: attach a zip of the folder to a GitHub release.
- Open a PR here to get it listed.

## Official docs

- [Skills and memory](https://openworker.com/docs/desktop/skills-memory/)
