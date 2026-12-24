#!/usr/bin/env python3
"""Check NPC speech for written-sounding patterns.

Usage: speechcheck.py [-v] file.md ...
Counts the speeches of 15 words or more and reports how many end on a short
closing line, contain a neat list, never break off, and how long the sentences
run. -v prints the speeches that end on a short closer. These are prompts for
a reader, not rules: a flagged line can be right.
"""
import re
import sys

SPEECH = re.compile(r'^(?:> )*> "(.+)"\s*$', re.M)
BROKEN = re.compile(r"\.\.\.|\u2026|, no,|\bNo, |\bI mean\b|\bwell, |\. Well[.,]|\bsorry\b", re.I)
TRIPLE = re.compile(r"\b[\w']+, (?:[\w']+ ){1,4}?and [\w']+")


def sentences(text):
    return [s for s in re.split(r"(?<=[.!?])\s+", text) if s]


def main():
    args = sys.argv[1:]
    verbose = "-v" in args
    speeches = []
    for name in (a for a in args if a != "-v"):
        with open(name, encoding="utf-8") as fh:
            for q in SPEECH.findall(fh.read()):
                if len(q.split()) >= 15:
                    speeches.append((name.split("/")[-1], q))
    if not speeches:
        print("no speeches of 15 words or more")
        return
    n = len(speeches)
    closers = [(f, q) for f, q in speeches
               if len(sentences(q)) > 2 and len(sentences(q)[-1].split()) <= 8
               and not q.endswith("?")]
    lengths = [len(s.split()) for _, q in speeches for s in sentences(q)]
    pct = lambda k: f"{k} ({round(100 * k / n)}%)"
    print(f"speeches            {n}")
    print(f"average sentence    {sum(lengths) / len(lengths):.1f} words   target 11 to 15")
    print(f"end on a closer     {pct(len(closers))}   target under 20%")
    print(f"neat lists          {pct(sum(bool(TRIPLE.search(q)) for _, q in speeches))}   target under 15%")
    print(f"break off or fumble {pct(sum(bool(BROKEN.search(q)) for _, q in speeches))}   target over 25%")
    if verbose:
        for f, q in closers:
            print(f"  {f}: ... {' '.join(sentences(q)[-2:])}")


if __name__ == "__main__":
    main()
