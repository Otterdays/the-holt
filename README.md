# The Holt

![Clo the map-otter running through the demo project, entering folders, looking at a file and searching](assets/the-holt.gif)

A `map-project` skill for Claude Code that can turn a codebase into an explorable game. A small otter named Clo swims through your project: folders are lodges you walk into, files are stones you can look at, and a search ("sniff") finds things by idea.

When the skill runs it asks you to choose:

- **A. The Holt.** Builds the index map, then generates `THE_HOLT.html`, a single file that opens in any browser.
- **B. Index map.** The original process: `PROJECT_MAP.md` and per-folder `_MAP.md` files for future agents.

The game is built from the maps, so it only shows what the maps say.

## Layout

| Path | What it is |
| --- | --- |
| `skill/map-project/SKILL.md` | The skill, including the A/B choice and map format rules |
| `skill/map-project/check_maps.py` | Checks that every path in the maps exists |
| `skill/map-project/holt/BUILD.md` | The Holt build step, read only when option A is chosen |
| `skill/map-project/holt/build_world.py` | Converts the file tree and maps into world data and embeds it in the template |
| `skill/map-project/holt/holt_template.html` | The game: canvas and DOM, no dependencies |
| `demo/brookside-market/` | A sample project with maps and a generated `THE_HOLT.html` |
| `DESIGN.md` | Character, vocabulary, visual rules, voice and data format |

## Install

Copy `skill/map-project/` (the whole folder, including `holt/`) into your skills folder, for example `~/.claude/skills/map-project/`. Then say "map this codebase" in a project.

## Try the demo

Open `demo/brookside-market/THE_HOLT.html` in a browser. Controls: `WASD` or arrows move, `Shift` runs, `E` looks, `/` searches, `Esc` closes. Walk into a lodge door to enter a folder, and swim off the south edge to go back up.

To rebuild it yourself:

```
python skill/map-project/holt/build_world.py demo/brookside-market
```

Requires Python 3. The demo `.env` is left out of this repository on purpose, so a rebuild shows one fewer locked chest.
