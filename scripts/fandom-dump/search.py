"""Search the offline Forgotten Realms Wiki index.

Usage: python3 -I scripts/fandom-dump/search.py <frwiki.sqlite> <phrase> [--titles] [--limit N]

Lists article pages (namespace 0, redirects skipped) whose text contains the phrase,
case-insensitive, with up to three matching lines each. With --titles, searches page
titles instead. Build the index first (see scripts/fandom-dump/README.md).
"""
import sqlite3
import sys

args = [a for a in sys.argv[1:] if not a.startswith('--')]
flags = [a for a in sys.argv[1:] if a.startswith('--')]
limit = 20
if '--limit' in flags:
    # --limit takes the next positional-looking value
    i = sys.argv.index('--limit')
    limit = int(sys.argv[i + 1])
    args = [a for a in args if a != sys.argv[i + 1]]
if len(args) < 2:
    sys.exit(__doc__)
db = sqlite3.connect(args[0])
phrase = ' '.join(args[1:])
like = '%' + phrase.replace('%', '\\%').replace('_', '\\_') + '%'
if '--titles' in flags:
    rows = db.execute("select title from pages where ns=0 and redirect is null and title like ? escape '\\' order by length(title) limit ?", (like, limit)).fetchall()
    for (t,) in rows:
        print(t)
    sys.exit(0)
rows = db.execute("select title, text from pages where ns=0 and redirect is null and text like ? escape '\\' order by length(text) desc limit ?", (like, limit)).fetchall()
low = phrase.lower()
for title, text in rows:
    print('==', title)
    shown = 0
    for line in (text or '').split('\n'):
        if low in line.lower():
            print('  ', line.strip()[:240])
            shown += 1
            if shown == 3:
                break
print(f'({len(rows)} pages shown, limit {limit})')
