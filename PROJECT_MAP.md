# Project Map: The Holt
Last mapped: 2026-11-26 · commit fb8cbf8 · by Claude Opus 5.5

## What this is
A `map-project` skill for Claude Code. It indexes a codebase into PROJECT_MAP.md and per-folder _MAP.md files for agents. Optionally it builds THE_HOLT.html, a single-file browser game where an otter (Clo) explores the project. The repo also holds a sample shop project (`demo/brookside-market/`) that was mapped with the skill. Languages: Python (builder), plain HTML/JS/canvas (game), Markdown (skill).

## How to run
- Rebuild the demo game: `python skill/map-project/holt/build_world.py demo/brookside-market` (Python 3, writes THE_HOLT.html into the given root)
- Optional flags: `--out`, `--json` (see build_world.py in `skill/map-project/holt/`)
- Check map paths: `python skill/map-project/check_maps.py <project root>` (prints `All paths OK`)
- View the demo: open `demo/brookside-market/THE_HOLT.html` in a browser
- Install the skill: copy `skill/map-project/` (whole folder) into your skills folder, e.g. ~/.claude/skills/
- No tests, no package manifest.

## Layout
| Folder | What lives there | Map |
|---|---|---|
| `skill/map-project/` | The skill: instructions plus the Holt builder | this file |
| `skill/map-project/holt/` | Python builder and HTML game template | this file |
| `demo/brookside-market/` | Separate sample project (Node/React shop) with its own maps | `demo/brookside-market/PROJECT_MAP.md` |
| `assets/` | `the-holt.gif`, the demo recording shown in the README | this file |

## Files (root and folders without their own map)
| File | What it does | Key symbols |
|---|---|---|
| `README.md` | Overview, layout table, install, demo controls | n/a |
| `DESIGN.md` | Holt character, lexicon, visual rules, voice, controls, world data contract, known limits | n/a |
| `skill/map-project/SKILL.md` | The skill. Mode choice (A Holt / B index), hard rules, map format rules, Steps 0-7, UPDATE MODE | n/a |
| `skill/map-project/check_maps.py` | Step 4 path checker: every backticked path in the maps must exist. Skips routes and skipped folders | n/a |
| `skill/map-project/holt/BUILD.md` | Step 7 detail (option A only): run the builder, read warnings, world words | n/a |
| `skill/map-project/holt/build_world.py` | Reads file tree plus maps, writes world JSON into the template | `main()`, `walk()`, `classify()`, `is_secret()`, `sections()`, `table_rows()`, `connects()`, `finish()` |
| `skill/map-project/holt/holt_template.html` | The game: sprites, rooms, input, notes panel, search. Placeholder __WORLD_JSON__ is replaced at build time. `window.HOLT` is a debug handle | `otter()`, `buildRoom()`, `enterRoom()`, `travel()`, `sniffItems()`, `update()`, `render()` |
| `AGENTS.md`, `CLAUDE.md` | Agent instructions: the PROJECT-MAP block only | n/a |
| `.gitignore` | Ignores .claude, .impeccable, skill/_backup, the demo .env, node_modules | n/a |

## Quick lookup
| Looking for… | Go to |
|---|---|
| what the skill does / its steps | `skill/map-project/SKILL.md` |
| the A/B mode question (Holt vs index) | `skill/map-project/SKILL.md`, section "Choose a mode" |
| the Holt build step | `skill/map-project/holt/BUILD.md` (SKILL.md "Step 7" points there) |
| the path checker / why a path is flagged | `skill/map-project/check_maps.py` |
| map format rules (why Markdown, no CSV/JSON/YAML frontmatter) | `skill/map-project/SKILL.md`, section "Step 3", "Format rules" |
| how the map is parsed into game data | `skill/map-project/holt/build_world.py` → `main()` |
| which files count as source/config/doc/asset/secret | `skill/map-project/holt/build_world.py` → `classify()` |
| folders the builder skips | `skill/map-project/holt/build_world.py` → `SKIP_DIRS` |
| secret-file filename rules | `skill/map-project/holt/build_world.py` → `is_secret()`, `SECRET_RE`, `SECRET_WORD_RE` |
| which folders mark tests | `skill/map-project/holt/build_world.py` → `TEST_DIRS` |
| debug handle for driving the game from a browser console | `skill/map-project/holt/holt_template.html` → `window.HOLT` (`objs()`, `travel()`, `open`) |
| language colors / file kind names | `skill/map-project/holt/holt_template.html` → `LANGCOL`, `KIND` |
| otter sprite and animation | `skill/map-project/holt/holt_template.html` → `otter()` |
| NPC/narrator text, game wording | `skill/map-project/holt/holt_template.html` → `VOICE`; wording rules in `DESIGN.md` |
| room layout, doors, objects | `skill/map-project/holt/holt_template.html` → `buildRoom()` |
| movement, collisions, keys | `skill/map-project/holt/holt_template.html` → `update()`, `blocked()` |
| search ("sniff") | `skill/map-project/holt/holt_template.html` → `sniffItems()` |
| world JSON shape | `DESIGN.md`, section "World data contract" |
| game controls (incl. Shift to run) | `README.md` or `DESIGN.md` section "Controls" |
| **how to add a new file kind** | add a branch in `classify()` in `skill/map-project/holt/build_world.py`, then a `KIND` entry and sprite in `skill/map-project/holt/holt_template.html` |
| **how to add a language color** | add to `LANG` in `skill/map-project/holt/build_world.py` and `LANGCOL` in `skill/map-project/holt/holt_template.html` |
| **how to change the map format the skill writes** | `skill/map-project/SKILL.md` "Step 2", then keep `sections()`/`table_rows()` in `skill/map-project/holt/build_world.py` in sync |
| **how to change the demo** | edit files under `demo/brookside-market/`, update its maps, re-run the build command above |
| the sample shop's code | `demo/brookside-market/PROJECT_MAP.md` |

## Not mapped
- .claude (local launch config), .impeccable (tool cache), skill/_backup: gitignored, not mapped.
- demo .env: gitignored, does not exist in the repo.
- `demo/brookside-market/`: has its own maps; not described here beyond the pointer above.
- demo THE_HOLT.html: generated output, not read.
- `assets/the-holt.gif`: one recording, not described further.

## Known oddities
- Two skills share the name map-project: this one (A/B choice) and an older index-only built-in (`anthropic-skills:map-project`). Check which one ran.
- The committed demo THE_HOLT.html was built with a local demo .env present, so a rebuild from a clean clone shows one fewer Locked Chest and differs from the committed file.
