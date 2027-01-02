#!/usr/bin/env python3
"""Draw names from D&D's published name lists. Names are never made up (user ruling, session 12).

Usage: python3 -I scripts/writing/names.py                      list every table there is
       python3 -I scripts/writing/names.py gnome                every table for gnomes, ten names each
       python3 -I scripts/writing/names.py arabic male -n 20    one table, twenty names
       python3 -I scripts/writing/names.py --people netherdeep  people named in a book that has no lists
       python3 -I scripts/writing/names.py --people             which books those are

Tables: Xanathar's Guide, the Player's Handbook, the Sword Coast Adventurer's Guide, Volo's Guide,
Mordenkainen's Tome, Eberron, Theros, Ravnica and the 2024 Dungeon Master's Guide.
--people is for the sound of a region and never for taking a published person's whole name: mix
a given name from one with the family name of another, or use it to pick the right table.

The lists are read live from the 5etools data and nothing of them is saved here, because
this repository is public. A name that the campaign already uses is left out of the draw.
"""
import concurrent.futures, json, pathlib, random, re, sys, urllib.parse, urllib.request
BASE = "https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/data/"
ROOT = pathlib.Path(__file__).resolve().parents[2]

HOME = "https://raw.githubusercontent.com/TheGiddyLimit/homebrew/master/collection/"
PEOPLE = {"wildemount": ["book/book-egw.json", "adventure/adventure-fs.json", "adventure/adventure-us.json", "adventure/adventure-dd.json", "adventure/adventure-tor.json"],
          "netherdeep": ["adventure/adventure-crcotn.json"],
          "taldorei": [HOME + urllib.parse.quote("Darrington Press; Tal'Dorei Campaign Setting Reborn.json")],
          "faerun": ["book/book-fraif.json", "book/book-frhof.json", "book/book-scag.json"],
          "ravenloft": ["book/book-vrgr.json", "book/book-rhw.json"],
          "dragonlance": ["adventure/adventure-dsotdq.json"],
          "sigil": ["book/book-sato.json"],
          "greyhawk": ["book/book-xdmg.json"]}

def get(f):
    return json.load(urllib.request.urlopen(f if f.startswith("http") else BASE + f, timeout=60))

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
    def parts(k, s):
        for part in s.split(";"):
            m = re.match(r"\s*(?:\((\w[\w ]*)\))?\s*(.*)", part)
            yield (k + " " + m.group(1).lower() if m.group(1) else k), [n.strip(" .") for n in m.group(2).split(",")]
    def book(x, src):
        if isinstance(x, dict):
            k = str(x.get("name") or x.get("caption") or "")
            if k.endswith(" Names") and len(x.get("entries", [])) == 1 and str(x["entries"][0]).startswith("(Male)"):
                yield from ((a, src, b) for a, b in parts(k[:-6], x["entries"][0]))
            elif x.get("isNameGenerator") and x.get("rows"):
                for c in range(1, len(x["rows"][0])): yield f'{x["colLabels"][c]} ({k})', src, [str(r[c]) for r in x["rows"]]
            for v in x.values(): yield from book(v, src)
        elif isinstance(x, list):
            for v in x: yield from book(v, src)
    def inner(x, k=""):
        if isinstance(x, dict):
            n = str(x.get("name", ""))
            if re.search(r"Names?:?$", n) and isinstance(x.get("entry"), str) and x["entry"].count(",") > 2: yield re.sub(r"\s*Names?:?$", "", n), x["entry"]
            for v in x.values(): yield from inner(v)
        elif isinstance(x, list):
            for v in x: yield from inner(v)
    with concurrent.futures.ThreadPoolExecutor(6) as ex:
        fluff, scag, erlw, mot, xdmg = ex.map(get, ["fluff-races.json", "book/book-scag.json", "book/book-erlw.json", "book/book-mot.json", "book/book-xdmg.json"])
    for e in fluff["raceFluff"]:
        for k, v in lists(e): yield f'{e["name"]} {k}', e["source"], v
    yield from book(scag, "SCAG")
    for src, d in (("ERLW", erlw), ("MOT", mot)):
        for k, s in inner(d): yield f"{src} {k}", src, [n.strip(" .") for n in s.split(",")]
    yield from book(xdmg, "XDMG")

def used():
    text = " ".join(p.read_text(errors="ignore") for d in ("campaign", "drafts") for p in (ROOT / d).rglob("*") if p.suffix in (".md", ".txt"))
    return set(re.findall(r"[A-Z][\w'-]+", text))

def people(where):
    """Characters only: a name followed by who they are in brackets, or marked as a named creature."""
    N = r"[A-Z][\w'’-]+(?: (?:(?:de|of|the|von|van) )?[A-Z][\w'’-]+){0,2}"
    WHO = r"(?:he/|she/|they/|[a-z ,]*?(?:lawful|neutral|chaotic|unaligned)\b|(?:[a-z]+ )*(?:human|elf|elven|half-elf|dwarf|dwarven|halfling|gnome|orc|half-orc|tiefling|dragonborn|goliath|drow|goblin|aasimar|genasi|tabaxi|tortle|firbolg|kenku)\b)"
    found = set()
    def named(x):
        if isinstance(x, dict):
            if (x.get("isNpc") or x.get("isNamedCreature")) and isinstance(x.get("name"), str): found.add(x["name"])
            for v in x.values(): named(v)
        elif isinstance(x, list):
            for v in x: named(v)
    for f in PEOPLE[where]:
        d = get(f); named(d)
        s = re.sub(r"\{@\w+ ([^|{}]*)[^{}]*\}", r"\1", json.dumps(d, ensure_ascii=False))
        found |= {m.group(1) for m in re.finditer(r"\b(" + N + r"),? \(" + WHO, s)}
        src = re.search(r"-(\w+)\.json$", f)
        if src and not f.startswith("http"):
            try: named(get(f"bestiary/bestiary-{src.group(1)}.json"))
            except Exception: pass
    return sorted({re.sub(r" \((?:Tier|[A-Z]\w+ Form)[^)]*\)", "", x).strip(" ,") for x in found})

def main(a):
    if a[:1] == ["--people"]:
        if len(a) == 1: return print(", ".join(PEOPLE))
        got = people(a[1].lower())
        return print(f"{len(got)} people named in {a[1]}:\n" + ", ".join(got))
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
