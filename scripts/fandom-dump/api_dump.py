"""Index a MediaWiki wiki straight from its API, for wikis whose dump cannot be downloaded.

Usage: python3 -I scripts/fandom-dump/api_dump.py <api url> <out.sqlite> [--namespaces 0,14] [--delay 1.5]

Example: python3 -I scripts/fandom-dump/api_dump.py https://criticalrole.fandom.com/api.php <scratchpad>/fandom-dump/criticalrole.sqlite

Use this only when get_dump.py cannot (no dump, or a Deep Archive dump such as the Critical Role wiki's).
Fandom's Cloudflare challenge blocks ordinary page fetches, but api.php answers, so this asks the API for
the current wikitext of 50 pages per request and writes the same table that build_index.py writes:
pages(title, ns, redirect, text). Only current revisions; no images, no history.

WikiTeam3 (pip install wikiteam3) also works against this API, but its --xmlapiexport mode fetches one page
per request, about 25 pages a minute, so a 10,000 page wiki takes 6 to 7 hours. This script asks for 50 pages
at a time and takes minutes. Be polite: the default delay is 1.5 seconds between requests, and the script
stops after repeated failures.
"""
import json
import re
import sqlite3
import subprocess
import sys
import time

args = [a for a in sys.argv[1:] if not a.startswith('--')]
opts = {}
for i, a in enumerate(sys.argv):
    if a in ('--namespaces', '--delay') and i + 1 < len(sys.argv):
        opts[a] = sys.argv[i + 1]
        args = [x for x in args if x != sys.argv[i + 1]]
if len(args) != 2:
    sys.exit(__doc__)
api, dst = args
namespaces = [int(n) for n in opts.get('--namespaces', '0').split(',')]
delay = float(opts.get('--delay', '1.5'))
UA = 'campaign-research-bot/1.0'

db = sqlite3.connect(dst)
db.execute("create table if not exists pages(title text primary key, ns int, redirect text, text text)")


def call(params):
    cmd = ['curl', '-s', '--max-time', '90', '-A', UA, '-G', api, '-w', '\n%{http_code}']
    for k, v in params.items():
        cmd += ['--data-urlencode', f'{k}={v}']
    out = subprocess.run(cmd, capture_output=True, text=True).stdout
    body, _, code = out.rpartition('\n')
    if code != '200':
        raise RuntimeError(f'HTTP {code}')
    return json.loads(body)


total = 0
for ns in namespaces:
    cont = {}
    failures = 0
    while True:
        params = {'action': 'query', 'format': 'json', 'formatversion': '2', 'generator': 'allpages',
                  'gapnamespace': ns, 'gaplimit': 50, 'prop': 'revisions', 'rvprop': 'content', 'rvslots': 'main'}
        params.update(cont)
        try:
            d = call(params)
            failures = 0
        except Exception as e:  # noqa: BLE001
            failures += 1
            print('request failed:', e, flush=True)
            if failures >= 4:
                sys.exit('Stopping after repeated failures; rerun to continue (existing pages are kept).')
            time.sleep(delay * 4 * failures)
            continue
        for p in d.get('query', {}).get('pages', []):
            revs = p.get('revisions') or [{}]
            text = ((revs[0].get('slots') or {}).get('main') or {}).get('content') or ''
            m = re.match(r'\s*#REDIRECT\s*\[\[([^\]|#]+)', text, re.I)
            db.execute("insert or replace into pages values(?,?,?,?)",
                       (p['title'], p.get('ns', ns), m.group(1).strip() if m else None, text))
            total += 1
        db.commit()
        print(f'namespace {ns}: {total} pages', flush=True)
        if 'continue' not in d:
            break
        cont = d['continue']
        time.sleep(delay)
print('done,', total, 'pages in', dst)
