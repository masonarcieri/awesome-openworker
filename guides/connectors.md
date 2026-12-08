# Every built-in connector

Connect them in **Settings → Connectors**, then switch on the ones a conversation should use. Connecting an app gives a coworker nothing on its own until you enable it for the task, and anything that sends, posts or changes something still goes through approvals.

After connecting something new, **start a new conversation**. Existing chats keep the tools they started with.

## Messaging (two-way)

You can message your coworker from these, and it can reply. See [Text your coworker](phone.md).

| Connector | What it can do |
| --- | --- |
| Telegram | Two-way chat with your own bot |
| Slack | Two-way. One click through OpenWorker Cloud, or your own Slack app over Socket Mode. Mention the bot in a thread and the task runs on your computer |
| Discord | Read channels and send messages through a bot |
| WhatsApp | Send messages through Meta's Cloud API. Outbound only |

## Email and calendar

| Connector | What it can do |
| --- | --- |
| Gmail | Search, summarize, draft and send |
| Google Calendar | Read availability, summarize schedules, create events |
| Outlook | Microsoft 365 mail and calendar: search, draft, send, manage events, answer invites |
| Email (IMAP) | Read, search and send from any IMAP account: iCloud, Fastmail, your own domain |

## Code and engineering

| Connector | What it can do |
| --- | --- |
| GitHub | Issues, pull requests, repo files, CI status. Mentions can reach your computer through the GitHub App |
| GitLab | Issues and merge requests, GitLab.com or self-hosted |
| Linear | Search, read and create issues |
| Jira | Search, summarize, create and update issues |
| PostHog | Query events, funnels and saved insights |
| Mixpanel | Query events and segmentation |
| Amplitude | Chart data: active users, event totals |

## Docs and files

| Connector | What it can do |
| --- | --- |
| Notion | Search, read pages, query databases, create pages |
| Confluence | Search spaces, read pages, draft docs |
| Google Drive | Search, browse and read. Read-only |
| Dropbox | Search, browse and read. Read-only |
| Box | Search, browse and read. Read-only |
| Figma | Read files and comments, export assets |
| Canva | Browse, create and export designs |
| Docusign | Track agreements, check status, send for signature |

## Projects and tasks

| Connector | What it can do |
| --- | --- |
| Asana | Search and read tasks and projects; create, update, comment |
| ClickUp | Search tasks and docs; create and update |
| monday.com | Read boards and items, create items, post updates |

## Sales and support

| Connector | What it can do |
| --- | --- |
| HubSpot | Search CRM records, log notes and tasks, update records. No deletes |
| Close | Read and update leads, contacts and opportunities |
| Attio | Read objects, records and notes |
| Apollo.io | Enrich people and companies, search the B2B database |
| Hunter | Find and verify work email addresses by domain |
| Zendesk | Search tickets, summarize the customer, draft replies |
| Stripe | Customers, charges and invoices. Read-only |

## Web

| Connector | What it can do |
| --- | --- |
| Browser | Navigate, read and act on websites, with approval |

## Listed but not available yet

QuickBooks, Datadog, Salesforce, Descript, Clay and PagerDuty show up in the source as coming soon. Until they land, an [MCP server](mcp.md) is the way in for most of them.

## Notes

- **Read-only means read-only.** Google Drive, Dropbox, Box and Stripe can't change anything, so for "update this doc" tasks use Notion, Confluence, or an MCP server like [Google Workspace](../mcp/google-workspace.json).
- **Coworkers get an allowlist.** A coworker manifest lists the connectors it may use (`connectors: [gmail, slack]`). Even if you've connected twenty apps, that coworker sees only its list.
- **Remote machines may need their own sign-in** for some connectors. See [Linux and servers](linux-and-servers.md#5-use-it).
- **Something missing?** Check [MCP servers](mcp.md) first, then the [issue tracker](https://github.com/andrewyng/openworker/issues) for an existing request.

Source of truth: [`coworker/connectors/descriptors.py`](https://github.com/andrewyng/openworker/blob/main/coworker/connectors/descriptors.py) in the OpenWorker repo, and the [Connectors docs](https://openworker.com/docs/desktop/connectors/).
