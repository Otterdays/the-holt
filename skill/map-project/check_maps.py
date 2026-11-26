#!/usr/bin/env python3
"""Check that every path written in PROJECT_MAP.md and each _MAP.md exists on disk.

Usage:  python check_maps.py "<project root>"
Prints each bad path, or "All paths OK". Exit code 1 when any path is bad.
Reads only map files. Changes nothing.
"""
import os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else "."
EXT = re.compile(r"\.(lua|luau|cs|ts|tsx|js|jsx|mjs|cjs|py|gd|gdscript|cpp|c|h|hpp|rs|go|java|kt|rb|php|"
                 r"swift|vue|svelte|json|toml|ya?ml|md|txt|html|css|scss|sh|ps1|bat|sql|shader|hlsl|tscn|tres|"
                 r"unity|prefab|asset|uasset|umap|rbxm|rbxmx|rbxl|rbxlx|csproj|sln)$", re.I)
SKIP = {".git", "node_modules", "vendor", "Library", "Packages", "dist", "build", "out", "target",
        ".godot", "Intermediate", ".venv", "venv", "__pycache__"}
bad = []
for d, dirs, files in os.walk(root):
    dirs[:] = [x for x in dirs if x not in SKIP]
    for f in files:
        if f not in ("PROJECT_MAP.md", "_MAP.md"):
            continue
        p = os.path.join(d, f)
        with open(p, encoding="utf-8") as fh:
            text = re.sub(r"`{3}.*?`{3}", "", fh.read(), flags=re.S)
        for tok in re.findall(r"`([^`\n]+)`", text):
            tok = tok.strip()
            if " " in tok or "*" in tok or tok.endswith("()"):
                continue
            # URL routes (`/api/orders`) and links are not file paths.
            if tok.startswith(("/", "http:", "https:")):
                continue
            # Skipped folders (`node_modules/`) belong in "Not mapped" and need not exist.
            if tok.replace("\\", "/").split("/")[0] in SKIP:
                continue
            if "/" in tok or EXT.search(tok):
                if not os.path.exists(os.path.normpath(os.path.join(d, tok))):
                    bad.append(f"{os.path.relpath(p, root)}: `{tok}`")
print("\n".join(bad) or "All paths OK")
sys.exit(1 if bad else 0)
