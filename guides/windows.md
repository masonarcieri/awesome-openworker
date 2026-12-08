# OpenWorker on Windows

The Windows app works the same as the Mac one, with a few things that trip people up the first time. This page is all of them in one place.

## Installing

Grab the installer from [download.openworker.com/windows](https://download.openworker.com/windows). It needs Windows 10 or 11 on x64.

The builds aren't code-signed yet (the OpenWorker team says signing is in progress), so SmartScreen will stop you with "Windows protected your PC". Click **More info**, then **Run anyway**. If you'd rather not trust a download blindly, the whole app is open source at [andrewyng/openworker](https://github.com/andrewyng/openworker) and you can build it yourself with `packaging/build_windows.ps1`.

After that the app updates itself. To check by hand: **Settings → General → Check for updates**.

> You don't need Git Bash or WSL to use the app. Those only matter if you're running OpenWorker from source.

## Where your stuff lives

| What | Where |
| --- | --- |
| Settings | `%APPDATA%\coworker\config.toml` |
| MCP servers | `%APPDATA%\coworker\mcp.json` |
| Your skills | `%APPDATA%\coworker\skills\<name>\SKILL.md` |
| Per-project settings | `<your folder>\.coworker\config.toml` |
| Sandbox setup | `C:\ProgramData\OpenWorker\sandbox\` |

Paste `%APPDATA%\coworker` into the File Explorer address bar to jump straight there. If you set the `COWORKER_STATE_DIR` environment variable, that folder is used instead.

## The shell is PowerShell

When a coworker runs a command on Windows it uses `powershell.exe`, not bash. Most models know this and write PowerShell, but if one keeps trying `ls -la` or `grep`, say it in your message ("this is Windows, use PowerShell") or add it to a project's instructions.

## Turn on the sandbox

By default a coworker's commands run as you, with access to everything you can touch. Windows has a built-in way to fence that off:

1. Open **Settings → Sandbox** and switch on **Run agents in a sandbox**.
2. **Windows sandbox** shows up greyed out with a **Set up** button. Click it and accept the one administrator prompt.
3. Pick the network mode.

Setup creates two hidden local accounts (`OWSandboxOpenNet` and `OWSandboxClosedNet`). After that, every command a coworker runs happens as one of those accounts, and they can't see `C:\Users\<you>` at all: no `.ssh`, no browser profiles, no documents, no OpenWorker keys. They only get the folders you gave the session.

Network modes:

- **Allow everything** (the default) keeps the file wall but lets commands reach any host. Don't assume turning the sandbox on also closed the network.
- **Only the sites you allow** sends everything through OpenWorker's allow-list proxy. Add `github.com:443`, `pypi.org:443`, `registry.npmjs.org:443` and whatever else your work needs.

Things that break in the closed mode, and the fix:

- `curl.exe` fails on HTTPS. Add `--ssl-revoke-best-effort`; Windows tries to check certificate revocation over plain HTTP, which the firewall blocks.
- PowerShell 5's `Invoke-WebRequest` ignores the proxy and sees no network. Use `curl.exe` instead.
- Git, Python and Node are fine.

If a command needs your GitHub CLI login or SSH key, share it on purpose under **Config & keys exposed to agents** instead of loosening the sandbox.

The command line has the same controls: `openworker machine sandbox setup`, `openworker machine sandbox status` and `openworker machine sandbox remove`. Not an admin? The settings page shows the exact command to hand to someone who is.

NVIDIA OpenShell isn't available on Windows yet, so the native sandbox above is the option here.

## Common snags

**A new connector or MCP server isn't showing up in the chat.** Tools are picked when a conversation starts. Start a new conversation.

**A project's `.coworker\mcp.json` is ignored.** Project MCP files only load in folders you've marked as trusted. Your global `%APPDATA%\coworker\mcp.json` always loads.

**`npx` or `uvx` servers fail to start.** The app may not see the same `PATH` your terminal does. Use the full path, for example `"command": "C:\\Users\\you\\.local\\bin\\uvx.exe"`, and remember that backslashes in JSON need to be doubled.

**The coworker is "stuck".** It's usually waiting on you. Look for an approval card, a question, or something in the Inbox.

**Something else is off.** Search the [issue tracker](https://github.com/andrewyng/openworker/issues?q=is%3Aissue+windows) first; Windows problems usually already have a thread.

## Running a coworker 24/7

The Windows app can't be joined as a remote machine (the headless program is Linux and macOS only), but it can be the controller for one. See [Linux and servers](linux-and-servers.md).
