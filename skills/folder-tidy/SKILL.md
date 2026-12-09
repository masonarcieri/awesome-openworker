---
name: folder-tidy
description: Organize a messy folder (Downloads, Desktop, a project dump) by proposing a structure, getting approval, moving files and writing an undo log. Use when asked to clean up, sort or organize files.
---
Tidy a folder without losing or breaking anything.

1. Work only inside the folder the user shared. List it with list_files, including file sizes and modified dates. Don't touch subfolders that already look organized unless asked.
2. Propose a structure before moving anything. Default:
   - by type: `Documents/`, `Images/`, `Spreadsheets/`, `Archives/`, `Installers/`, `Code/`, `Audio-Video/`, `Other/`
   - for Downloads, put anything older than 90 days under `Old/` as well.
   Show the plan as a table: file pattern, count, destination. Mention duplicates (same name and size) and very large files separately.
3. Wait for the user to approve or change the plan.
4. Move files with the shell, one category at a time. Never overwrite: if a name already exists at the destination, add ` (2)` before the extension.
5. Never delete anything, including duplicates and empty-looking files. Put suspected duplicates in `Duplicates/` for the user to review.
6. Write `tidy-log-YYYY-MM-DD.csv` in the folder with one row per move: original path, new path. Also write `undo-tidy-YYYY-MM-DD` as a script for the current OS (`.ps1` on Windows, `.sh` elsewhere) that moves everything back.
7. Finish with a summary: how many files moved where, what was left alone and why, where the log and undo script are.

Skip files that are open or locked and list them at the end. Don't open or read file contents unless the user asks you to sort by content.
