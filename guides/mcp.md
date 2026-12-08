# MCP servers in OpenWorker

OpenWorker ships with [34 built-in connectors](connectors.md), and anything else you can plug in through MCP. It uses the same `mcpServers` JSON as Claude Desktop, Cursor and Codex, so most configs paste straight in. This page covers the parts that are OpenWorker-specific.

Ready-to-paste configs for popular servers are in [`/mcp`](../mcp).

## Two ways to add one

**In the app:** Settings → Connectors → add a custom MCP server. Paste a remote URL or the server's JSON, test the connection, then look at the tools it exposes and switch off the ones you don't need.

**In a file:**

| File | Scope |
| --- | --- |
| `~/.config/coworker/mcp.json` (macOS, Linux) | Every conversation |
| `%APPDATA%\coworker\mcp.json` (Windows) | Every conversation |
| `<project>/.coworker/mcp.json` | That folder only, and only once you trust the folder |

If you set `COWORKER_STATE_DIR`, the global file lives there instead.

The app writes its edits to the global file. If a project file and the global file both define a server with the same name, **the global one wins**, so a repo can't quietly swap out a server you already set up.

```json
{
  "mcpServers": {
    "playwright": {
      "command": "npx",
      "args": ["@playwright/mcp@latest"]
    },
    "sentry": {
      "url": "https://mcp.sentry.dev/mcp",
      "auth": "oauth"
    }
  }
}
```

## Keys OpenWorker understands

Everything standard, plus a few extras:

| Key | What it does |
| --- | --- |
| `command`, `args`, `env`, `cwd` | A local (stdio) server |
| `url`, `headers` | A remote server. Having a `url` is enough to make it HTTP |
| `type` | `http`, `sse` or `streamable-http`. Optional |
| `enabled` | `false` keeps the entry but doesn't start it |
| `include_tools` | Only these tool names are offered to the model |
| `exclude_tools` | These tool names are hidden |
| `requires_approval` | Defaults to `true`, so every call shows an approval card. Set `false` only for read-only tools you trust |
| `auth` | `"oauth"` signs in through your browser (OAuth 2.1 with PKCE and dynamic client registration). Remote servers only |

A trimmed-down server is usually a better server. Fewer tools means a shorter prompt and fewer wrong picks:

```json
{
  "mcpServers": {
    "pg": {
      "command": "uvx",
      "args": ["postgres-mcp", "--access-mode=restricted"],
      "env": { "DATABASE_URI": "${DATABASE_URI}" },
      "include_tools": ["list_schemas", "list_objects", "get_object_details", "execute_sql"],
      "requires_approval": true
    }
  }
}
```

## Secrets: use `${VAR}`

Anywhere in `command`, `args`, `env`, `url` or `headers`, `${NAME}` is replaced when the file loads. OpenWorker looks in:

1. the environment the app was started with, then
2. a `.env` file next to the global `mcp.json` (`~/.config/coworker/.env` or `%APPDATA%\coworker\.env`).

Use the `.env` file. On a Mac, an app opened from the Dock doesn't see the variables you export in `.zshrc`, so `${GITHUB_TOKEN}` that works in your terminal will be empty in the app.

```sh
# ~/.config/coworker/.env
DATABASE_URI=postgresql://readonly:pass@localhost:5432/app
CONTEXT7_API_KEY=ctx7sk-...
```

If a variable isn't found, the text is left as `${NAME}`, so a typo shows up as a literal `${NAME}` in the error rather than an empty string.

OAuth tokens never go in `mcp.json`. They're kept in OpenWorker's secret store.

## Gotchas

**New server, but the chat can't see it.** Tools are fixed when a conversation starts. Open a new conversation.

**The project's `.coworker/mcp.json` does nothing.** The folder isn't trusted yet. Untrusted folders are never read, on purpose: a cloned repo shouldn't be able to start programs on your machine.

**`npx` / `uvx`: command not found.** Apps launched from the Dock or Start menu often have a shorter `PATH` than your terminal. Use the full path (`which uvx` on macOS/Linux, `where uvx` on Windows). On Windows, double the backslashes in JSON.

**Two tools with almost the same name, and one disappears.** Tools reach the model as `mcp__<server>__<tool>`, cut to 64 characters. With a long server name, two long tool names can end up identical. Keep server names short (`pg`, not `postgres-production-readonly`).

