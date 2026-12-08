# Contributing

Thanks for helping. Anything that makes OpenWorker more useful belongs here: a coworker you made, a skill, an MCP server that works well with it, a guide, an article worth reading.

## Adding a link

- Use the format `- [Name](link) - Description.`
- The description starts with a capital letter, ends with a period, and says what it is or why it's useful. Don't just repeat the name.
- Put it at the bottom of the right section.
- One pull request per item, with a title like `Add Foo`.
- It should be about OpenWorker or clearly useful with it, and you should have used or read it.
- No link shorteners, tracking parameters or paywalled pages without saying so.
- Self-promotion is fine if it's genuinely useful.

## Adding a skill

1. Create `skills/<name>/SKILL.md`. The name is lowercase with dashes.
2. Frontmatter is `name` and a **one-line** `description` that says what it does and when to use it. No quotes, no folded or multi-line YAML. [Why](guides/write-a-skill.md#what-openworker-actually-reads).
3. Write numbered steps. Say where the output goes, what it looks like, and what it must never do on its own (send, post, delete).
4. Import it into OpenWorker and run it on a real task before opening the PR. Say in the PR what you tested it with (model, connectors).
5. Add a row to [skills/README.md](skills/README.md) and an item to the Skills section of the main README.

## Adding a coworker

1. Create `coworkers/<id>/manifest.md` and, if it has skills, `coworkers/<id>/skills/<name>/SKILL.md`. Nothing else in that folder: any other `.md` file would be installed as a second coworker.
2. Follow [Make a coworker](guides/make-a-coworker.md). Use the smallest set of `tools` and `connectors` that does the job.
3. Install it from the folder and run a real task with it.
4. Add it to [coworkers/README.md](coworkers/README.md) and the Coworkers section of the main README.

If your coworker lives in its own repo, just add a link under **Community** instead.

## Adding an MCP config

Add `mcp/<server>.json` as a complete `{"mcpServers": {...}}` file. Use `${VARS}` for secrets, read-only flags where the server has them, and a short server name. Link the server's real repo in the README and the MCP guide.

## Checks

Before opening a PR:

```sh
python scripts/sync.py
python scripts/validate.py
npx awesome-lint
```

`sync.py` copies skills from `/skills` into the coworkers that bundle them, and `validate.py` checks skills and coworker manifests against the rules OpenWorker's loader applies. The same checks run on every pull request.

## Fixing things

OpenWorker changes fast. If a guide is out of date, a link is dead or a setting moved, a PR fixing it is just as welcome as a new item. Link the source (docs page, release note or code) so it's easy to check.
