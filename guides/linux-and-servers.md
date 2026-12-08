# Linux, servers and always-on coworkers

There's no Linux desktop app. What Linux gets instead is the headless `openworker` program, and it's honestly the better deal: you put it on a server or an old PC, connect it to the app on your laptop, and now your coworker keeps working when your laptop is closed.

The app (Mac or Windows) is the **controller**. The Linux box is a **machine**. You start work, follow along and answer approvals from the app; the work itself runs on the machine, with its own files and its own copy of the conversation.

## 1. Install the program

On the Linux box, as a normal user (not root):

```sh
curl -fsSL https://openworker.com/install.sh | sh
openworker machine status
```

What the installer does:

- On Linux x86_64 or aarch64 with glibc 2.31 or newer (Ubuntu 20.04+, Debian 11+, Fedora, most things), it downloads a prebuilt program from the GitHub release, checks its SHA-256, puts it in `~/.local/share/openworker` and links it into `~/.local/bin`. No Python needed.
- Anywhere else (Alpine and other musl systems, odd CPUs) it installs the Python package with `uv` or `pipx`.
- If `~/.local/bin` isn't on your `PATH` it tells you the `export` line to add.

Re-run the same command to upgrade. To pin a version, put it in front of `sh`:

```sh
curl -fsSL https://openworker.com/install.sh | OPENWORKER_VERSION=0.3.1 sh
```

> **Mac as a machine:** the docs say macOS machines are supported, but as of December 2026 the published installer sends macOS down the Python route, and the `openworker` package on PyPI is still a placeholder (0.0.1). The repo already has macOS builds of the program lined up, so this should fix itself with the next release. Until then a Linux box is the reliable choice.

## 2. Let the machine reach your app

The machine dials *out* to your app, but the app normally only listens on `localhost`, so the machine needs a path to it. Two good ways:

**SSH reverse tunnel.** Run this on your laptop and leave it open:

```sh
ssh -N -o ServerAliveInterval=15 -R 8765:localhost:8765 you@your-server
```

Now `127.0.0.1:8765` on the server reaches your app. Use the port shown in **Settings → Machines → Add a machine…**, it isn't always 8765. A tunnel dies when either computer sleeps or reboots. Wrap it in `autossh` if you go this way, or use the next option.

**Tailscale (the one the OpenWorker team recommends).** Install it on both computers, turn on listening on the tailnet interface in the app, and use your laptop's Tailscale address in the join command. It survives reboots on both ends. Don't open the controller to the public internet just to get enrollment working.

## 3. Join

In the app: **Settings → Machines → Add a machine…** It gives you a one-time command like:

```sh
openworker join http://127.0.0.1:8765/j/<one-time-token> --name=homelab
```

Run it on the machine and check that the fingerprint it prints matches the one in `openworker machine status`. The token works once and expires after 10 minutes. Treat it like a password until then. Don't screenshot it or paste it into an issue.

The card has a **Provision with my model keys** option. It copies your API keys to the machine, encrypted to that machine. Leave it on only if you trust the box; otherwise set keys there later with `openworker machine keys`.

## 4. Keep it running

```sh
openworker machine service install
```

That sets up a systemd user service running `openworker up`. User services stop when you log out unless lingering is on, so run this once (needs sudo):

```sh
sudo loginctl enable-linger "$USER"
```

Handy commands:

| Command | What it does |
| --- | --- |
| `openworker up` | Serve in the foreground with the stored identity |
| `openworker machine status` | Enrollment and the key fingerprint |
| `openworker machine logs -f` | Follow the service log |
| `openworker machine keys` | Manage provider keys stored on this machine |
| `openworker machine leave` | Forget this machine's enrollment |
| `openworker version` | Print the version |

After an upgrade, restart the service so it picks up the new version: `systemctl --user restart` followed by the unit name the installer prints.

## 5. Use it

Pick the machine in the app when you start a conversation, or point an automation at it. Things to know:

- **Paths are the machine's paths.** `~/projects` means the server's home folder, not your laptop's.
- **`localhost` is the machine.** A model server at `localhost:11434` must be running on the server, not your laptop. If Ollama lives on your gaming PC, use that PC's LAN or tailnet address.
- **Keys don't sync.** Rotating a key on your laptop doesn't update the copy on the machine.
- **Some connectors need their own sign-in** on the machine.
- **Approvals wait for you.** Work keeps going with the app closed, but anything that needs approval parks until you reconnect.

## Without the app at all

`openworker run` does one task start to finish and exits, which is perfect for cron and CI. See [Automations and CI](automations.md).

## Other ways to host

- [exe.dev's OpenWorker guide](https://exe.dev/deploy/openworker) walks through running it on one of their VMs.
- The OpenWorker CLI is also published as a container image, `ghcr.io/andrewyng/openworker`, for running a coworker inside an [NVIDIA OpenShell](https://openworker.com/docs/desktop/openshell/) sandbox.
- Building your own product on top? That's the [Harness SDK](https://openworker.com/docs/sdk/), not this.
