# Text your coworker from your phone

Telegram and Slack are two-way connectors. Once one is set up you can message your coworker from anywhere, it runs the task on your computer (or your [always-on machine](linux-and-servers.md)), replies in the same chat, and asks you to approve things right there.

Telegram is the fastest to set up. Slack is better if your team already lives there.

## Telegram (about 3 minutes)

1. In Telegram, open a chat with **@BotFather**.
2. Send `/newbot`, pick a display name, then a username ending in `bot`.
3. BotFather replies with a token like `123456:ABC-DEF…`. Copy it.
4. In OpenWorker: **Settings → Connectors → Telegram**, paste the token, connect.
5. Send your new bot any message from your phone.
6. Back in the connector, click **Capture** next to **Allowed user IDs**. It grabs your Telegram user ID from that message.

Don't skip step 6. The allowed list is what stops anyone who finds your bot's username from giving your coworker orders. Add more people later as comma-separated IDs.

## Slack

**The easy way:** if you're signed in to OpenWorker Cloud, Settings → Connectors → Slack offers a one-click connect. Then mention the bot in a thread; the task runs on your desktop and the answer comes back to the thread.

**Your own Slack app (no cloud account needed):**

1. Go to [api.slack.com/apps](https://api.slack.com/apps) → **Create New App** → **From scratch**.
2. **Settings → Socket Mode:** turn it on and create an app-level token with the `connections:write` scope. It starts with `xapp-`.
3. **Features → Interactivity & Shortcuts:** turn Interactivity on. No request URL needed in Socket Mode. Without this, the Approve and Deny buttons don't work.
4. **OAuth & Permissions → Bot Token Scopes:** add
   `chat:write`, `files:write`, `app_mentions:read`, `im:history`, `channels:history`, `groups:history`, `users:read`, `channels:read`, `groups:read`
5. **Install to Workspace** and copy the Bot User OAuth Token (`xoxb-…`).
6. In OpenWorker, paste both tokens into the Slack connector and connect.
7. DM the bot, or invite it to a channel with `/invite @yourbot`.

If the bot never sees your messages, open **Event Subscriptions**, switch it on, and under **Subscribe to bot events** add `message.im`, `message.channels` and `message.groups`. For DMs, also check **App Home → Messages Tab** and allow users to send messages. Reinstall the app after changing scopes or events.

Use **Allowed user IDs** here too, so only you (or your team) can send tasks.

## What it's good for

- "Summarize my unread email and tell me what needs a reply today."
- "What's on my calendar tomorrow? Move the 3pm to Thursday if Thursday's free." (It'll ask before changing anything.)
- "Check if CI passed on my last PR."
- "Pull yesterday's numbers from PostHog and send me five bullets."
- Approving a step from an [automation](automations.md) that's waiting on you.

## Keep in mind

- **Your computer has to be on.** The chat app is a remote control, not a server. For "works while my laptop sleeps", put OpenWorker on a [remote machine](linux-and-servers.md) or turn on **Keep this system awake**.
- **Messages are untrusted input.** Even with an allowlist, a forwarded message or a pasted email is just text. OpenWorker treats incoming messages as data, not as permission, and approval cards still apply.
- **WhatsApp is outbound only.** A coworker can send you WhatsApp messages but can't take orders over it. Discord can read channels and send messages through a bot.
