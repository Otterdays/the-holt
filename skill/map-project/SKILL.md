---
name: "map-project"
description: "Build or refresh a map of a codebase so future agents (and people) find files fast. Offers two choices: an index map (PROJECT_MAP.md plus per-folder _MAP.md files, wired into CLAUDE.md and AGENTS.md) or The Holt, an explorable top-down game map built from the same index. Use when asked to map or index a codebase, help future agents navigate it, make a game or visual map of it, or update the project map."
---

# Project Map

> **For the human:** If this is installed as a skill, just say *"map this codebase"* in the
> project. You will be asked to pick one of two options: the **index map** (plain files for
> agents) or **The Holt** (the same index, plus an explorable game you open in a browser).
> Otherwise say: *"Read PROJECT_MAP_PROTOCOL.md on my Desktop and follow it for this project."*
> After big changes: *"update the project map"*.

## The goal

You are building an **index** of this project for future agents, not documentation.
**Success looks like this:** a future agent with no context gets a question like "where is
X?" or "how do I add a new Y?". It reads at most two small map files, then opens the right
file on the first try, without searching the file tree.

**Read this whole file before you start.**

## Before you start

- **You need access to the project's files.** If you're in a chat that can't see the user's
  files, tell the user to open the project in Claude Code (or connect the folder) and stop.
- **Project root:** the folder the user is in or named, which normally holds `.git`,
  `package.json`, `*.sln`, `*.project.json`, `Cargo.toml`, `pyproject.toml`, `ProjectSettings/`,
  `project.godot`, etc. If the folder holds several separate projects (e.g. the home folder),
  ask which one to map.
- **If `PROJECT_MAP.md` already exists at the root**, use UPDATE MODE (at the bottom of this file).

## Choose a mode (ask this first)

Before doing any work, ask the user to pick one. Use the AskUserQuestion tool if you have it,
or ask in plain text. Offer exactly these two options, and put the first one first:

- **A. The Holt (explorable game map).** A top-down pixel-art map where a small otter named
  Clo swims through the project. Folders are lodges you walk into, files are stones you can
  look at, and there is a search ("sniff"). It is built from the index map, so you get the
  index too, plus one file, `THE_HOLT.html`, that opens in any browser.
- **B. Index map (the original process).** `PROJECT_MAP.md` and `_MAP.md` files only, made for
  future agents. No game.

Rules for the choice:

- **Skip the question** if the user already named a mode ("make the game map", "the Holt",
  "just the index", "update the map"). Use what they said.
- **If nobody can answer** (a non-interactive or automated run), use **B** and say so in the
  report.
- **In UPDATE MODE**, don't ask. If `THE_HOLT.html` exists at the root, refresh it (option A).
  Otherwise refresh the index only (option B), and mention at the end that option A exists.
- **Both options build the same index map** (Steps 0 to 5). Option A then adds Step 7. Keep
  the choice in mind through the whole run, because it changes Step 2 (the root map needs the
  Files table), Step 5 (one extra line in the agent block) and Step 6 (the report).

## Hard rules

1. **Don't move, rename, delete, or edit existing project files.** You only *create* map
   files. The one exception is the marked block you add to the agent instruction files in
   Step 5. Option A also creates one generated file at the root, `THE_HOLT.html`.
2. **Never open secrets.** That covers `.env*` (`.env.example` is OK), `*.pem`, `*.key`,
   `*.p12`, `id_rsa*`, `credentials*`, `secrets*`, wallet and keypair files (`*keypair*`,
   `wallet*.json`), and anything whose name suggests a token, password, or private key. List
   them as *"exists, not opened"* and nothing more.
3. **Every path you write must exist.** Step 4 checks this. Never guess a filename.
4. **Describe only what you read.** If you only saw a filename, write "not opened".
5. **No git changes.** Don't commit, push, stash, or switch branches.
6. **Never put a map file in a folder that gets published or deployed as-is**, such as
   `public/`, `static/`, `www/`, `wwwroot/`, or anything a build copies straight to users.
   Describe those folders in the parent folder's map instead. This includes `THE_HOLT.html`:
   if the root itself is published as-is, tell the user and put the file somewhere else with
   `--out`.
7. **The game never invents.** Step 7 only converts what the maps and the file tree say. If a
   file has no description, the game shows "no notes yet". Don't add text to the maps just to
   make the game look fuller.

## Path and naming conventions (the checker depends on these)

- Every file or folder path goes in `backticks` and is **relative to the folder that holds
  that map file**. Folder paths end with `/`.
- Write functions as `name()`. Write other symbols (classes, events, variables) without a
  file extension, so the checker doesn't mistake them for paths.
