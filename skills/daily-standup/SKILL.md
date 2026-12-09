---
name: daily-standup
description: Draft a daily standup (yesterday, today, blockers) from recent commits, tickets and calendar. Use when asked for a standup, daily update or scrum update.
---
Produce a standup the user can paste in ten seconds.

1. Yesterday means the last working day. On Monday that's Friday.
2. Look at, if available: the user's commits and PR activity (git_log in the session folder, or the GitHub/GitLab connector), ticket changes in Jira/Linear/Asana/ClickUp, and today's calendar.
3. Write three short sections:
   - **Yesterday**: 1 to 3 bullets of what got done.
   - **Today**: 1 to 3 bullets, based on in-progress tickets, open PRs and today's meetings.
   - **Blockers**: only real ones. Write "None" if there aren't any.
4. One line per bullet. No ticket numbers without a few words saying what the ticket is.
5. Show it in chat. Don't post it anywhere unless the user asks, and then confirm the channel first.

If there's almost nothing in the sources, say so and ask the user what they worked on instead of padding.
