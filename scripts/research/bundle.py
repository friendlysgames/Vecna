"""Builds one research bundle per topic.

Usage (from anywhere):
    SCRATCH=<scratchpad> python3 -I scripts/research/bundle.py <slug> \
        --wiki "Title One;Title Two" --alias "Alias One;Alias Two" [--wikis forgottenrealms,criticalrole] [--linked 20] [-i] [--max-hits 300]

Writes $SCRATCH/research/<slug>/ with:
    wiki.txt            each page named by --wiki, from every indexed wiki that has it (redirects
                        followed; the header names the wiki), then up to 20 linked pages from the
                        first wiki that had one, if they mention an alias at least 3 times
                        (first 5,000 chars; --linked N sets how many, 0 for none).
                        --wikis limits which wikis are searched
    campaign-hits.txt   every line of the campaign files that matches an alias, as file:line
    source-hits.txt     the same for sources/adventure-veor.json
    reference-hits.txt  the same for the whole-campaign reference, as ref/NN.txt:line
    summary.txt         what was found and what was not

Needs at least one offline wiki index in $SCRATCH/fandom-dump/<wiki>.sqlite (scripts/fandom-dump/README.md). The reference is extracted to
plain text once, into $SCRATCH/ref/NN.txt (page NN of sources/whole-campaign-reference.json).
SCRATCH defaults to /tmp/vecna-scratch. Bundles are research input: they hold wiki text
(CC BY-SA) and private-source lines, so keep them in the scratchpad and never commit them.
"""
import glob
import html
import json
import os
import re
import sqlite3
import sys

S = os.environ.get('SCRATCH', '/tmp/vecna-scratch')
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MAX_LINE = 600


def arg(name, default=None):
    if name in sys.argv:
        i = sys.argv.index(name)
        if i + 1 < len(sys.argv):
            return sys.argv[i + 1]
    return default


if len(sys.argv) < 2 or sys.argv[1].startswith('-'):
    sys.exit(__doc__)
slug = sys.argv[1]
wtitles = [t.strip() for t in (arg('--wiki', '') or '').split(';') if t.strip()]
aliases = [a.strip() for a in (arg('--alias', '') or '').split(';') if a.strip()]
if not aliases:
    sys.exit('Give at least one --alias.')
max_hits = int(arg('--max-hits', '300'))
max_linked = int(arg('--linked', '20'))
flags = re.I if '-i' in sys.argv else 0
rx = re.compile('|'.join(r'(?<![\w])' + re.escape(a) + r'(?![\w])' for a in aliases), flags)

wikis_arg = arg('--wikis')
dbdir = S + '/fandom-dump'
names = [w.strip() for w in wikis_arg.split(',')] if wikis_arg else sorted(os.path.basename(p_)[:-7] for p_ in glob.glob(dbdir + '/*.sqlite'))
dbs = {n: sqlite3.connect(f'{dbdir}/{n}.sqlite') for n in names if os.path.exists(f'{dbdir}/{n}.sqlite')}


def getwiki(name, t, seen=0):
    """Return (title, text) for page t in wiki `name`, following redirects, or (None, None)."""
    r = dbs[name].execute("select title,redirect,text from pages where title=? and ns=0", (t,)).fetchone()
    if not r:
        return None, None
    if r[1] and seen < 3:
        return getwiki(name, r[1], seen + 1)
    return r[0], r[2]


def links(text):
    seen = []
    for m in re.finditer(r'\[\[([^\]|#]+)', text or ''):
        t = m.group(1).strip()
        if t not in seen and not re.match(r'^(File|Category|Image):', t):
            seen.append(t)
    return seen


def plain(h):
    h = re.sub(r'<(br|/p|/div|/h\d|/li|/tr)[^>]*>', '\n', h)
    h = re.sub(r'<[^>]+>', '', h)
    return html.unescape(h)


