# Awesome OpenWorker [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

<picture>
	<source media="(prefers-color-scheme: dark)" srcset="media/banner-dark.png">
	<img src="media/banner-light.png" alt="Awesome OpenWorker: coworkers, skills, MCP configs and guides" width="100%">
</picture>

> Coworkers, skills, MCP configs, guides and resources for OpenWorker, the open-source AI coworker from Andrew Ng.

OpenWorker is a free desktop app for macOS and Windows that does real work across your files, email, calendar, Slack and terminal, using whichever model you bring, local ones included. This list collects the best stuff around it, plus things you can use right now: 6 coworkers, 12 skills, 17 MCP configs, 10 guides and 27 gotchas you'd otherwise find the hard way, all built from reading OpenWorker's source and docs.

Community-made. Not affiliated with OpenWorker or DeepLearning.AI.

## Contents

- [Official](#official)
- [Install](#install)
- [Guides](#guides)
- [Coworkers](#coworkers)
- [Skills](#skills)
- [MCP Servers](#mcp-servers)
- [Harness SDK](#harness-sdk)
- [Articles](#articles)
- [Learn](#learn)
- [Other Languages](#other-languages)
- [Related](#related)

## Official

- [OpenWorker](https://github.com/andrewyng/openworker) - Source for the desktop app and the Harness SDK, MIT licensed.
- [openworker.com](https://openworker.com) - Downloads and an overview.
- [Desktop docs](https://openworker.com/docs/desktop/) - From your first task to sandboxing and remote machines.
- [SDK docs](https://openworker.com/docs/sdk/) - Build your own agent apps on the same engine.
- [Issues](https://github.com/andrewyng/openworker/issues) - Bug reports and feature requests. Search before filing.
- [Launch post](https://x.com/AndrewYNg/status/2080333504446108104) - Andrew Ng's announcement from July 2026.
- [aisuite](https://github.com/andrewyng/aisuite) - The unified LLM library the desktop app's engine is built on.
- [Product Hunt](https://www.producthunt.com/posts/openworker) - The launch page, with comments from the team.

## Install

- [macOS](https://download.openworker.com/mac) - Apple Silicon. Updates itself.
- [Windows](https://download.openworker.com/windows) - Installer for Windows 10 and 11 on x64. Builds aren't code-signed yet, so click More info, then Run anyway at the SmartScreen prompt.
- [Remote machines](https://openworker.com/docs/desktop/machines/) - There's no Linux desktop app, but the headless program can join the app on your laptop as an always-on machine. See also the [Linux guide](https://github.com/masonarcieri/awesome-openworker/blob/main/guides/linux-and-servers.md).
- [Container image](https://github.com/andrewyng/openworker/pkgs/container/openworker) - The CLI as `ghcr.io/andrewyng/openworker`, for running inside an OpenShell sandbox.
- [Your first task](https://openworker.com/docs/desktop/first-task/) - The official walkthrough, with sample files to practice on.

## Guides

Written for this list, from OpenWorker's source and docs.

- [Things nobody tells you](https://github.com/masonarcieri/awesome-openworker/blob/main/tips.md) - 27 gotchas found by reading OpenWorker's source, each with the fix.
- [Windows](https://github.com/masonarcieri/awesome-openworker/blob/main/guides/windows.md) - SmartScreen, where files live, PowerShell, the hidden-account sandbox and its network gotchas.
- [Linux and servers](https://github.com/masonarcieri/awesome-openworker/blob/main/guides/linux-and-servers.md) - Install the CLI, reach your app over SSH or Tailscale, join, and keep it running as a service.
- [Local models](https://github.com/masonarcieri/awesome-openworker/blob/main/guides/local-models.md) - Ollama, LM Studio, llama.cpp, vLLM, Jan, Docker and mlx-lm, plus the context-window trap that makes local models act lost.
- [MCP servers](https://github.com/masonarcieri/awesome-openworker/blob/main/guides/mcp.md) - Where `mcp.json` lives, the extra keys OpenWorker understands, `${VAR}` secrets and why a server doesn't show up.
- [Text your coworker](https://github.com/masonarcieri/awesome-openworker/blob/main/guides/phone.md) - Set up Telegram or Slack to send tasks and approve actions from your phone.
- [Automations and CI](https://github.com/masonarcieri/awesome-openworker/blob/main/guides/automations.md) - Scheduled tasks in the app, and `openworker run` in cron and GitHub Actions.
- [Make a coworker](https://github.com/masonarcieri/awesome-openworker/blob/main/guides/make-a-coworker.md) - Every manifest field, sharing on GitHub, and the README trap that breaks installs.
- [Write a skill](https://github.com/masonarcieri/awesome-openworker/blob/main/guides/write-a-skill.md) - The SKILL.md format as OpenWorker actually parses it.
- [Connectors](https://github.com/masonarcieri/awesome-openworker/blob/main/guides/connectors.md) - All 34 built-in connectors in one place, and what each can do.
- [Staying safe](https://github.com/masonarcieri/awesome-openworker/blob/main/guides/safety.md) - Approval modes, sandboxes, scoping and a checklist.

## Coworkers

Install from **Settings → Coworkers → Install a coworker**. Everything installs disabled until you approve it.

### In this repo

- [Chief of Staff](https://github.com/masonarcieri/awesome-openworker/blob/main/coworkers/chief-of-staff/manifest.md) - Triages your inbox, preps you for meetings, turns notes into action items and writes your weekly status.
- [Researcher](https://github.com/masonarcieri/awesome-openworker/blob/main/coworkers/researcher/manifest.md) - Sourced answers to questions, and one-page decision briefs that compare options and pick one.
- [Analyst](https://github.com/masonarcieri/awesome-openworker/blob/main/coworkers/analyst/manifest.md) - Cleans messy CSV and Excel files, explains every change, then answers questions with real numbers.
- [Tidy](https://github.com/masonarcieri/awesome-openworker/blob/main/coworkers/tidy/manifest.md) - Organizes a messy folder with a plan you approve first. Never deletes, leaves an undo script.
- [Reviewer](https://github.com/masonarcieri/awesome-openworker/blob/main/coworkers/reviewer/manifest.md) - Reviews pull requests with line-level comments, and turns bug reports into failing tests and fixes.
- [Release Captain](https://github.com/masonarcieri/awesome-openworker/blob/main/coworkers/release-captain/manifest.md) - Release notes and changelog entries from your Git history, plus the next version number.

How to install these: [coworkers/README.md](https://github.com/masonarcieri/awesome-openworker/blob/main/coworkers/README.md).

### Community

- [career-ops](https://github.com/Fighter90/career-ops-coworker) - Runs a job search: scores postings against your CV, tailors CVs and cover letters, tracks applications.

### Built in

- [Built-in coworkers](https://github.com/andrewyng/openworker/tree/main/coworker/personas/builtin) - The manifests that ship with the app, including the security team. The best examples of how to write a coworker prompt.

## Skills

Import from **Settings → Skills → Import a file**, or drop the folder into your skills folder. See [skills/README.md](https://github.com/masonarcieri/awesome-openworker/blob/main/skills/README.md).

### In this repo

- [weekly-status](https://github.com/masonarcieri/awesome-openworker/blob/main/skills/weekly-status/SKILL.md) - A weekly update built from commits, tickets, docs and calendar.
- [daily-standup](https://github.com/masonarcieri/awesome-openworker/blob/main/skills/daily-standup/SKILL.md) - Yesterday, today and blockers, ready to paste.
- [meeting-prep](https://github.com/masonarcieri/awesome-openworker/blob/main/skills/meeting-prep/SKILL.md) - A one-page brief on who's in the meeting, what's open and what to ask.
- [meeting-notes](https://github.com/masonarcieri/awesome-openworker/blob/main/skills/meeting-notes/SKILL.md) - Transcript or rough notes to decisions, owners and a follow-up email draft.
- [inbox-triage](https://github.com/masonarcieri/awesome-openworker/blob/main/skills/inbox-triage/SKILL.md) - Sorts email into reply, decide, read later and ignore, with reply drafts.
- [research-brief](https://github.com/masonarcieri/awesome-openworker/blob/main/skills/research-brief/SKILL.md) - A sourced answer with links and an honest list of what's uncertain.
- [decision-brief](https://github.com/masonarcieri/awesome-openworker/blob/main/skills/decision-brief/SKILL.md) - Compares quotes, vendors, tools or plans and recommends one.
- [folder-tidy](https://github.com/masonarcieri/awesome-openworker/blob/main/skills/folder-tidy/SKILL.md) - Organizes a folder with an approved plan, a move log and an undo script.
- [data-cleanup](https://github.com/masonarcieri/awesome-openworker/blob/main/skills/data-cleanup/SKILL.md) - Fixes a messy CSV or spreadsheet into a clean copy and explains every change.
- [release-notes](https://github.com/masonarcieri/awesome-openworker/blob/main/skills/release-notes/SKILL.md) - Release notes and a changelog entry from Git history since the last tag.
- [pr-review](https://github.com/masonarcieri/awesome-openworker/blob/main/skills/pr-review/SKILL.md) - Code review with severities, line references and suggested fixes.
- [bug-repro](https://github.com/masonarcieri/awesome-openworker/blob/main/skills/bug-repro/SKILL.md) - Bug report to reproduction to failing test to minimal fix.

### Elsewhere

- [Anthropic skills](https://github.com/anthropics/skills) - Anthropic's own collection. Same SKILL.md format; check that the description is on one line before importing.
- [Awesome Agent Skills](https://github.com/VoltAgent/awesome-agent-skills) - A big index of SKILL.md skills written for many agents.
- [Security skills](https://github.com/andrewyng/openworker/tree/main/coworker/personas/builtin/appsec-worker/skills) - The skills behind the built-in security coworkers, like semgrep-review and security-fix-pr.

## MCP Servers

Each link below goes to the project. Ready-to-paste configs for all of them are in the `mcp` folder, and the MCP guide above covers setup.

- [Playwright MCP](https://github.com/microsoft/playwright-mcp) - Drives a real browser: click, type, fill forms, take screenshots.
- [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) - Inspects and debugs pages in Chrome, including console, network and performance.
- [Filesystem](https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem) - Reads and writes inside the folders you list.
- [Excel MCP Server](https://github.com/haris-musa/excel-mcp-server) - Edits real `.xlsx` files with formulas, charts and pivot tables.
- [MarkItDown MCP](https://github.com/microsoft/markitdown/tree/main/packages/markitdown-mcp) - Turns PDF, Word, PowerPoint and more into markdown.
- [Context7](https://github.com/upstash/context7) - Current library docs, so code doesn't use APIs that changed.
- [Granola](https://www.granola.ai) - Your meeting notes and transcripts, signed in with OAuth.
- [mcp-obsidian](https://github.com/MarkusPfundstein/mcp-obsidian) - Search and edit your Obsidian vault through the Local REST API plugin.
- [Todoist](https://github.com/Doist/todoist-ai) - Tasks and projects, from the company behind Todoist.
- [Google Workspace MCP](https://github.com/taylorwilsdon/google_workspace_mcp) - Docs, Sheets, Slides, Forms, Tasks and Chat, beyond the built-in Gmail, Calendar and Drive.
- [Postgres MCP Pro](https://github.com/crystaldba/postgres-mcp) - Query and tune a PostgreSQL database, with a read-only mode.
- [Supabase MCP](https://github.com/supabase-community/supabase-mcp) - Your Supabase projects, with a read-only mode.
- [Sentry MCP](https://github.com/getsentry/sentry-mcp) - Errors, issues and traces from Sentry.
- [Cloudflare MCP](https://github.com/cloudflare/mcp-server-cloudflare) - Workers, DNS, logs and the rest of a Cloudflare account.
- [Grafana MCP](https://github.com/grafana/mcp-grafana) - Dashboards, Prometheus and Loki queries, and alerts.
- [Kubernetes MCP Server](https://github.com/containers/kubernetes-mcp-server) - Pods, logs, events and resources in your clusters.
- [Apify](https://github.com/apify/apify-mcp-server) - Thousands of ready-made scrapers and crawlers.
- [awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) - For everything else.

## Harness SDK

The SDK is the other half of OpenWorker: the agent engine as a library, for building your own desktop and web apps.

- [Harness SDK on npm](https://www.npmjs.com/package/@openworkerai/harness-sdk) - The TypeScript client for the Rust engine.
- [SDK overview](https://github.com/andrewyng/openworker/tree/main/harness) - How it fits into your app, what it handles, and every example.
- [App-building skill](https://www.npmjs.com/package/@openworkerai/openworker-harness-builder) - Teaches Claude Code, Codex, Cursor, Copilot or OpenWorker itself to build on the SDK. Run `npx @openworkerai/openworker-harness-builder --agent claude --project .`, swapping in `openworker`, `codex` or `copilot`.
- [Code Atlas and PDF Notes](https://github.com/andrewyng/openworker/tree/main/harness/examples/quickstart) - Two complete starter apps, one desktop and one web.
- [InspectionBuddy](https://github.com/andrewyng/openworker/tree/main/harness/examples/expertbuddy) - Assesses photos of parts and records inspector decisions, with an edge agent service.
- [Arcade Studio](https://github.com/andrewyng/openworker/tree/main/harness/examples/arcade) - Builds and previews games, with version approvals and a saved library.
- [Desktop starters](https://github.com/andrewyng/openworker/tree/main/harness/desktop-starters) - Electron and Tauri templates to start from.
- [Deployment](https://openworker.com/docs/sdk/deployment/) - Running the agent service on your own infrastructure, with AWS, GCP, Azure and Railway guides alongside.

## Articles

- [OpenWorker explained for developers](https://dev.to/arshtechpro/openworker-andrew-ngs-local-first-ai-coworker-explained-for-developers-3hc9) - A developer-focused walkthrough of how it works.
- [OpenWorker review](https://andrew.ooo/posts/openworker-review-andrew-ng-desktop-ai-coworker-harness-sdk/) - Hands-on review of the desktop app and the Harness SDK.
- [Open-source desktop agent that delivers finished work](https://mer.vin/2026/07/openworker-andrew-ngs-open-source-desktop-agent-that-delivers-finished-work/) - A deep dive from launch week.
- [Local-first AI coworker review](https://productize.life/blog/openworker-review/en) - What it is, who it's for and who it isn't for.
- [OpenWorker on toolin.ai](https://toolin.ai/en/blog/openworker-andrew-ng-open-source-desktop-agent) - Overview of the desktop agent and its features.
- [AI coworker for personal needs](https://medium.com/data-science-in-your-pocket/andrew-ngs-openworker-ai-coworker-for-personal-needs-dd179d613bb7) - What it can do for everyday personal tasks.
- [Security coworkers tutorial](https://github.com/TomasHer/prompting-blueprints/blob/main/05-tools/openworker-security-tutorial.md) - The three security coworkers, what they run and how to use them.
- [Deploy OpenWorker on exe.dev](https://exe.dev/deploy/openworker) - Hosting OpenWorker on a VM.

## Learn

- [Agent Harness Engineering](https://learn.deeplearning.ai/courses/agent-harness-engineering/) - DeepLearning.AI course on building agent harnesses.
- [How to build an agent harness in one prompt](https://www.deeplearning.ai/the-batch/how-to-build-an-agent-harness-in-one-prompt) - From The Batch, DeepLearning.AI's newsletter.

## Other Languages

- [OpenWorker install and usage guide (Korean)](https://wikidocs.net/blog/@openwiki/26300/) - Installing, connecting models, permission modes and connectors.
- [OpenWorker introduction (Korean)](https://discuss.pytorch.kr/t/openworker-ai-feat-andrew-ng/11406) - Overview on the PyTorch Korea community forum.
- [A comprehensive guide to OpenWorker (Japanese)](https://note.com/ai_driven/n/n6a276c796a86) - Explains the design by reading through the source code.

## Related

- [NVIDIA OpenShell](https://github.com/NVIDIA/OpenShell) - The container sandbox OpenWorker can run agent commands in.
- [Awesome Local AI Coworkers](https://github.com/amardeeplakshkar/awesome-local-ai-coworkers) - OpenWorker alongside other desktop AI coworkers.

## Contributing

Found something good, or made a coworker or skill? Read the [contribution guidelines](https://github.com/masonarcieri/awesome-openworker/blob/main/contributing.md) and open a pull request.
