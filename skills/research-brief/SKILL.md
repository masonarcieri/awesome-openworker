---
name: research-brief
description: Research a question on the web and write a sourced brief with a clear answer, the evidence, and what's uncertain. Use when asked to research, look into, compare or find out about something.
---
Answer the question with evidence the user can check.

1. Restate the question in one line. If it's vague in a way that changes the answer (which country, which time period, for what purpose), ask once.
2. Plan 4 to 8 searches with todo_write. Search each sub-question separately instead of one big query.
3. Use web_search, then web_fetch the most promising pages. Prefer primary sources: official docs, the company's own site, papers, government data, filings. Use news and blogs for context, not as the only source for a key fact.
4. For every important claim, note the source URL and the date of the page. Drop anything you can only find on one low-quality site.
5. If sources disagree, say so and say which one you trust more and why.
6. Write the brief:
   - **Answer**: two or three sentences up top. Commit to an answer if the evidence supports one.
   - **What the evidence says**: grouped by theme, with inline links.
   - **What's uncertain**: gaps, conflicts, things that may have changed.
   - **Sources**: the list of URLs you actually used.
7. Save it as `brief-<topic>.md` in the session folder, or show it in chat if there's no folder.

Don't copy long passages from sources. Summarize in your own words and link. Never cite a page you didn't open.
