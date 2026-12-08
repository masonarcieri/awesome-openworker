# Automations, cron and CI

Two ways to make OpenWorker do things without you starting them:

1. **Automations** in the app. Scheduled tasks with their own history, approvals and Inbox.
2. **`openworker run`** from a terminal. One task, start to finish, then it exits with a code and leaves a record. This is the one for cron, scripts and GitHub Actions.

## Automations in the app

Open **Automations** in the sidebar. You can start from a template, click **New automation**, or just ask a coworker in chat ("every weekday at 8, summarize what changed in my repos") and it'll propose one for you to confirm.

The built-in templates are a good place to start:

| Template | What it does | Needs |
| --- | --- | --- |
| Morning brief | Today's calendar plus email since last night | Google Calendar, Gmail |
| Morning news briefing | Five bullets of tech and world news, saved as markdown | Nothing |
| Inbox digest | One short note summarizing unread email | Gmail |
| GitHub digest | Merged PRs and notable commits, posted to Slack | GitHub, Slack |
| Pipeline digest | Deals that moved or went quiet, posted to Slack | HubSpot, Slack |
| Folder cleanup | Sorts recent Downloads into folders by type | Nothing |

Things that save you a headache:

- **Hit Run now first.** Read the run's conversation and check the output before trusting the schedule.
- **Start draft-only.** Have it save results in the app before you let it post to Slack or send email. Sending is a bigger permission than reading.
- **The computer has to be awake.** A sleeping laptop doesn't run anything. Turn on **Keep this system awake**, or create the automation on an always-on [remote machine](linux-and-servers.md).
- **Missed runs aren't all replayed.** If the laptop was asleep for three scheduled runs, don't expect three catch-up runs. Check the history.
- **Standing approvals are narrow on purpose.** When an automation asks to always allow something, the permission is tied to that exact target (one Slack channel, one recipient), and it's stored on that automation. Deleting the automation removes it.
- **Anything that needs you parks in the Inbox.** A parked action is waiting, not approved.
- **Pause it when something changes.** New channel, new credentials, new audience: pause, re-read the instructions, then turn it back on.

A prompt shape that works well for scheduled tasks:

```text
Every weekday at 7:30, check my Google Calendar for today and my Gmail since 6pm yesterday.
Write a short brief: meetings with a one-line "why it matters", emails that need a reply
from me today, and anything I should prepare. Keep it under 200 words.
Save it in the app. Don't send or post anything.
```

Outcome, sources, size, destination, limits. Same pattern as a normal task.

## `openworker run`

