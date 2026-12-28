"""Finds dialogue on a page that was copied from the voice guidance. Voice lines are examples, never lines to use.
Run from the repository root: python3 -I scripts/writing/voice_lines.py <page.md> ...
Reports any run of 5 or more words that a page's speech shares with a voice file, a voices draft or an NPC entry."""
import re, sys, glob
W = lambda t: re.findall(r"[a-z']+", t.lower().replace("’", "'"))
Q = lambda t: re.findall(r'"([^"]+)"', t.replace("“", '"').replace("”", '"'))
N = 5
FIXED = {'you have learned a powerful secret'}  # rule phrases every page must use word for word
src = {}
for f in glob.glob('.claude/skills/character-voices/voices/*.md') + glob.glob('drafts/*voices*.md') + glob.glob('campaign/setting/npcs/*.md'):
    for q in Q(open(f).read()):
        w = W(q)
        for i in range(len(w) - N + 1): src.setdefault(tuple(w[i:i+N]), f)
        if 4 <= len(w) < N: src.setdefault(tuple(w), f)
bad = 0
for p in sys.argv[1:]:
    for n, line in enumerate(open(p).read().split('\n'), 1):
        for q in Q(line):
            w = W(q)
            if ' '.join(w) in FIXED: continue
            hit = {src[tuple(w[i:i+N])] for i in range(len(w)-N+1) if tuple(w[i:i+N]) in src}
            if len(w) < N and tuple(w) in src: hit.add(src[tuple(w)])
            if hit: bad += 1; print(f'{p}:{n}: "{q[:90]}"  <- {", ".join(sorted(x.split("/")[-1] for x in hit))}')
print(f'{bad} speech(es) copied from the voice guidance')
