"""Index a Fandom (MediaWiki) XML dump into SQLite.

Usage: python3 -I scripts/fandom-dump/build_index.py <dump.xml> <out.sqlite>

Table: pages(title text primary key, ns int, redirect text, text text).
The XML namespace is read from the file, because the export version differs between wikis.
"""
import re
import sqlite3
import sys
import xml.etree.ElementTree as ET

src, dst = sys.argv[1], sys.argv[2]
head = open(src, encoding='utf8', errors='replace').read(4000)
m = re.search(r'xmlns="([^"]+)"', head)
ns = '{' + m.group(1) + '}' if m else ''
db = sqlite3.connect(dst)
db.execute("create table if not exists pages(title text primary key, ns int, redirect text, text text)")
n = 0
for ev, el in ET.iterparse(src, events=("end",)):
    if el.tag == ns + "page":
        title = el.findtext(ns + "title")
        nsn = int(el.findtext(ns + "ns") or 0)
        red = el.find(ns + "redirect")
        rev = el.find(ns + "revision")
        txt = rev.findtext(ns + "text") if rev is not None else ""
        db.execute("insert or replace into pages values(?,?,?,?)", (title, nsn, red.get("title") if red is not None else None, txt))
        n += 1
        el.clear()
db.commit()
print(n, "pages")
