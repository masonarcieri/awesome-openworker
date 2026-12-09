# Things nobody tells you

Gotchas found by reading OpenWorker's source and docs, each with the fix. Most of them cost someone an evening.

## Setup

1. **Windows warns that the installer is unsafe.** Builds aren't code-signed yet. Click **More info**, then **Run anyway**. [More](guides/windows.md#installing)
2. **`pip install openworker` gets you nothing.** The PyPI package is a placeholder (0.0.1) for now. Use the app, or `curl -fsSL https://openworker.com/install.sh | sh` on Linux. [More](guides/linux-and-servers.md#1-install-the-program)
3. **You don't need Git Bash or WSL on Windows.** That advice is for running from source. The installer is all you need.

## Conversations

4. **Connected a new app or MCP server and the chat can't see it?** Tools are fixed when a conversation starts. Open a new one.
5. **It looks stuck.** It's almost always waiting on you: an approval card, a question, or something parked in the Inbox.
6. **"Read-only" folder access isn't private.** It stops edits, not reading. Anything in a shared folder can end up in the model's context.

## Local models

7. **Your local model ignores its tools or forgets the task.** Builds without the fix leave Ollama at its 4,096-token default, which cuts off the system prompt and tool list. Update the app, or start Ollama with `OLLAMA_CONTEXT_LENGTH=32768`. [More](guides/local-models.md#the-context-window-trap)
8. **The model replies with JSON describing a tool call instead of doing it.** The model or server doesn't support tool calling. On vLLM, add `--enable-auto-tool-choice --tool-call-parser <name>`. [More](guides/local-models.md#other-servers)
9. **`localhost` means the computer making the request.** A coworker on a remote machine looks for `localhost:11434` on that machine, not on your laptop.

## MCP

10. **A repo's `.coworker/mcp.json` does nothing.** Project MCP files load only in folders you've trusted. And if a server name matches one in your global file, the global one wins. [More](guides/mcp.md)
11. **`${GITHUB_TOKEN}` works in your terminal but not in the app.** Apps opened from the Dock or Start menu don't read your shell profile. Put secrets in `~/.config/coworker/.env` (`%APPDATA%\coworker\.env` on Windows). [More](guides/mcp.md#secrets-use-var)
12. **A tool vanished from a big MCP server.** Tool names become `mcp__<server>__<tool>` and get cut at 64 characters, so long names can collide. Keep server names short.
13. **`openworker run` ignores all your MCP servers.** Headless runs attach MCP only with `--mcp` or `--mcp-config`. [More](guides/automations.md#flags-worth-knowing)

## Coworkers and skills

14. **Your coworker repo won't install from GitHub.** The installer loads every `.md` in the root as a coworker, including your README. Move it to `.github/README.md`. [More](guides/make-a-coworker.md#sharing-on-github-the-readme-trap)
15. **Reinstalling from the same GitHub URL doesn't pick up your changes.** The clone is cached in `persona-cache/` in OpenWorker's folder. Delete that repo's folder there first. [More](guides/make-a-coworker.md#sharing-on-github-the-readme-trap)
16. **GitHub installs fail on a fresh Windows PC.** They run `git clone`, so Git has to be installed. Or use the .zip option.
17. **`connectors: all` gets rejected.** It's reserved for built-in coworkers. List the connectors by id.
18. **A recommended connector breaks the manifest.** Anything in `recommends` must also be in `connectors`.
19. **Your updated coworker got switched off.** If an update asks for more tools or connectors than before, it's disabled until you approve again. That's on purpose.
20. **Your skill's description shows up as `>`.** OpenWorker reads skill frontmatter line by line. Keep `description` on one line, without quotes. [More](guides/write-a-skill.md#what-openworker-actually-reads)

## Running unattended

21. **Scheduled tasks didn't run overnight.** The computer was asleep. Turn on **Keep this system awake**, or host it on a [remote machine](guides/linux-and-servers.md). Missed runs aren't all replayed.
22. **In cron or CI, every action gets refused.** With no terminal, `ask` mode refuses approvals instead of hanging. Use `--approval-mode auto-approve` or `bypass-approvals`. [More](guides/automations.md#approvals-and-questions-when-nobodys-watching)
23. **The machine join command stopped working.** It works once and expires after 10 minutes. Open **Add a machine…** again for a fresh one.

## Security

24. **Turning the sandbox on doesn't close the network.** "Allow everything" is the default on Windows. Pick "only the sites you allow" if you want a wall. [More](guides/safety.md#sandbox)
25. **In the closed Windows sandbox, `curl.exe` fails on HTTPS and `Invoke-WebRequest` sees no network.** Use `curl.exe --ssl-revoke-best-effort`. [More](guides/windows.md#turn-on-the-sandbox)
26. **Your Telegram bot will take orders from anyone who finds it.** Unless you fill in **Allowed user IDs**. DM the bot once and hit **Capture**. [More](guides/phone.md#telegram-about-3-minutes)
27. **Slack Approve and Deny buttons do nothing.** Turn on Interactivity in your Slack app's settings. [More](guides/phone.md#slack)

Found another one? [Open a PR](contributing.md).
