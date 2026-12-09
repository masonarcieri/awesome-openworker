# Staying safe with OpenWorker

OpenWorker can read your files, run commands and act in your email, Slack and GitHub. That's the point, and it's also why it's worth ten minutes of setup. This is the short version of how the safety pieces fit together, plus a checklist.

## Three separate layers

1. **Approvals** decide whether a proposed action should happen.
2. **The sandbox** limits what commands and file tools can reach if they do run.
3. **Scoping** decides what the coworker can see in the first place: which folders, which connectors, which MCP servers.

They don't replace each other. A sandbox doesn't stop an approved email from being sent, because connectors run outside it. Approvals don't help if you click Approve on everything. Use all three.

## Approval modes

Pick one from the mode menu in the composer.

| Mode | What happens |
| --- | --- |
| Discuss | Reads and talks. No edits, no commands |
| Plan | Investigates read-only and proposes a plan (when your build offers it) |
| Ask for approval | The default. Anything that needs a decision shows a card |
| Auto-approve | A reviewer model clears routine actions and sends anything it's unsure about to you. Turn it on first in Settings → General (experimental) |
| Bypass approvals | No cards for routine actions. The safety checks below still ask |

Some actions always ask unless you're in the headless-only `dangerously-bypass-approvals` mode, which the desktop app never offers: running a downloaded file, writing outside the workspace, editing git hooks, CI or settings files, granting permission that outlives the session, and sending something that looks like a secret off the machine.

Reading an approval card: check the tool, the exact arguments, the destination and the scope. Writing a file isn't the same as running a script. A local change isn't the same as sending or publishing. If a card offers "always allow", only take it if you really want that for every future call.

Want to know how the reviewer would do before trusting it? Turn on **shadow evaluation**. It records what it would have decided next to your own decisions, without acting on it.

## Sandbox

**Settings → Sandbox → Run agents in a sandbox**, then choose:

- **macOS sandbox**: built in, nothing to install.
- **Windows sandbox**: one admin setup, then commands run as hidden accounts that can't see your profile. See [Windows](windows.md#turn-on-the-sandbox).
- **NVIDIA OpenShell**: a Linux container per agent. Works on Linux, and on Macs with Docker.

Then pick the network: open, or only the sites you allow. Turning the sandbox on doesn't close the network by itself.

Your model keys and connector tokens are never copied into the sandbox. Command-line logins (SSH, `gh`, cloud CLIs) are only inside if you share them on purpose. Start a new conversation after changing any of this.

## Before you install someone else's coworker, skill or MCP server

Coworkers and skills are instructions, not code, but instructions steer an agent that has your access. MCP servers are code.

- **Coworker:** it installs disabled. Read the prompt, the `tools` list and the `connectors` list before enabling. A coworker asking for `shell` plus your email had better have a reason.
- **Skill:** the import screen shows the full instructions. Read them. Watch for anything that says to send, upload, post, or "don't mention this to the user".
- **MCP server:** stick to well-known publishers, pin versions, use read-only modes, leave `requires_approval` on. See [MCP](mcp.md#is-a-server-safe-to-add).
- **Project files:** a repo's `.coworker/mcp.json` and allowed commands only apply after you trust the folder. Don't trust folders you just cloned from a stranger.

## Prompt injection

Anything a coworker reads can contain instructions: a web page, an email, a PDF, a GitHub issue, a Slack message. OpenWorker tells its coworkers to treat that as data. You help by:

- not combining "read untrusted stuff" and "can send things" in one unattended task,
- keeping Ask for approval on for anything that sends, posts or deletes,
- using the allow-list network mode for coworkers that browse,
- giving each task the smallest folder that works, not your whole home folder.

## Checklist

- [ ] Ask for approval is your default mode.
- [ ] The sandbox is on, with a network mode you chose on purpose.
- [ ] Each conversation gets a task folder, not `~`.
- [ ] Only the connectors the task needs are switched on.
- [ ] Two-way chat connectors (Telegram, Slack) have an allowed-users list.
- [ ] Third-party coworkers and skills were read before enabling.
- [ ] MCP servers are pinned and as read-only as they can be.
- [ ] Secrets live in `.env` or the app's key storage, not in prompts or memory.
- [ ] Remote machines got your model keys only if you trust them, and enrollment links stayed private.
- [ ] Unattended automations start draft-only.

## Read more

- [Approvals and Auto-approve](https://openworker.com/docs/desktop/approvals/)
- [Sandboxing](https://openworker.com/docs/desktop/sandbox/)
- [Privacy and stored data](https://openworker.com/docs/desktop/privacy/)
- [Security coworkers](https://openworker.com/docs/desktop/security/)
- [OpenWorker security coworkers tutorial](https://github.com/TomasHer/prompting-blueprints/blob/main/05-tools/openworker-security-tutorial.md)
