---
name: weekly-status
description: Write a weekly status update from this week's commits, tickets, docs and calendar. Use when asked for a status update, weekly report, or what did I do this week.
---
Build a status update someone can read in under a minute.

1. Pin down the range and the reader. Default to Monday through today. If the user didn't say who it's for (manager, team channel, client), ask once with ask_user, then go with their answer.
2. Gather what happened, from whatever is connected. Skip a source quietly if it isn't, but list skipped sources at the end.
   - GitHub or GitLab: PRs merged, PRs opened, reviews given, issues closed.
   - Jira, Linear, Asana or ClickUp: tickets moved to done, tickets started, anything blocked.
   - Calendar: meetings that produced a decision. Ignore recurring 1:1s unless something came out of them.
   - Files in the session's folder: notes, docs edited this week.
3. Group by outcome, not by tool. "Shipped the export button" beats "Merged PR #412, closed LIN-88".
4. Write it with these sections, skipping any that would be empty:
   - **Done**: 3 to 6 bullets, most important first.
   - **In progress**: what's moving and roughly where it is.
   - **Blocked / needs help**: who or what it's waiting on.
   - **Next week**: 2 to 4 bullets.
5. Keep it under 250 words. No filler like "productive week". Link PRs and tickets where you have the URL.
6. Save it as `status-YYYY-MM-DD.md` in the session folder (or show it in chat if there's no folder) and show it to the user.
7. Never post or send it on your own. If the user wants it in Slack or email, show the exact text and destination and ask first.

If you couldn't verify something (a ticket you only saw mentioned, not the ticket itself), mark it with "(unconfirmed)" rather than leaving it out or stating it as fact.
