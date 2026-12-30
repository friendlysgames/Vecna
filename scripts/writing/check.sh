#!/bin/bash
# check.sh files... : voice, banned words, and runs of 8 words shared with the published book.
# Paths are relative to the repository root. For campaign pages, not drafts.
cd "$(dirname "$0")/../.."
python3 .claude/skills/vecna-voice/scripts/voicecheck.py "$@"
grep -nE "—|\bGM\b|\bXP\b|Valeria|\.webp|up to you|DM decides|you feel|\(new\)|blueprint|user ruling|Homebrew|\bdraft\b" "$@" 
python3 -I - "$@" <<'P'
import re,json,sys
src=json.dumps(json.load(open('sources/adventure-veor.json')))
src=re.sub(r'\{@\w+ ([^|}]*)[^}]*\}',r'\1',src).replace('\\"','"'); W=lambda t:re.findall(r"[a-z']+",t.lower())
w=W(src); S={tuple(w[i:i+8]) for i in range(len(w)-7)}
for f in sys.argv[1:]:
    t=W(open(f).read()); h=[i for i in range(len(t)-7) if tuple(t[i:i+8]) in S]
    if h: print('COPY',f.split('/')[-1],{' '.join(t[i:i+8]) for i in h})
P
# AND-CHAIN: clauses strung together with back-to-back "and"s (user ruling: a sign of AI, in speech and narration)
python3 -I - "$@" <<'Q'
import re,sys
for f in sys.argv[1:]:
    for n,l in enumerate(open(f).read().split('\n'),1):
        for s in re.split(r'(?<=[.!?])["\s]+',l):
            if len(re.findall(r', and ',s))>=2: print(f'AND-CHAIN {f.split("/")[-1]}:{n} {s.strip("> ")[:200]}')
Q
