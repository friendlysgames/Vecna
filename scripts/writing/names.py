#!/usr/bin/env python3
"""Draw names from D&D's published name lists. Names are never made up (user ruling, session 12).

Usage: python3 -I scripts/writing/names.py                      list what there is
       python3 -I scripts/writing/names.py gnome                every table for gnomes, ten names each
       python3 -I scripts/writing/names.py arabic male -n 20    one table, twenty names

The lists are read live from the 5etools data and nothing of them is saved here, because
this repository is public. A name that the campaign already uses is left out of the draw.
"""
import json, pathlib, random, re, sys, urllib.request
BASE = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
ROOT = pathlib.Path(__file__).resolve().parents[2]

def get(f):
    return json.load(urllib.request.urlopen(BASE + f, timeout=40))

def tables():
    for e in get("names.json")["name"]:
        for t in e["tables"]:
            yield f'{e["name"]} {t["option"]}', e["source"], [r.get("result") or r.get("enum") for r in t["table"]]
    def lists(x):
        if isinstance(x, dict):
            k = str(x.get("name", ""))
            if re.search(r"Names?:?$", k) and isinstance(x.get("entry"), str) and x["entry"].count(",") > 2:
                k = re.sub(r"\s*Names?:?$", "", k)
                for part in x["entry"].split(";"):
                    m = re.match(r"\s*(?:\((\w+)\))?\s*(.*)", part)
                    yield (k + " " + m.group(1).lower() if m.group(1) else k), [n.strip(" .") for n in m.group(2).split(",")]
            for v in x.values(): yield from lists(v)
        elif isinstance(x, list):
            for v in x: yield from lists(v)
    for e in get("fluff-races.json")["raceFluff"]:
        for k, v in lists(e): yield f'{e["name"]} {k}', e["source"], v

def used():
    text = " ".join(p.read_text(errors="ignore") for d in ("campaign", "drafts") for p in (ROOT / d).rglob("*") if p.suffix in (".md", ".txt"))
    return set(re.findall(r"[A-Z][\w'-]+", text))

def main(a):
    n = int(a[a.index("-n") + 1]) if "-n" in a else 10
    want = [x.lower() for i, x in enumerate(a) if x != "-n" and (i == 0 or a[i - 1] != "-n")]
    allt = list(tables())
    if not want:
        for k, s, v in allt: print(f"{k} ({s}, {len(v)})")
        return
    taken = used()
    for k, s, v in allt:
        words = re.findall(r"[\w-]+", k.lower())
        if all(any(w == x or w.startswith(x) and x != "male" for w in words) for x in want):
            free = [x for x in v if x and x not in taken]
            print(f"{k} ({s}): " + ", ".join(random.sample(free, min(n, len(free)))) + f"   [{len(v) - len(free)} already used]")
main(sys.argv[1:])
