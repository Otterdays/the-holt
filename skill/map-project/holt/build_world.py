#!/usr/bin/env python3
"""Build THE_HOLT.html, the explorable game view of a project mapped with map-project.

Usage:  python build_world.py "<project root>" [--out THE_HOLT.html] [--json world.json]

Structure comes from the real file tree (skip list applied). Meaning comes from the maps:
PROJECT_MAP.md and every _MAP.md. The script never opens source files, and it only reads
file *names* for secrets. It writes one new file and changes nothing else.
"""
import argparse, json, os, posixpath, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))

SKIP_DIRS = {".git", "node_modules", "vendor", "dist", "build", "out", "bin", "obj", "target", ".next",
             "__pycache__", ".venv", "venv", "coverage", ".cache", "logs", "log", "Library", "Temp", "Logs",
             "UserSettings", "Builds", "Binaries", "Intermediate", "Saved", "DerivedDataCache", ".godot",
             ".import", "Packages", "ServerPackages", "DevPackages", ".idea", ".vs"}
MAP_NAMES = {"PROJECT_MAP.md", "_MAP.md", "THE_HOLT.html"}
SECRET_RE = re.compile(r"^(\.env(\..+)?|.*\.(pem|key|p12|pfx)|id_rsa.*|credentials.*|secrets?(\..*)?|"
                       r".*keypair.*|wallet.*\.json)$", re.I)
# "token"/"password" in a name only means a secret when the file is not code, styles or a doc:
# tokenizer.py, tokens.css and password_reset.js are ordinary source and must stay visible.
SECRET_WORD_RE = re.compile(r"token|password|passwd", re.I)
SECRET_OK = re.compile(r"\.env\.(example|sample|template)$", re.I)
ASSET_EXT = {"png", "jpg", "jpeg", "gif", "webp", "svg", "ico", "bmp", "psd", "wav", "mp3", "ogg", "flac", "mp4",
             "webm", "mov", "fbx", "obj", "glb", "gltf", "ttf", "otf", "woff", "woff2", "blend", "tga", "dds"}
DOC_EXT = {"md", "txt", "rst", "adoc"}
CONFIG_EXT = {"json", "toml", "yaml", "yml", "ini", "cfg", "conf", "lock", "xml", "properties"}
CONFIG_NAMES = {"Dockerfile", "Makefile", ".gitignore", ".dockerignore", ".editorconfig", ".npmrc", ".nvmrc"}
ENTRY_RE = re.compile(r"^(main|index|server|app|init|__main__|program|start|manage)\.[a-z]+$", re.I)
LANG = {"js": "JavaScript", "jsx": "JavaScript", "mjs": "JavaScript", "cjs": "JavaScript", "ts": "TypeScript",
        "tsx": "TypeScript", "py": "Python", "go": "Go", "rs": "Rust", "java": "Java", "kt": "Kotlin",
        "cs": "C#", "cpp": "C++", "c": "C", "h": "C", "hpp": "C++", "lua": "Lua", "luau": "Luau", "gd": "GDScript",
        "rb": "Ruby", "php": "PHP", "sql": "SQL", "css": "CSS", "scss": "CSS", "html": "HTML", "sh": "Shell",
        "ps1": "PowerShell", "bat": "Batch", "swift": "Swift"}
MIN_ASSET_FOLD = 8
TEST_DIRS = {"test", "tests", "__tests__", "spec", "specs"}


