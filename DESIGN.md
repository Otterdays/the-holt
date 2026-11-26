# The Holt: design and language

The Holt is a top-down, explorable map of a codebase. A small otter named Clo swims and walks through your project. Folders are lodges you can enter. Files are stones, scrolls and lanterns you can look at. Every word in it comes from the project map that the `map-project` skill already writes, so the game never knows more than the map does.

"Holt" is the old word for an otter's den. The whole world is a watershed, and the project is the river system the otter lives in.

## How it fits the skill

`map-project` now offers two outputs:

- **Option A, The Holt.** Builds the index map (Steps 0 to 4 of the skill), then converts it into `THE_HOLT.html`, a single file that opens in any browser.
- **Option B, Index map.** The original process. Nothing changed.

The game is a view of the maps, not a second source of truth. `holt/build_world.py` reads the real file tree for structure and `PROJECT_MAP.md` plus each `_MAP.md` for meaning, then embeds the result as JSON in `holt/holt_template.html`. If a file has no description, the game says so honestly instead of inventing one.

## Clo, the map-otter

Clo is a humanoid otter: upright, expressive, small enough to look curious in a big world. The look is Claude-inspired without copying a logo.

| Part | Spec |
| --- | --- |
| Coat | Clay orange, `#D97757` family, darker shade for outline and tail |
| Face | Wide flat head, low side-set ears, cream muzzle, long whiskers, small dark nose |
| Belly | Cream, with a small yellow spark emblem |
| Gear | Teal scarf and satchel (the map case) |
| Tail | Thick, tapered, always visible, wags when idle |
| Motion | 4-frame walk in three directions (left is the right frame mirrored). In water only the upper body shows, with ripples |

## The lexicon

The metaphor is applied the same way everywhere, in the world, the panels, the search and the docs.

| Codebase thing | In the Holt |
| --- | --- |
| Project | Watershed |
| Root folder | The Landing (a meadow) |
| Folder | Lodge. Walk into its door to enter the den inside |
| Source file | Rune Stone, tinted by language |
| Config file | Acorn |
| Doc or README | Scroll |
| Test | Weir |
| Asset | Shell. Eight or more fold into one pile |
| Secret file | Locked Chest. It exists. Clo never opens it |
| Entry point | Lantern, glowing |
| Key functions and classes | Runes |
| Keywords | Scents |
| Search | Sniff (`/`) |
| What a file uses | Upstream |
| What uses a file | Downstream |
| Network calls and routes | Channels |
| "How do I add a new X" rows | Recipes, on the Recipe board |
| Quirks and traps | Snags, in the Snag log |
| How to run, last mapped | Trailhead sign, Tide mark |
| Skipped or not mapped | Fog banks |
| Too many items to show | Drift pile |
| Back to the parent folder | The ford (swim off the south edge) |

## Visual language

- Top-down pixel art on a 16 px tile grid, drawn procedurally on a canvas, scaled by whole numbers so pixels stay crisp.
- Each depth has its own biome. Depth 0 is a sunny meadow with trees. Depth 1 is a soil den with a brick wall. Depth 2 and deeper is a teal den, dimmer, with floating motes. A vignette deepens the darkness the further down you go.
- A band of water runs along the south edge of every room. Stepping stones mark the ford that leads back up. Clo swims through the water.
- Lodges are domes of sticks, each with a door and a label such as `src/ · 2+5` (2 subfolders, 5 files).
- Panels, banners and search are HTML laid over the canvas, in a warm dark palette with clay and cream accents. Headings use Pixelify Sans. Body text and map labels use monospace, because small pixel-font digits were unreadable.
- Contrast rule: light tags carry dark ink. Dark tags carry light ink.

## Voice

Clo is warm, curious and short. Puns are rare. Rules:

1. Facts first. File names, paths, function names and commands appear verbatim in monospace. They are never rephrased in otter.
2. One flavour line per panel at most, in italics (for example "Fresh carvings. These do the real work.").
3. Say what you do not know. A stone without a description says "No notes yet" rather than guessing.
4. Never reveal secrets. A Locked Chest shows its name and "exists, not opened".
5. Short labels. "Look at Checkout.jsx", not "Press E to view more information about this file".

Sample lines: "Welcome to the water. Here is the short version." / "I keep out of the fog. The map skips it on purpose." / "Mind the logs. These trip people up."

## Controls

`WASD` or arrows move. `Shift` runs. `E`, `Enter` or `Space` looks at what is in front of Clo. `/` or `Tab` opens Sniff. `Esc` closes panels. Walking into a lodge door enters it. Swimming off the south edge goes up one level. Links inside panels jump straight to that file.

## World data contract

`build_world.py --json world.json` writes the data the game consumes:

- `project`: `name`, `what`, `run[]`, `mapped`, `commit`, `by`
- `root`: a folder node. Folders have `type: "folder"`, `name`, `path`, `purpose`, `keywords[]`, `uses[]`, `usedBy[]`, `channels[]`, `mapped`, `children[]`
- Files have `type: "file"`, `name`, `path`, `kind` (source, config, doc, test, asset, secret), `lang`, `what`, `symbols[]`, `flags[]`, `mapped`
- `lookup[]`: `q`, `targets[]`, `symbols[]`, `note`
- `recipes[]`: the same shape as lookup rows whose question matches "how to add a new"
- `snags[]`: `text`, `paths[]`
- `fog[]`: `name`, `note`

Every path in the world must exist on disk. The converter prints warnings for paths it cannot resolve.

## Known limits

- A very large folder shows only part of its files, then a Drift pile with the rest.
- Maps that were never written for a folder produce a den with no description. The converter reports the coverage percentage.
- The game is a human tool. Agents should keep reading `PROJECT_MAP.md`. The `CLAUDE.md` and `AGENTS.md` block tells them to ignore `THE_HOLT.html`.