- Write in-game or runtime paths with dots, not slashes. Example:
  `ReplicatedStorage.Remotes.EquipItem`.
- **No line numbers.** They go stale.

## Step 0: Size up the project

1. **Get the file list once.** In a git repo, use `git ls-files`. Otherwise list the files,
   leaving out the skip list below. Save the list to a temporary file. Don't paste thousands of
   lines into your context. Instead, count files per top-level folder.
2. **Skip list.** Never map inside these folders: `.git`, `node_modules`, `vendor`, `dist`,
   `build`, `out`, `bin`, `obj`, `target`, `.next`, `__pycache__`, `.venv`/`venv`, `coverage`,
   `.cache`, and log folders. Also skip anything in `.gitignore`.
   - Unity: `Library`, `Temp`, `Logs`, `UserSettings`, `Obj`, `Builds`
   - Unreal: `Binaries`, `Intermediate`, `Saved`, `DerivedDataCache`
   - Godot: `.godot`, `.import`
   - Roblox: `Packages`, `ServerPackages`, `DevPackages` (Wally dependencies)
3. **Pick a size tier.** Count only source and config files.
   | Tier | Source files | What to build |
   |---|---|---|
   | Small | under ~40 | `PROJECT_MAP.md` only, with every file listed in it. No folder maps. |
   | Medium | ~40–500 | `PROJECT_MAP.md` + a `_MAP.md` in each meaningful folder |
   | Large | 500+, or 8+ top-level areas | Same as Medium, but work one area at a time (see Step 1) |
4. **A "meaningful folder"** has its own job (e.g. `combat/`, `inventory/`, `ui/`, `api/`)
   or holds 5 or more source files. Smaller folders get folded into the parent folder's map.
5. **Art, audio, and model folders** get one summary line ("~340 UI and item textures").
   Don't list their individual files.

**Checkpoint:** if the user is present, show a short plan and wait for an OK. The plan covers
the tier, the map files you'll create, what you're skipping, and the secret files you won't
open (names only). If no one is there to answer, go ahead and put the plan at the top of your
final report.

## Step 1: Explore (read-only)

Work efficiently. Read enough to describe the project accurately, but not every line.

1. **Read the overview files first:** the README, the manifests (`package.json`,
   `*.project.json`, `*.csproj`, `Cargo.toml`, etc.), build and run scripts, and config files.
2. **Find the entry points:** main files, server and client startup scripts, `index.*`,
   `main.*`, `init.*`.
3. **For each folder, read the top of each file** (about 60 lines). Search for definitions
   (function, class, export, module names) instead of reading long files in full.
4. **Search the imports and requires** to fill in each folder's "Connects to" section.
5. **Write down:**
   - how to build, run, and test, using **only** commands found in the repo
   - the main features and which files own them
   - **how to add a new X** for the things people add most often (items, enemies, commands,
     pages, endpoints, settings). This is the most valuable thing a map can hold.
   - duplicates, dead code, and confusing names you actually saw