def read(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read()


def ext_of(name):
    return name.rsplit(".", 1)[-1].lower() if "." in name.strip(".") else ""


def is_secret(name):
    if SECRET_OK.search(name):
        return False
    if SECRET_RE.match(name):
        return True
    e = ext_of(name)
    return bool(SECRET_WORD_RE.search(name)) and e not in LANG and e not in ("md", "rst", "adoc")


def classify(name, rel):
    if is_secret(name):
        return "secret", ""
    e = ext_of(name)
    lang = LANG.get(e, "")
    low = name.lower()
    parts = rel.lower().split("/")
    if re.search(r"(\.|_)(test|spec)(\.|_)|^test_", low) or TEST_DIRS & set(parts[:-1]):
        return "test", lang
    if e in ASSET_EXT:
        return "asset", ""
    if e in DOC_EXT:
        return "doc", ""
    if name in CONFIG_NAMES or e in CONFIG_EXT or SECRET_OK.search(name):
        return "config", ""
    if ENTRY_RE.match(name):
        return "entry", lang
    return "source", lang


# ------------------------------------------------------------------ markdown bits
def sections(text):
    """Split markdown into {heading_lower: [lines]}; text before the first '## ' is 'top'."""
    out, cur = {"top": []}, "top"
    fenced = False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            fenced = not fenced
            continue
        if not fenced and line.startswith("## "):
            cur = line[3:].strip().lower()
            out[cur] = []
            continue
        out[cur].append(line)
    return out


def sec(secs, *prefixes):
    for k, v in secs.items():
        if any(k.startswith(p) for p in prefixes):
            return v
    return []


def table_rows(lines):
    rows, header_seen = [], False
    for ln in lines:
        s = ln.strip()
        if not s.startswith("|"):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
            header_seen = True
            continue
        if not header_seen:
            continue
        rows.append(cells)
    return rows


def bullets(lines):
    return [re.sub(r"^\s*[-*]\s+", "", ln).strip() for ln in lines if re.match(r"^\s*[-*]\s+", ln)]


def ticks(s):
    return [t.strip() for t in re.findall(r"`([^`\n]+)`", s)]


def clean(s):
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    return s.strip()


def symbols(cell):
    return ticks(cell)


# ------------------------------------------------------------------ file tree
def gitignore_names(root):
    names = set()
    p = os.path.join(root, ".gitignore")
    if os.path.exists(p):
        for ln in read(p).splitlines():
            ln = ln.strip()
            if ln and not ln.startswith(("#", "!")) and not any(c in ln for c in "*?[") and "/" not in ln.strip("/"):
                names.add(ln.strip("/"))
    return names


def walk(root, rel, name, ignored, fog):
    node = {"type": "folder", "name": name, "path": rel, "purpose": "", "keywords": [], "uses": [], "usedBy": [],
            "channels": [], "mapped": False, "children": []}
    absdir = os.path.join(root, rel) if rel else root
    folders, files = [], []
    for e in sorted(os.scandir(absdir), key=lambda x: x.name.lower()):
        r = posixpath.join(rel, e.name) if rel else e.name
        if e.is_dir(follow_symlinks=False):
            if e.name in SKIP_DIRS or e.name in ignored:
                fog.setdefault(r, "skipped (dependencies, build output or ignored)")
                continue
            folders.append(walk(root, r, e.name, ignored, fog))
        elif e.name not in MAP_NAMES:
            kind, lang = classify(e.name, r)
            files.append({"type": "file", "name": e.name, "path": r, "kind": kind, "lang": lang, "what": "",
                          "symbols": [], "flags": [], "mapped": False})
    assets = [f for f in files if f["kind"] == "asset"]
    if len(assets) >= MIN_ASSET_FOLD:
        files = [f for f in files if f["kind"] != "asset"]
        files.append({"type": "file", "name": "%d assets" % len(assets), "path": posixpath.join(rel, "(assets)") if rel else "(assets)",
                      "kind": "asset", "lang": "", "what": "About %d art, audio or model files. The map lists them as one group, not one by one." % len(assets),
                      "symbols": [], "flags": [], "mapped": True})
    node["children"] = folders + files
    return node


def index(node, d):
    d[node["path"]] = node
    for c in node.get("children", []):
        index(c, d)


# ------------------------------------------------------------------ resolving
def resolve(nodes, base, token):
    t = token.strip()
    if not t or " " in t or t.endswith("()") or "*" in t or t.startswith(("http", "/")):
        return None
    cand = posixpath.normpath(posixpath.join(base, t)) if base else posixpath.normpath(t)
    cand = cand.strip("/")
    cand = "" if cand == "." else cand
    return cand if cand in nodes else None


def connects(nodes, base, text):
    out = []
    for t in ticks(text):
        p = resolve(nodes, base, t)
        out.append({"label": t, "path": p})
    if not out:
        out.append({"label": clean(text), "path": None})
    return out


# ------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root")
    ap.add_argument("--out", default="THE_HOLT.html")
    ap.add_argument("--json", default=None, help="also write the raw world JSON here")
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    pm = os.path.join(root, "PROJECT_MAP.md")
    if not os.path.exists(pm):
        sys.exit("No PROJECT_MAP.md in %s. Run the map-project skill first." % root)

    fog = {}
    tree = walk(root, "", os.path.basename(root), gitignore_names(root), fog)
    nodes = {}
    index(tree, nodes)
    warn = []

    # ---- root map
    rtext = read(pm)
    rsec = sections(rtext)
    title = re.search(r"^#\s*Project Map:\s*(.+)$", rtext, re.M)
    meta = re.search(r"Last mapped:\s*([\d-]+)\s*·\s*commit\s*(\S+(?: \S+)?)\s*·\s*by\s*(.+)", rtext)
    project = {
        "name": title.group(1).strip() if title else tree["name"],
        "what": " ".join(l.strip() for l in sec(rsec, "what this is") if l.strip()),
        "run": [clean(re.sub(r"^[-*]\s+", "", l.strip())).strip("`") for l in sec(rsec, "how to run") if l.strip()],
        "mapped": meta.group(1) if meta else "unknown",
        "commit": meta.group(2).strip() if meta else "unknown",
        "by": meta.group(3).strip() if meta else "unknown",
    }
    tree["name"] = project["name"]
    tree["mapped"] = True
    tree["purpose"] = project["what"]

    def apply_files(base, lines):
        for cells in table_rows(lines):
            if len(cells) < 2:
                continue
            toks = ticks(cells[0])
            if not toks:
                continue
            p = resolve(nodes, base, toks[0])
            if not p:
                warn.append("%s: file not found: %s" % (base or "root", toks[0]))
                continue
            n = nodes[p]
            if n["type"] != "file":
                continue
            n["what"] = clean(cells[1])
            n["symbols"] = symbols(cells[2]) if len(cells) > 2 else []
            n["mapped"] = True

    apply_files("", sec(rsec, "files"))

    for cells in table_rows(sec(rsec, "layout")):
        toks = ticks(cells[0]) if cells else []
        p = resolve(nodes, "", toks[0]) if toks else None
        if p is not None and nodes[p]["type"] == "folder" and len(cells) > 1:
            nodes[p]["purpose"] = nodes[p]["purpose"] or clean(cells[1])
            nodes[p]["mapped"] = True

    # ---- folder maps, shallow first so deeper maps win
    maps = []
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        if "_MAP.md" in files:
            rel = os.path.relpath(d, root).replace("\\", "/")
            maps.append("" if rel == "." else rel)
    maps = sorted([m for m in maps if m in nodes], key=lambda x: x.count("/"))
    for base in maps:
        text = read(os.path.join(root, base, "_MAP.md"))
        fs = sections(text)
        node = nodes[base]
        top = "\n".join(fs["top"])
        pur = re.search(r"\*\*Purpose:\*\*\s*(.+)", top)
        kw = re.search(r"\*\*Keywords:\*\*\s*(.+)", top)
        if pur:
            node["purpose"] = clean(pur.group(1))
        if kw:
            node["keywords"] = [k.strip() for k in kw.group(1).split(",") if k.strip()]
        node["mapped"] = True
        apply_files(base, sec(fs, "files"))
        for b in bullets(sec(fs, "subfolders")):
            t = ticks(b)
            p = resolve(nodes, base, t[0]) if t else None
            if p is not None and nodes[p]["type"] == "folder" and not nodes[p]["purpose"]:
                nodes[p]["purpose"] = clean(re.sub(r"^`[^`]+`:\s*", "", b)).split(" (see")[0]
        for b in bullets(sec(fs, "connects")):
            m = re.match(r"(Uses|Used by|Network):\s*(.*)", b, re.I)
            if not m:
                continue
            key, val = m.group(1).lower(), m.group(2)
            if key == "uses":
                node["uses"] = connects(nodes, base, val)
            elif key == "used by":
                node["usedBy"] = connects(nodes, base, val)
            else:
                node["channels"].append(clean(val))

    # ---- quick lookup and recipes
    lookup, recipes = [], []
    for cells in table_rows(sec(rsec, "quick lookup")):
        if len(cells) < 2:
            continue
        paths = [p for p in (resolve(nodes, "", t) for t in ticks(cells[1])) if p is not None]
        syms = [t for t in ticks(cells[1]) if t.endswith("()")]
        row = {"q": clean(cells[0]), "targets": paths, "symbols": syms, "note": cells[1]}
        if re.search(r"how (do i|to) (add|create|make|register)|add an? new", cells[0], re.I):
            recipes.append(row)
        else:
            lookup.append(row)
        if not paths:
            warn.append("quick lookup row has no valid path: %s" % cells[0])

    # ---- oddities become snags
    snags = []
    for b in bullets(sec(rsec, "known oddities")):
        paths = [p for p in (resolve(nodes, "", t) for t in ticks(b)) if p is not None]
        snags.append({"text": b, "paths": paths})
        for p in paths:
            if nodes[p]["type"] == "file":
                nodes[p]["flags"].append(clean(b))

    # ---- fog: skipped folders and "not mapped" bullets
    fogs = [{"name": k.rstrip("/") + "/", "note": v} for k, v in fog.items() if "/" not in k]
    seen = {f["name"] for f in fogs}
    for b in bullets(sec(rsec, "not mapped")):
        for t in ticks(b):
            if t.endswith("/") and resolve(nodes, "", t) is None and t not in seen:
                fogs.append({"name": t, "note": clean(re.sub(r"^`[^`]+`:\s*", "", b))})
                seen.add(t)

    # ---- fallbacks so nothing is blank
    def finish(n):
        if n["type"] == "file":
            if not n["what"]:
                n["what"] = "Not described in the map."
        else:
            n["children"].sort(key=lambda c: (c["type"] != "folder", c["name"].lower()))
            if not n["purpose"]:
                kids = [c["name"] for c in n["children"] if c["type"] == "folder"]
                n["purpose"] = ("Holds " + ", ".join(kids[:5]) + ".") if kids else "Not described in the map."
            for c in n["children"]:
                finish(c)
    finish(tree)

    world = {"project": project, "root": tree, "lookup": lookup, "recipes": recipes, "snags": snags, "fog": fogs}
    blob = json.dumps(world, ensure_ascii=False).replace("</", "<\\/").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    tpl = read(os.path.join(HERE, "holt_template.html"))
    if "__WORLD_JSON__" not in tpl:
        sys.exit("holt_template.html is missing the __WORLD_JSON__ placeholder")
    out = a.out if os.path.isabs(a.out) else os.path.join(root, a.out)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(tpl.replace("__WORLD_JSON__", blob))
    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump(world, f, indent=1, ensure_ascii=False)

    files = [n for n in nodes.values() if n["type"] == "file"]
    folders = [n for n in nodes.values() if n["type"] == "folder"]
    described = sum(1 for n in files if n["mapped"])
    print("Wrote %s" % out)
    print("%d folders, %d files, %d described (%d%%), %d lookup rows, %d recipes, %d snags, %d fog banks" % (
        len(folders), len(files), described, 100 * described // max(1, len(files)), len(lookup), len(recipes), len(snags), len(fogs)))
    for w in warn:
        print("warning:", w)


if __name__ == "__main__":
    main()
