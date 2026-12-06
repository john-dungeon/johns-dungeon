#!/usr/bin/env python3
"""Add an `id:` line to every entry in items/spells/monsters, then update links.

Run from the repo root:
    python add_ids.py --dry-run     # preview only, writes nothing
    python add_ids.py               # apply the changes

Safe to run twice: entries that already have an id are skipped, and links that
already use an id are left alone.
"""
import re
import sys
from pathlib import Path

TABLES = ["items", "spells", "monsters"]  # tables that get ids
SKIP_DIRS = {".git", "_site", "node_modules"}
DRY_RUN = "--dry-run" in sys.argv


def read(path):
    """Read a file exactly as stored (newline="" keeps Windows/Unix line endings)."""
    with open(path, encoding="utf-8", newline="") as f:
        return f.read()


def write(path, text):
    if DRY_RUN:
        return
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


# ---------------------------------------------------------------- step 1: ids
def make_id(name):
    """'Abbasi's Handful of Ice' -> 'abbasis-handful-of-ice'"""
    text = name.strip().lower().replace("'", "").replace("\u2019", "")
    text = text.replace(" ", "-")
    if not re.fullmatch(r"[a-z0-9-]+", text):
        print(f"  WARNING: id '{text}' (from '{name}') has unusual characters")
    return text


def normalize(name):
    """Make names comparable: curly apostrophes become straight, case ignored."""
    return name.strip().replace("\u2019", "'").casefold()


NAME_LINE = re.compile(r"^name: (.+?)\s*$")


def add_ids(table):
    """Insert `id:` under each `name:` line. Returns {normalized name: id}."""
    path = Path(table) / "_entries.md"
    lines = read(path).splitlines(keepends=True)
    out, names, seen = [], {}, set()

    for i, line in enumerate(lines):
        out.append(line)
        match = NAME_LINE.match(line)
        if not match:
            continue
        name = match.group(1)
        following = lines[i + 1] if i + 1 < len(lines) else ""
        if following.startswith("id:"):  # already done: reuse the existing id
            entry_id = following.split(":", 1)[1].strip()
        else:
            entry_id = make_id(name)
            newline = line[len(line.rstrip("\r\n")):] or "\n"
            out.append(f"id: {entry_id}{newline}")
        if entry_id in seen:
            print(f"  WARNING: duplicate id '{entry_id}' in {table}")
        seen.add(entry_id)
        names[normalize(name)] = entry_id

    print(f"{path}: {len(names)} entries")
    write(path, "".join(out))
    return names


# --------------------------------------------------------------- step 2: links
LINK = re.compile(r"\[\[([^\[\]]+?)\]\]")
FRONT_TABLE = re.compile(r"\A---\s*\n.*?^table:\s*(\S+)", re.S | re.M)


def default_table(path, text):
    """Which table does an unprefixed [[Name]] point to on this page?"""
    if path.name == "_entries.md":
        return path.parent.name
    match = FRONT_TABLE.match(text)
    return match.group(1) if match else None


def rewrite_links(path, id_maps, unmatched):
    text = read(path)
    fallback = default_table(path, text)

    def fix(match):
        target, _, label = match.group(1).partition("|")
        explicit, colon, name = target.partition(":")
        table = explicit.strip() if colon else fallback
        name = (name if colon else target).strip()

        if table not in id_maps:  # some other table, or no table at all
            return match.group(0)
        if name in id_maps[table].values():  # already an id
            return match.group(0)
        entry_id = id_maps[table].get(normalize(name))
        if entry_id is None:
            unmatched.append((str(path), match.group(0)))
            return match.group(0)
        prefix = f"{table}:" if colon else ""
        return f"[[{prefix}{entry_id}|{(label or name).strip()}]]"

    new_text = LINK.sub(fix, text)
    if new_text != text:
        print(f"{path}: links updated")
        write(path, new_text)


def main():
    id_maps = {table: add_ids(table) for table in TABLES}
    unmatched = []
    for path in sorted(Path(".").rglob("*.md")):
        if SKIP_DIRS.isdisjoint(path.parts):
            rewrite_links(path, id_maps, unmatched)

    if unmatched:
        print("\nLinks with no matching entry (left unchanged):")
        for where, link in unmatched:
            print(f"  {where}: {link}")
    if DRY_RUN:
        print("\nDry run only: nothing was written.")


if __name__ == "__main__":
    main()
