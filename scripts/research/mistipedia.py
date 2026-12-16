#!/usr/bin/env python3
"""Fetch pages of Mistipedia (the Fraternity of Shadows Ravenloft wiki) as plain text.

Usage: python3 -I scripts/research/mistipedia.py <outdir> <Page_Title> [<Page_Title> ...]

Writes <outdir>/<Page_Title>.txt for each page. Titles use underscores, as in the wiki's URLs
(http://fraternityofshadows.com/wiki/<Page_Title>). The wiki rate-limits hard (HTTP 429), so the script waits
between pages and retries a refused page after a longer pause. The output is research material: keep it in the
scratchpad, never commit it and never paste it into a campaign page. It is a different site from the Ravenloft
wiki on Fandom, which scripts/fandom-dump/ indexes; the two disagree in places, so name the one you quote.
"""
import html
import os
import re
import sys
import time
import urllib.error
import urllib.request

BASE = "http://fraternityofshadows.com/wiki/"
PAUSE = 12
RETRY_PAUSE = 60


def fetch(title):
    req = urllib.request.Request(BASE + title, headers={"User-Agent": "Mozilla/5.0 (research script)"})
    page = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")
    m = re.search(r'<div id="mw-content-text".*?(?=<div class="printfooter"|<div id="catlinks")', page, re.S)
    body = m.group(0) if m else page
    body = re.sub(r"<(script|style).*?</\1>", "", body, flags=re.S)
    body = re.sub(r"</(p|h\d|li|tr|div)>", "\n", body)
    body = re.sub(r"<[^>]+>", "", body)
    return re.sub(r"\n\s*\n+", "\n\n", html.unescape(body)).strip()


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for i, title in enumerate(sys.argv[2:]):
        if i:
            time.sleep(PAUSE)
        for attempt in (1, 2):
            try:
                text = fetch(title)
            except urllib.error.HTTPError as err:
                if err.code == 429 and attempt == 1:
                    time.sleep(RETRY_PAUSE)
                    continue
                print(f"{title}: HTTP {err.code}")
                break
            with open(os.path.join(out, title + ".txt"), "w", encoding="utf-8") as fh:
                fh.write(text)
            print(f"{title}: {len(text)} characters")
            break


if __name__ == "__main__":
    main()