Needs the headless program ([install it](linux-and-servers.md#1-install-the-program); Linux and macOS only). Then:

```sh
cd ~/src/my-project
openworker run --prompt "Find every TODO older than 6 months and write them up in todo-report.md"
```

The answer prints on stdout; progress and the summary line go to stderr. The task can also come from `--prompt-file task.md` or a pipe (`cat task.md | openworker run`).

A normal run uses this computer's OpenWorker settings: default model, stored keys, connected apps, sandbox. It reads them and doesn't change them.

### Approvals and questions when nobody's watching

These are two separate switches.

**Approvals** (`--approval-mode`):

| Mode | Routine actions | Safety checks* |
| --- | --- | --- |
| `ask` (default) | Asks at the terminal. With no terminal, refused and recorded | Same |
| `auto-approve` | A reviewer model decides; unsure means ask | Asks |
| `bypass-approvals` | Run | Asks |
| `dangerously-bypass-approvals` | Run | Run. Only on a throwaway machine or container |

\*Running a downloaded file, writing outside the workspace, editing git hooks, CI or settings files, granting lasting authority, sending something that looks like a secret off the machine.

With no terminal (cron, CI), `ask` refuses everything, so pick `auto-approve` or `bypass-approvals`. Nothing hangs either way.

**Questions** (`--auto-answer`, on automatically with no terminal): the coworker is told nobody's around and to pick the least destructive option that still does the task. Folder requests get declined. Every answer it gave on your behalf is written to `answers.json`.

### Flags worth knowing

| Flag | Use |
| --- | --- |
| `--workspace DIR` | The folder it works in (default: current folder) |
| `--add-dir DIR` | Another folder it may read and write. Repeatable |
| `--coworker cowork\|code` | Which coworker does the task |
| `--model provider:model` | Override the model, e.g. `anthropic:claude-sonnet-5` |
| `--mcp` | Attach your MCP servers. **Off by default** for `run` |
| `--mcp-config FILE` | Use only this `mcpServers` JSON file |
| `--allow-site HOST` | Let this run reach a host the sandbox would block |
| `--no-web-tools` | Remove web search and fetch entirely |
| `--timeout-seconds N` | Default 1800. Use 0 when CI enforces its own limit |
| `--out DIR` | Where the record goes |
| `--isolated` | Read nothing from this computer. Keys come from env vars. Needs `--out` and `--model` |

Note that `run` only loads your global `mcp.json`. A project's `.coworker/mcp.json` needs folder trust, which a headless run doesn't establish.

### Exit codes

| Code | Meaning |
| --- | --- |
| 0 | Finished |
| 1 | Crashed before writing a record |
| 2 | Bad command line (including an unknown `--coworker`) |
| 3 | Stopped early: time limit, model error, iteration cap. Record written |
| 130 | Stopped by Ctrl-C or a stop signal. Record written |

### What it leaves behind

In `--out` (or the state folder): `trajectory.json` (the whole run in ATIF format, with token counts and an estimated cost), `summary.json`, `answers.json`, `events.jsonl`, `messages.json`, `model_calls.jsonl` and `audit.db`. The trajectory and the exit code are the stable parts; the rest may change between versions.

## Cron

```cron
30 7 * * 1-5  cd $HOME/notes && flock -n /tmp/ow-brief.lock $HOME/.local/bin/openworker run --approval-mode bypass-approvals --prompt-file $HOME/notes/brief-task.md --out $HOME/notes/runs/$(date +\%F) >> $HOME/notes/runs/cron.log 2>&1
```

`flock` stops two runs overlapping if one is slow. Use the full path to `openworker`, because cron doesn't have `~/.local/bin` on its `PATH`, and escape `%` as `\%`.

## GitHub Actions

A runner is a throwaway machine, so `--isolated` with a key from secrets is the clean way. This one writes a weekly report and uploads the run record:

```yaml
name: weekly report

on:
  schedule:
    - cron: "0 13 * * 1"
  workflow_dispatch:

permissions:
  contents: read

jobs:
  report:
    runs-on: ubuntu-latest
    timeout-minutes: 30
    steps:
      - uses: actions/checkout@v4

      - name: Install OpenWorker
        run: |
          curl -fsSL https://openworker.com/install.sh | sh
          echo "$HOME/.local/bin" >> "$GITHUB_PATH"

      - name: Run
        env:
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
        run: |
          mkdir -p "$RUNNER_TEMP/out"
          openworker run --isolated \
            --model anthropic/claude-sonnet-5 \
            --approval-mode bypass-approvals \
            --timeout-seconds 0 \
            --out "$RUNNER_TEMP/record" \
            --add-dir "$RUNNER_TEMP/out" \
            --prompt "Read this repo. Write $RUNNER_TEMP/out/report.md: open TODOs, files over 500 lines, and dependencies more than a major version behind. Don't change any repo files."

      - uses: actions/upload-artifact@v4
        if: always()
        with:
          name: openworker
          path: |
            ${{ runner.temp }}/out
            ${{ runner.temp }}/record
```

Swap the model for any `provider/model` you have a key for (`OPENAI_API_KEY`, `GEMINI_API_KEY`, `OPENROUTER_API_KEY` and so on). Keep `permissions` read-only unless the task really needs to push, and if it does, have it open a PR instead of pushing to `main`.

## Official docs

- [Automations](https://openworker.com/docs/desktop/automations/)
- [Approvals and Auto-approve](https://openworker.com/docs/desktop/approvals/)
- [Headless runs](https://github.com/andrewyng/openworker/blob/main/docs/headless.md)
