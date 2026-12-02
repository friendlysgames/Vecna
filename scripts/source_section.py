#!/usr/bin/env python3
"""Print part of sources/adventure-veor.json as plain text.

Usage:
  python3 scripts/source_section.py --outline [DEPTH]      heading outline (default depth 2)
  python3 scripts/source_section.py "Web's Edge"           first section or entry with that name
  python3 scripts/source_section.py "Web's Edge" --all     every match, not just the first
  python3 scripts/source_section.py "Kas" --max 4000       cap the output length

Tags like {@creature X|VEoR} are reduced to their visible text. The JSON is
pretty-printed, so `grep -n` on the JSON also gives usable line numbers.
"""
import json
import re
import sys

SOURCE = "sources/adventure-veor.json"
NAMED_TYPES = {"section", "entries", "inset", "insetReadaloud", "item", "list"}


def load():
    with open(SOURCE, encoding="utf-8") as f:
        return json.load(f)["adventureData"][0]["data"]


def clean(s):
    return re.sub(r"\{@\w+ ([^|}]*)(\|[^}]*)?\}", r"\1", s)


def flat(e, depth=0):
    if isinstance(e, str):
        return [clean(e)]
    out = []
    if isinstance(e, dict):
        name = e.get("name") or e.get("title")
        if name and e.get("type") in NAMED_TYPES:
            out.append("#" * min(depth + 1, 6) + " " + clean(name))
        for key in ("entries", "items", "rows"):
            v = e.get(key)
            if isinstance(v, list):
                for c in v:
                    out += flat(c, depth + 1)
        if e.get("type") == "item" and isinstance(e.get("entry"), str):
            out.append(clean(e["entry"]))
    elif isinstance(e, list):
        for c in e:
            out += flat(c, depth)
    return out


def matches(e, name):
    if isinstance(e, dict):
        if (e.get("name") or "").lower() == name.lower():
            yield e
        for c in e.get("entries", []) if isinstance(e.get("entries"), list) else []:
            yield from matches(c, name)
    elif isinstance(e, list):
        for c in e:
            yield from matches(c, name)


def outline(e, depth, maxd, out):
    if isinstance(e, dict):
        n = e.get("name")
        if n and e.get("type") in ("section", "entries") and depth <= maxd:
            out.append("  " * depth + n)
        if isinstance(e.get("entries"), list):
            for c in e["entries"]:
                outline(c, depth + 1, maxd, out)


def main(argv):
    if not argv:
        print(__doc__)
        return 1
    data = load()
    if argv[0] == "--outline":
        maxd = int(argv[1]) if len(argv) > 1 else 2
        out = []
        for s in data:
            outline(s, 0, maxd, out)
        print("\n".join(out))
        return 0
    name = argv[0]
    show_all = "--all" in argv
    limit = None
    if "--max" in argv:
        limit = int(argv[argv.index("--max") + 1])
    found = list(matches(data, name))
    if not found:
        print(f"No section or entry named {name!r}.", file=sys.stderr)
        return 2
    for e in found if show_all else found[:1]:
        text = "\n".join(flat(e))
        print(text[:limit] if limit else text)
        print("\n---\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
