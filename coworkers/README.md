# Coworkers

Ready-to-install coworkers. Each one is a `manifest.md` (settings plus the system prompt) and a `skills/` folder it brings along.

| Coworker | What it does | Uses |
| --- | --- | --- |
| [Chief of Staff](chief-of-staff/manifest.md) | Triages your inbox, preps you for meetings, turns notes into action items, writes your weekly status | Gmail or Outlook, Google Calendar, Slack, Notion |
| [Researcher](researcher/manifest.md) | Sourced answers to questions, and one-page decision briefs comparing options | Web search, optionally Google Drive, Notion, Playwright MCP |
| [Analyst](analyst/manifest.md) | Cleans messy CSV and Excel files, then answers questions with real numbers | A folder, optionally Google Drive, Excel MCP |
| [Tidy](tidy/manifest.md) | Organizes a messy folder with a plan you approve first, never deletes, leaves an undo script | A folder |
| [Reviewer](reviewer/manifest.md) | Reviews PRs with line-level comments, turns bug reports into failing tests and fixes | A repo, GitHub or GitLab |
| [Release Captain](release-captain/manifest.md) | Release notes and changelog entries from your git history, plus the next version number | A repo, GitHub or GitLab |

## Install

**From a zip (easiest):**

1. Download the coworker's zip from the [latest release](https://github.com/masonarcieri/awesome-openworker/releases/latest).
2. In OpenWorker: **Settings → Coworkers → Install a coworker → .zip**, pick the file.
3. Read what it asks for, then enable it.

**From a folder:**

1. Download this repo (**Code → Download ZIP**) and unzip it, or `git clone` it.
2. **Settings → Coworkers → Install a coworker → Folder**, and pick the coworker's folder, for example `coworkers/chief-of-staff`. Not the repo root, not `coworkers/`.

The GitHub URL option doesn't work for these, because it installs a whole repo, not a folder inside one.

Every coworker installs **disabled**. Nothing runs until you've seen its tools and connectors and switched it on. Connectors it recommends still need connecting in **Settings → Connectors**, and it can only use the ones listed in its manifest.

## Make it yours

They're plain text. Change the prompt, drop a skill, add a connector, then install from the folder again. Change the `id` too if you want to keep the original alongside yours.

See [Make a coworker](../guides/make-a-coworker.md) for every field.

## Contributing one

Add a folder here with a `manifest.md` and a `skills/` folder, and nothing else (no README inside, it would be read as a second coworker). If it bundles skills that also live in [`/skills`](../skills), run `python scripts/sync.py` to copy them in, then `python scripts/validate.py` to check everything. See [contributing](../contributing.md).