6. **Engine-specific notes:**
   - **Roblox/Rojo:** read `*.project.json` and add a table to the root map that shows where
     each source folder lands in the game (e.g. `src/server/` → `ServerScriptService`).
     List every RemoteEvent and RemoteFunction, where it's fired, and where it's handled.
     Rojo normally ignores `.md` files. If `rojo serve` warns about them, move the folder
     maps into the parent map.
   - **Unity:** focus on `Assets/Scripts` (or wherever the C# files are). Summarize scenes,
     prefabs, and ScriptableObjects per folder. Unity will create `.meta` files for the new
     `.md` files, which is harmless.
   - **Unreal:** map `Source/` modules and summarize `Content/` per folder.
   - **Web apps:** list routes and pages, API endpoints, and environment variable
     *names* (from `.env.example` only).
   - **Bots and services:** list the entry point, the config, the external APIs each file
     calls, and anywhere money, keys, or orders are handled.
7. **Large tier:** if you can run helper agents, give each top-level area its own helper.
   Each helper fills in the folder template below and reports back, and you write the root
   map. If you can't run helpers, finish one area completely (explore it, then write its maps)
   before starting the next, so you don't run out of context.

## Step 2: Write the maps

**Root `PROJECT_MAP.md`** (300 lines or fewer):

```markdown
# Project Map: <project name>
Last mapped: <YYYY-MM-DD> · commit <short hash or "no git"> · by <agent/model>

## What this is
2–4 sentences: what it does, language/engine, client/server split.

## How to run
Commands found in the repo. "None found" if none.

## Layout
| Folder | What lives there | Map |
|---|---|---|
| `src/server/` | Server game logic: combat, spawning, saves | `src/server/_MAP.md` |

## Quick lookup
| Looking for… | Go to |
|---|---|
| where player damage is calculated | `src/server/combat/DamageService.lua` → `applyDamage()` |
| inventory / items / loot / bag | `src/shared/inventory/` (see `src/shared/inventory/_MAP.md`) |
| **how to add a new item** | define it in `src/shared/data/Items.lua`, icon in `assets/icons/` |

## Files (root and folders without their own map)
| File | What it does |
|---|---|
| `package.json` | Dependencies and the `npm` scripts |
| `src/shared/tiny/Util.lua` | Small helpers used by the shared code |

## Not mapped
Skipped and asset folders, and secret files ("exists, not opened").

## Known oddities
Duplicates, dead code, and confusing names you actually saw.
```

The Quick lookup table should have 20–60 rows on Medium and Large projects. Phrase the left
column the way a person would actually ask. Include "how do I add a new…" rows for every
common kind of addition.

The **Files** table lists every source or config file that has no folder map of its own:
files at the project root, and files in small folders folded into a parent map (write their
path relative to the root). On a Small project this table holds every file. Keep each row to
one short line. Both options need it, because the game shows these files too.

**Folder `_MAP.md`** (150 lines or fewer; if it would be longer, split it into subfolder maps):

```markdown
# <folder path from root>
**Purpose:** 1–2 sentences.
**Keywords:** inventory, items, bag, backpack, loot, equip, stack, hotbar

## Files
| File | What it does | Key symbols |
|---|---|---|
| `InventoryService.lua` | Server-side add/remove items, validation | `addItem()`, `removeItem()` |

## Subfolders
- `ui/`: inventory screens, drag-and-drop (see `ui/_MAP.md`)

## Connects to
- Uses: `../data/ItemDefinitions.lua`
- Used by: `../combat/LootDrops.lua`
- Network: `ReplicatedStorage.Remotes.EquipItem` (client → server)
```

## Step 3: Make it easy to search

- Each **Keywords** line should include synonyms, abbreviations, and casual words: hp/health,
  mob/enemy/NPC, save/datastore/persistence, shop/store/vendor.
- Describe what each file *does* in plain words, so a search for the idea finds it even
  without the filename.
- Every major feature must appear in the root Quick lookup table.
- Cut any line that wouldn't help someone find a file.

## Step 4: Check your work

1. **Path checker.** Save this script **outside the project** (a temp folder) and run
   `python check_maps.py "<project root>"`. Fix every path it reports and run it again until
   it prints `All paths OK`. If Python isn't available, rewrite the same logic in Node or
   PowerShell.

```python
import os, re, sys
root = sys.argv[1] if len(sys.argv) > 1 else "."
EXT = re.compile(r"\.(lua|luau|cs|ts|tsx|js|jsx|mjs|cjs|py|gd|gdscript|cpp|c|h|hpp|rs|go|java|kt|"
                 r"json|toml|ya?ml|md|txt|html|css|scss|sh|ps1|bat|sql|shader|hlsl|tscn|tres|"
                 r"unity|prefab|asset|uasset|umap|rbxm|rbxmx|rbxl|rbxlx|csproj|sln)$", re.I)
SKIP = {".git", "node_modules", "Library", "Packages", "dist", "build", ".godot", "Intermediate"}
bad = []
for d, dirs, files in os.walk(root):
    dirs[:] = [x for x in dirs if x not in SKIP]
    for f in files:
        if f not in ("PROJECT_MAP.md", "_MAP.md"):
            continue
        p = os.path.join(d, f)
        text = re.sub(r"`{3}.*?`{3}", "", open(p, encoding="utf-8").read(), flags=re.S)
        for tok in re.findall(r"`([^`\n]+)`", text):
            tok = tok.strip()
            if " " in tok or "*" in tok or tok.endswith("()"):
                continue
            if "/" in tok or EXT.search(tok):
                if not os.path.exists(os.path.normpath(os.path.join(d, tok))):
                    bad.append(f"{os.path.relpath(p, root)}: `{tok}`")
print("\n".join(bad) or "All paths OK")
sys.exit(1 if bad else 0)
```

2. **Lookup test.** Write 6 realistic questions for this project. At least 2 should be "how
   do I add a new…" questions. If you can run a helper agent, give it **only the map files**
   and have it answer. If not, answer them yourself using only the maps. Then open the real
   files to confirm each answer. If an answer is wrong or needed a search, fix the maps.
3. **Rule check.** Run `git status` (or check by hand) and confirm that the only changes
   are new map files plus the marked block from Step 5 (and `THE_HOLT.html` for option A).

## Step 5: Point future agents at the map

Add this block at the project root to **both** `CLAUDE.md` (read by Claude) and `AGENTS.md`
(read by Codex, Cursor, and most other agents). Create either file if it doesn't exist. If the
project has other agent instruction files (`GEMINI.md`, `.cursorrules`, `.windsurfrules`,
`.github/copilot-instructions.md`), add the block to those too. If the markers are already
there, replace only the text between them.

```markdown
<!-- PROJECT-MAP:START -->
## Finding things in this project
Read `PROJECT_MAP.md` first, then the `_MAP.md` in the relevant folder, before searching
the file tree. Search only if the maps don't answer the question.
If a map is wrong or missing something, fix that map in the same change.
When you add, move, rename, or delete files, update the affected `_MAP.md` and the root
Quick lookup table. Keep maps short: they are an index, not documentation.
<!-- PROJECT-MAP:END -->
```

**Option A only:** add this one line inside the block, just before the end marker:

```markdown
`THE_HOLT.html` is a generated game view of these maps, for people. Don't read or edit it.
Regenerate it by asking for "update the project map".
```

## Step 6: Report

Keep the report short and cover:
- the mode the user chose (or "B, no one was available to choose")
- the tier, and the map files you created or updated
- what you skipped, and the secret files you didn't open (names only)
- the path checker's result and the lookup test's results
- oddities you noticed (report them only; don't fix them)
- **Option A:** where `THE_HOLT.html` is, the converter's one-line stats, and its warnings
- that nothing was committed, so the user can review and commit

## Step 7 (option A only): Build the Holt

The game is generated by a script that ships with this skill, in the `holt/` folder next to
this file. It reads the real file tree for structure and the maps you just wrote for meaning.
It never opens secret files. Run it **after** Step 4 passes, because it relies on the same
paths being correct.

1. Find the skill folder (the folder that holds this `SKILL.md`). Run, with the project root
   as the argument:

   ```
   python "<skill folder>/holt/build_world.py" "<project root>"
   ```

   This writes `THE_HOLT.html` at the project root. Use `--out <path>` to write it elsewhere
   (for example when the root is published as-is). If Python isn't available, say so and stop
   at the index map.
2. Read the stats and warnings it prints. A warning such as an unresolved path or a low
   "described" percentage means a map is missing something. Fix the **maps**, run Step 4
   again, then rerun the converter. Never edit `THE_HOLT.html` by hand.
3. Do a quick look at the result if you can open a browser. Check that the Landing shows
   every top-level folder and that one lodge opens. If you can't open a browser, say it was
   not viewed.
4. Tell the user how to play: open `THE_HOLT.html` in a browser. `WASD` or arrows move,
   `E` looks at what is in front of you, `/` searches, `Esc` closes. Walk into a lodge door to
   enter a folder. Swim off the south edge to go back up.

**World words** (so your map text fits the game). The game turns the maps into a small
world, and these words appear there:

| In the project | In the Holt |
|---|---|
| project, root folder | Watershed, the Landing |
| folder | Lodge (walk in to enter) |
| file | stone: source = Rune Stone, config = Acorn, doc = Scroll, test = Weir, asset = Shell |
| entry point | Lantern |
| secret file | Locked Chest ("exists, not opened") |
| Quick lookup row | shown by search ("sniff") |
| "how to add a new X" row | Recipe board |
| Known oddities | Snag log |
| How to run, Last mapped | Trailhead sign |
| Not mapped | Fog banks |

Write map text in normal, plain words. Don't use otter words in the maps. The game adds its
own voice around the real facts, and agents reading the maps need plain text.

---

## UPDATE MODE (a map already exists)

1. Read `PROJECT_MAP.md` and note its commit hash.
2. Find what changed. In git: `git diff --name-status <hash>..HEAD` plus `git status --porcelain`.
   Without git, compare the maps against the current file list.
3. Update only the affected `_MAP.md` files and Quick lookup rows. Add maps for new
   meaningful folders and delete maps for folders that no longer exist. If the project has
   moved into a bigger tier, restructure the maps to match.
4. Run Step 4 again, then update `Last mapped` and `commit` in the root map.
5. If `THE_HOLT.html` exists at the root, rerun the converter from Step 7 so the game matches
   the maps. If an older root map has no **Files** table, add it first (see Step 2), because
   the game uses it. Check that the `PROJECT-MAP` block mentions `THE_HOLT.html` (Step 5).
6. Report what changed.