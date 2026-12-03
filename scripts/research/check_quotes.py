"""Checks that every quote in a research notes file appears at its stated file and line.

Usage: SCRATCH=<scratchpad> python3 -I scripts/research/check_quotes.py <notes.md>

Two quote forms are checked.

    > Exact text copied from the file.
    > — `path:LINE`              (also `path:A-B`, or several paths separated by commas)

    > "Exact text." — `path:LINE`

A quote passes when its first 45 characters (markup, quote marks and spacing ignored) are found
in the cited lines. A `# Heading` that matches a bundle slug (or a `## slug` heading) makes bare
file names such as `wiki.txt` or `campaign-hits.txt` resolve inside that bundle.

Paths resolve as follows: `campaign/`, `sources/`, `drafts/`, `scripts/` and `.claude/` from the
repo root; `ref/NN.txt` from $SCRATCH/ref; a bare bundle file name inside the current bundle;
`<slug>/file` inside $SCRATCH/research; an absolute path as written.
Prints MISS for every quote that does not match and a total at the end. Exit code 1 if any miss.
"""
import os
import re
import sys
import unicodedata

S = os.environ.get('SCRATCH', '/tmp/vecna-scratch')
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
B = S + '/research'
BUNDLE_FILES = ('wiki.txt', 'campaign-hits.txt', 'source-hits.txt', 'reference-hits.txt', 'summary.txt')
REPO_DIRS = ('campaign/', 'sources/', 'drafts/', 'scripts/', '.claude/')

if len(sys.argv) < 2:
    sys.exit(__doc__)
slugs = set(os.listdir(B)) if os.path.isdir(B) else set()
cur = ['']


def slugify(n):
    n = unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', n).strip('-')


def resolve(f):
    if f.startswith('/'):
        return f
    if f.startswith(REPO_DIRS):
        return R + '/' + f
    if f.startswith('ref/'):
        return S + '/' + f
    if f in BUNDLE_FILES and cur[0]:
        return f'{B}/{cur[0]}/{f}'
    return B + '/' + f


def norm(s):
    s = re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]', r'\1', s)
    s = s.replace('`', '').replace('*', '')
    s = re.sub(r'\s+', ' ', s.replace('"', '').replace("'", '').replace('\\"', ''))
    return s.strip()


cache = {}


def lines_of(p):
    if p not in cache:
        cache[p] = open(p, encoding='utf8', errors='replace').read().split('\n')
    return cache[p]


def locs(spec):
    for loc in re.split(r',\s*', spec):
        m = re.match(r'^(.*?):(\d+)(?:-(\d+))?$', loc.strip().strip('`'))
        if m:
            yield m.group(1), int(m.group(2)), int(m.group(3) or m.group(2))


notes = open(sys.argv[1], encoding='utf8').read().split('\n')
cite = re.compile(r'^(?:> )?— `([^`]+)`')
inline = re.compile(r'^> "(.*)" — `([^`]+)`\s*$')
head = re.compile(r"^#{1,2}\s+(?:\d+\.\s*)?([A-Za-zÀ-ÿ' ]+?)\s*$")
ok = bad = skipped = 0

for i, ln in enumerate(notes):
    hm = head.match(ln)
    if hm and slugify(hm.group(1)) in slugs:
        cur[0] = slugify(hm.group(1))
    im = inline.match(ln)
    if im:
        q, spec = im.group(1), im.group(2)
        for f, a, b in locs(spec):
            try:
                seg = norm(' '.join(lines_of(resolve(f))[a - 1:b]))
            except OSError:
                print('NOFILE', f)
                bad += 1
                continue
            parts = [x for x in re.split(r' / ', q) if len(norm(x)) >= 3]
            if len(norm(q)) < 12:
                skipped += 1
            elif all(norm(x)[:45] in seg for x in parts[:3]):
                ok += 1
            else:
                bad += 1
                print('MISS-inline', f'{f}:{a}-{b}', '|', norm(q)[:60], '|', seg[:60])
        continue
    cm = cite.match(ln.strip()) or cite.match(ln)
    if not cm:
        continue
    j = i - 1
    while j >= 0 and notes[j].strip() == '':
        j -= 1
    qs = []
    while j >= 0 and notes[j].startswith('>') and not cite.match(notes[j]):
        qs.append(notes[j][1:].strip())
        j -= 1
    qs = [q for q in reversed(qs) if len(norm(q)) >= 12]
    for f, a, b in locs(cm.group(1)):
        try:
            seg = norm(' '.join(lines_of(resolve(f))[a - 1:b]))
        except OSError:
            print('NOFILE', f)
            bad += 1
            continue
        if not qs:
            skipped += 1
        elif any(norm(q)[:45] in seg for q in qs):
            ok += 1
        else:
            bad += 1
            print('MISS', f'{f}:{a}-{b}', '|', norm(qs[0])[:70], '|', seg[:70])

print('ok', ok, 'bad', bad, 'skipped', skipped)
sys.exit(1 if bad else 0)
