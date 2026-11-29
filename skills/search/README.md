<p align="center"><img src="assets/AILL.png" alt="Ailendra Labs" width="120"></p>

> **Skill oficial de la comunidad de Ailendra Labs**, parte del sistema de producción audiovisual de AILAB.
> Versión 1.1.0 · © 2026 Marcos A. Gil · Ailendra Labs. Licencia MIT.

Motor de investigación con varias fuentes: web, redes, X, YouTube y GitHub, con citas fechadas y una wiki local que crece con cada búsqueda. Se invoca con `/search` y **responde siempre en castellano**.

# /search: Multi-Source Research Skill + Obsidian LLM Wiki

Run `/search <question>` in **Claude** or **ChatGPT**.

It fans out parallel scouts across **Parallel** (web), **last30days** (social), **X** (via `twitterapi.io`), **YouTube** (transcripts), **GitHub**, and optional **Agent Wikis**, cross-checks key claims in `--deep` mode, answers with dated citations, and compiles every run into a local Obsidian-compatible LLM wiki (`~/vault`) so every future search starts from what you already know.

## Usage

- `/search <question>`: fast mode (~2 minutes, single focused question)
- `/search <question> --deep`: deep mode (3-5 sub-questions + independent claim refutation)
- `/search <question> --vault ~/my-vault`: use a custom Obsidian vault folder

## Environment Setup

Any scout without credentials simply skips cleanly and is noted in the Gaps line; the remaining scouts still run. Start with `web` (Parallel) and `github` (`gh`), then add `x`, `social`, and `youtube`.

Store keys in your shell environment or in `~/.config/search.env` (never commit keys to git):

```bash
# Required for web scout (parallel.ai)
export PARALLEL_API_KEY="your_parallel_api_key"

# Required for X scout (twitterapi.io)
export TWITTERAPI_IO_KEY="your_twitterapi_io_key"

# Optional: YouTube Data API search (yt-dlp handles search + transcripts without a key)
export YOUTUBE_API_KEY="your_youtube_api_key"

# Optional: Agent Wikis (agentwikis.com)
export AGENTWIKIS_API_KEY="your_agentwikis_api_key"
```

### Tool Requirements

| Scout | Engine | Setup |
|---|---|---|
| `web` | Parallel Search & Extract API | Set `PARALLEL_API_KEY` from [parallel.ai](https://parallel.ai) |
| `x` | TwitterAPI.io | Set `TWITTERAPI_IO_KEY` from [twitterapi.io](https://twitterapi.io) |
| `social` | `last30days` | Install the [last30days skill](https://github.com/mvanhorn/last30days-skill) (Python 3.12+) |
| `youtube` | `yt-dlp` (+ optional YouTube Data API) | Install `yt-dlp` (`brew install yt-dlp` or `pip install yt-dlp`) |
| `github` | GitHub CLI | Install `gh` and run `gh auth login` |
| `wikis` | Agent Wikis (optional) | Set `AGENTWIKIS_API_KEY` from [agentwikis.com](https://agentwikis.com) |

## Vault (Obsidian LLM Wiki)

On the first run, `/search` automatically scaffolds `~/vault` from `assets/vault-template/` if it does not exist yet:

- `raw/`: immutable dated notes from every search run
- `wiki/index.md`: single-line directory used for fast recall before launching scouts
- `wiki/log.md`: append-only compile log
- `wiki/topics/`: compiled topic pages with `[[wikilinks]]`
- `wiki/tools/`: compiled tool, CLI, MCP, and API pages

Open `~/vault` as a vault in Obsidian to browse the graph view as your research compounds.

## Package Structure

- `SKILL.md`: orchestration workflow (`recall -> route -> scout -> refute -> file -> answer`)
- `references/sources.md`: exact commands and output schema for every scout and refuter
- `references/vault-schema.md`: note templates and wiki compile rules
- `assets/vault-template/`: starter Obsidian vault scaffold

## Licencia

© 2026 Marcos A. Gil · Ailendra Labs. Se publica con licencia MIT. Las herramientas y servicios de terceros que utiliza se rigen por sus propias licencias y condiciones.
