---
name: data-cleanup
description: Clean a messy CSV or spreadsheet (headers, types, dates, duplicates, blanks) into a tidy copy and explain every change. Use when asked to clean, fix, normalize or dedupe a data file.
---
Return a clean copy of the data and an honest account of what changed.

1. Never edit the original. Work on a copy named `<name>-clean.<ext>`.
2. Profile the file first: row and column count, header row location, column types as they actually are, blank counts, obvious junk rows (totals, notes, repeated headers). For Excel files, look at every sheet and ask which ones matter.
3. Show the user what you found and the fixes you plan, then go ahead unless something is ambiguous. Typical fixes:
   - one header row, clean names (`snake_case`, no spaces or symbols)
   - trimmed whitespace, consistent casing for categories
   - dates in ISO format `YYYY-MM-DD`; say which input format you assumed (is 03/04 March 4 or April 3?)
   - numbers stored as text converted; currency symbols and thousands separators removed into a numeric column
   - exact duplicate rows removed; near-duplicates flagged, not removed
   - blanks left blank. Don't fill missing values unless the user asks, and then say how.
4. Write the work as a script (Python with pandas if available, otherwise whatever the machine has) saved next to the data, then run it. The script is the record of what happened and can be rerun.
5. Check the result: row counts before and after, a few sample rows side by side, totals of key numeric columns before and after.
6. Write `cleanup-notes.md`: every change, how many rows it touched, every assumption, and anything that still looks wrong.

If a fix would change meaning (merging categories, dropping outliers), ask first.
