"""List what a page is missing against the Eight Habits in adventure-reloaded.

    python3 -I scripts/writing/structure.py <event and room pages>

Report only. A habit that doesn't fit a page is left out on purpose.
"""
import os, re, sys

LEAD = re.compile(r"DC \d+[^.\n]*?check", re.I)
KNOWS = re.compile(r"automatically succeed|has Advantage on (?:this|the) check|no check|without a check", re.I)


def blocks(text):
    out, cur = [], None
    for n, line in enumerate(text.split("\n"), 1):
        m = re.match(r"> \[!(\w+)\](?:\*\*(.*?)\*\*)?", line)
        if m:
            cur = [m[1], m[2] or "", n, ""]
            out.append(cur)
        elif line.startswith(">") and cur:
            cur[3] += line[1:] + "\n"
        else:
            cur = None
            if line.strip():
                out.append(["prose", "", n, line])
    return out


for path in sys.argv[1:]:
    text = open(path, encoding="utf-8").read()
    name = os.path.basename(path)
    event, bl, notes = name.startswith("ev-"), blocks(text), []
    for i, (kind, title, n, body) in enumerate(bl):
        found = LEAD.search(body)
        near = body + (bl[i + 1][3] if i + 1 < len(bl) and bl[i + 1][0] == "prose" else "")
        if kind in ("exploration", "prose", "social") and found and not KNOWS.search(near):
            notes.append(f"L{n} check with nobody who already knows: {found[0][:70]}")
        if kind == "hazard" and "Creatures:" in body:
            for need, word in (("a turn in the middle", r"\*\*The turn"), ("another way out", r"way out|gives? up|giving up|surrender|leash"),
                               ("an aftermath", r"[Aa]fterward|Missed|let (?:him|her|them) go")):
                if not re.search(word, body):
                    notes.append(f"L{n} fight without {need}: {title}")
    if event:
        if text.count("[!qna]") >= 3 and "[!social]" not in text:
            notes.append("questions but no [!social] summary of who is answering")
        if re.search(r"\*\*[A-Z]\d+", text) and "Where It Happens" not in text and "Whom the Party Can Meet" not in text:
            notes.append("uses rooms but doesn't list its scenes with where and when")
    elif "overview" not in name:
        if text.count("[!qna]"):
            notes.append("a conversation on a room page: it belongs in an event")
        if not re.search(r"What (?:Changes Here|Cover Changes)|Chapter \d", text):
            notes.append("no What Changes Here")
    run = start = 0
    for kind, title, n, body in bl + [["end", "", 0, ""]]:
        if kind == "readaloud":
            start = start or n
            run += len(body.replace(">", " ").split())
        elif kind != "prose" or len(body.split()) > 25:
            if run > 200:
                notes.append(f"L{start} {run} words of boxes before the players can act")
            run = start = 0
    print(f"{name}: {len(notes)}")
    for note in notes:
        print("   ", note)
