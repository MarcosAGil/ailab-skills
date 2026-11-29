# Vault: LLM Wiki Schema

A Karpathy-style LLM wiki, opened in Obsidian. Agents write and maintain it; the human reads and browses the graph. Sources go into `raw/` as found; `wiki/` is the compiled, linked knowledge built from them.

- `raw/`: one note per research run. Written once, never edited.
- `wiki/index.md`: one line per wiki page, `[[page]]: summary`. The entry point for recall.
- `wiki/log.md`: append-only record of compiles. A raw note missing from the log is uncompiled.
- `wiki/topics/`: one page per idea, workflow, or question.
- `wiki/tools/`: one page per tool, skill, MCP server, CLI, repo, API, or app.

File names are `kebab-case`. A tool page is named after the tool.

## Raw note

`raw/YYYY-MM-DD-<slug>.md`

```markdown
---
type: raw
question: <the question as asked>
mode: fast | deep
date: YYYY-MM-DD
scouts: [web, social, x, youtube, github]
---

## Answer
<the answer given in chat>

## Findings
- <claim>. <verified | unverified | contested | fast> · [source](url) · <date>
  > <quote>

## Tools
- **<name>** (<kind>): <what it does>. Install: <how>. License: <license>. Signal: <stars, views, vouchers, dated>. [link](url)

## Resources
| Resource | Cost | Format | By | Updated | Covers | Why | Decision |
|---|---|---|---|---|---|---|---|
| [name](url) | free / paid $X | course | author | YYYY-MM-DD | part of the topic | signal | |

## Gaps
- <failed scouts, caps, what was not found>
```

`Resources` appears on topic map runs. `Decision` is the human's: `use`, `skip`, or blank until decided. The compiler copies the table into the topic's wiki page and preserves existing decisions.

A fast run marks its findings `fast`: sourced and dated, not cross-checked.

## Wiki page

```markdown
---
type: topic | tool
updated: YYYY-MM-DD
sources: ["[[raw-note-name]]"]
---
```

Tool pages add `kind`, `url`, `install`, `license`, `first_seen`, `last_checked`.

Open with a two-line summary a beginner can follow. Then the substance: each claim followed by its source link and date, unverified claims labelled, contested claims showing both sides. Link every related page with `[[wikilinks]]`.

## Compile

Given one raw note:

1. For each finding and each tool, update the page that owns it, or create that page.
2. Newer dated evidence replaces older; note in the page what changed and when.
3. Add or refresh the page's line in `wiki/index.md`.
4. Append to `wiki/log.md`: `YYYY-MM-DD · [[raw-note]] · pages touched`.

Done when every finding and tool in the raw note lives on a wiki page, each touched page is in the index, and the log has the line.