**`openworker run` ignores your servers.** Headless runs attach MCP only with `--mcp` (or `--mcp-config FILE`), and only the global file. See [Automations and CI](automations.md).

**A server keeps asking to sign in.** One browser sign-in runs at a time. Finish or cancel the one that's open. The callback comes back to the app on its local port (8765 unless that was taken).

## Is a server safe to add?

A local MCP server is a program running as you. Treat it like any other install:

- Prefer servers from the company behind the product (Sentry, Supabase, Cloudflare, Microsoft) or with a lot of real users.
- Pin a version instead of `@latest` once things work.
- Use read-only modes where they exist: `--access-mode=restricted` for postgres-mcp, `read_only=true` for Supabase, a read-only service account for Grafana and Kubernetes.
- Leave `requires_approval` on for anything that writes.
- Tool descriptions and results are data, not instructions. OpenWorker treats them that way; you should too when reading what a server returns.

## Ready-made configs

| Server | What it adds | Config |
| --- | --- | --- |
| [Playwright](https://github.com/microsoft/playwright-mcp) | Drive a real browser: click, type, screenshot | [playwright.json](../mcp/playwright.json) |
| [Chrome DevTools](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Inspect and debug pages in Chrome: console, network, performance | [chrome-devtools.json](../mcp/chrome-devtools.json) |
| [Filesystem](https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem) | Read and write inside folders you list | [filesystem.json](../mcp/filesystem.json) |
| [Excel](https://github.com/haris-musa/excel-mcp-server) | Real `.xlsx` editing: formulas, charts, pivot tables | [excel.json](../mcp/excel.json) |
| [MarkItDown](https://github.com/microsoft/markitdown/tree/main/packages/markitdown-mcp) | Turn PDF, Word, PowerPoint and more into markdown | [markitdown.json](../mcp/markitdown.json) |
| [Context7](https://github.com/upstash/context7) | Current docs for libraries, so code doesn't use old APIs | [context7.json](../mcp/context7.json) |
| [Granola](https://www.granola.ai) | Your meeting notes and transcripts | [granola.json](../mcp/granola.json) |
| [Obsidian](https://github.com/MarkusPfundstein/mcp-obsidian) | Search and edit your vault (needs the Local REST API plugin) | [obsidian.json](../mcp/obsidian.json) |
| [Todoist](https://github.com/Doist/todoist-ai) | Tasks and projects | [todoist.json](../mcp/todoist.json) |
| [Google Workspace](https://github.com/taylorwilsdon/google_workspace_mcp) | Docs, Sheets, Slides, Forms, Tasks, Chat and more beyond the built-in Gmail, Calendar and Drive connectors | [google-workspace.json](../mcp/google-workspace.json) |
| [Postgres](https://github.com/crystaldba/postgres-mcp) | Query and tune a database, read-only by default here | [postgres.json](../mcp/postgres.json) |
| [Supabase](https://github.com/supabase-community/supabase-mcp) | Your Supabase projects, read-only here | [supabase.json](../mcp/supabase.json) |
| [Sentry](https://github.com/getsentry/sentry-mcp) | Errors, issues and traces | [sentry.json](../mcp/sentry.json) |
| [Cloudflare](https://github.com/cloudflare/mcp-server-cloudflare) | Workers, DNS, logs and the rest of your account | [cloudflare.json](../mcp/cloudflare.json) |
| [Grafana](https://github.com/grafana/mcp-grafana) | Dashboards, Prometheus and Loki queries, alerts | [grafana.json](../mcp/grafana.json) |
| [Kubernetes](https://github.com/containers/kubernetes-mcp-server) | Pods, logs, events and resources | [kubernetes.json](../mcp/kubernetes.json) |
| [Apify](https://github.com/apify/apify-mcp-server) | Thousands of ready-made scrapers | [apify.json](../mcp/apify.json) |

Each file is a complete `mcp.json`. Copy the server's entry into your own file, or paste the whole thing into Settings → Connectors. Replace placeholder paths and set the `${VARS}` in your `.env`.

For more servers, see [awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers).

## Official docs

- [Connectors and MCP](https://openworker.com/docs/desktop/connectors/#add-tools-through-mcp)