def extract_reference():
    """Plain-text copy of each page of the reference, written once to $SCRATCH/ref/NN.txt."""
    src = R + '/sources/whole-campaign-reference.json'
    out = S + '/ref'
    if not os.path.exists(src):
        return {}
    os.makedirs(out, exist_ok=True)
    pages = json.load(open(src, encoding='utf8'))['pages']
    texts = {}
    for i, p in enumerate(pages):
        path = f'{out}/{i:02d}.txt'
        if not os.path.exists(path):
            open(path, 'w', encoding='utf8').write(plain(p['text']['content']))
        texts[f'ref/{i:02d}.txt'] = open(path, encoding='utf8').read().split('\n')
    return texts


def hits(files, name):
    """files: {label: [lines]}. Returns (lines written, truncated?)."""
    n = 0
    truncated = False
    with open(f'{OUT}/{name}', 'w', encoding='utf8') as f:
        for label, lines in sorted(files.items()):
            for i, l in enumerate(lines, 1):
                if rx.search(l):
                    if n >= max_hits:
                        truncated = True
                        break
                    s = l.strip()
                    if len(s) > MAX_LINE:
                        s = s[:MAX_LINE] + ' [line cut]'
                    f.write(f'{label}:{i}: {s}\n')
                    n += 1
        if truncated:
            f.write(f'TRUNCATED at {max_hits} hits. Narrow the alias or raise --max-hits.\n')
        if n == 0:
            f.write('No matches.\n')
    return n, truncated


OUT = f'{S}/research/{slug}'
os.makedirs(OUT, exist_ok=True)

# wiki.txt: every named page from every indexed wiki, then linked pages from the first wiki that had one
found = []
with open(f'{OUT}/wiki.txt', 'w', encoding='utf8') as f:
    if not dbs:
        f.write(f'NO WIKI INDEX in {dbdir}. Build one first (scripts/fandom-dump/README.md).\n')
    main = None
    main_wiki = None
    for t in wtitles:
        hit = False
        for name in dbs:
            title, text = getwiki(name, t)
            if not text:
                continue
            hit = True
            if (name, title) in found:
                continue
            found.append((name, title))
            f.write(f'=== WIKI PAGE [{name}]: {title}\n\n{text}\n\n')
            if main is None:
                main, main_wiki = text, name
        if not hit:
            f.write(f'NOT FOUND in any wiki ({", ".join(dbs) or "none indexed"}): {t}\n\n')
    extra = 0
    for t in links(main):
        if extra >= max_linked or main_wiki is None:
            break
        if re.match(r'^\d+ DR$|^\d{1,4} DR\b', t):
            continue
        title, text = getwiki(main_wiki, t)
        if text and (main_wiki, title) not in found and len(rx.findall(text)) >= 3 and len(text) > 600:
            found.append((main_wiki, title))
            extra += 1
            f.write(f'=== LINKED WIKI PAGE [{main_wiki}] (first 5000 chars): {title}\n\n{text[:5000]}\n\n')

# campaign, source and reference hits
patterns = ['campaign/**/*.md', 'campaign/*.txt', 'drafts/*.md', 'sources/campaign-bible.md', 'sources/SOURCE_GUIDE.md']
camp = {}
for pat in patterns:
    for fp in glob.glob(R + '/' + pat, recursive=True):
        camp[os.path.relpath(fp, R)] = open(fp, encoding='utf8', errors='replace').read().split('\n')
srcfile = R + '/sources/adventure-veor.json'
src = {'sources/adventure-veor.json': open(srcfile, encoding='utf8').read().split('\n')} if os.path.exists(srcfile) else {}
ref = extract_reference()

nc, tc = hits(camp, 'campaign-hits.txt')
ns, ts = hits(src, 'source-hits.txt')
nr, tr = hits(ref, 'reference-hits.txt')

summary = (
    f'bundle {slug}\n'
    f'aliases: {aliases}\n'
    f'wiki pages: {len(found)} {found[:6]}\n'
    f'campaign hits: {nc}{" (truncated)" if tc else ""}\n'
    f'source hits: {ns}{" (truncated)" if ts else ""}\n'
    f'reference hits: {nr}{" (truncated)" if tr else ""}\n'
)
open(f'{OUT}/summary.txt', 'w', encoding='utf8').write(summary)
print(summary + f'written to {OUT}')
