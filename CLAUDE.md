# Vault Schema

This vault is a compiled wiki. Raw notes are the source of truth; the wiki is a maintained synthesis of them. Read this file before changing anything in the vault.

## Folder rules

- `raw/` holds the user's original notes. **Read-only.** Never edit, rename, move, or delete anything in `raw/`. Read it only to ingest or to verify a claim.
- `wiki/` holds pages written and maintained by Claude. This is the only place pages are created or edited.
- `wiki/index.md` is the catalog of every wiki page.
- `wiki/log.md` is the append-only record of changes. Never rewrite or delete existing entries; only add to the end.
- `command-src/` holds source copies of the project slash commands. The user copies them into `.claude/commands/` by hand.
- `CLAUDE.md` (this file) is the schema. Change it only when the user asks.

## Page format

Every wiki page uses this structure:

```markdown
# Page Title

One-line summary of the concept.

## Body

Content. Every claim here must trace to a raw note.

## Sources

- raw/2026-11-02-starter-basics.md

## Related

- [[other-page-name]]
```

- The one-line summary sits directly under the title.
- **Sources** cites raw files by their exact filename (with the `raw/` prefix). Every page must have at least one source.
- **Related** lists `[[wikilinks]]` to other wiki pages. Link related pages in both directions.

## Naming and scope

- File names are lower-kebab-case: `sourdough-starter.md`, not `Sourdough Starter.md` or `sourdough_starter.md`.
- The file name (without `.md`) is the wikilink target: `[[sourdough-starter]]`.
- One concept per page. If a page covers two ideas, split it.
- The page title matches the concept it covers.

## Traceability

- Every claim must trace back to a raw note. If a fact is not in `raw/`, do not write it into the wiki.
- When raw notes disagree, record both claims with their sources and flag the conflict. Do not silently pick one.
- Do not add general knowledge that no raw note supports, even if it is correct.

## Index and log

- `wiki/index.md` has one line per page: `- [[page-name]] — one-line summary`. Keep it sorted alphabetically by page name.
- `wiki/log.md` entries use this heading format, newest at the bottom:

  ```markdown
  ## [YYYY-MM-DD] action | subject

  - Detail line
  ```

  Actions include `setup`, `ingest`, `update`, `lint`, and `note`.

## Commands

- `/ingest <raw-file>`: turn one raw note into or update wiki pages, then update the index and log.
- `/query <question>`: answer from the wiki only, with citations. Writes nothing.
- `/lint`: read-only health check. Reports problems in chat; writes nothing.
- `/log <note>`: append a dated entry to `wiki/log.md`.
