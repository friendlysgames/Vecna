# Forgotten Realms Wiki offline copy

The Fandom site blocks automated fetches (Cloudflare challenge), so the wiki cannot be read with a web fetch. Fandom publishes an official database dump of each wiki on S3, and the cloud container can reach it. Do not commit the dump (about 430 MB) or the index (about 380 MB). Rebuild them in the scratchpad each session; it takes under a minute.

This method comes from the Waterdeep repo. Use the wiki for **lore only** (names, places, history, institutions, cast). It is the lowest-ranked source: the campaign files, the source adventure and the whole-campaign reference all outrank it.

## Build the index

`<scratchpad>` is your session scratchpad directory. Run from the repo root.

```bash
D=<scratchpad>/fandom-dump; mkdir -p $D <scratchpad>/tools
curl -o $D/frwiki.xml.7z https://s3.amazonaws.com/wikia_xml_dumps/f/fo/forgottenrealms_pages_current.xml.7z
pip install --target <scratchpad>/tools py7zr
PYTHONPATH=<scratchpad>/tools python3 -c "import py7zr; py7zr.SevenZipFile('$D/frwiki.xml.7z').extractall('$D')"
python3 -I scripts/fandom-dump/build_index.py $D/forgottenrealms_pages_current.xml $D/frwiki.sqlite
```

## Look things up

```bash
python3 -I scripts/fandom-dump/getpage.py $D/frwiki.sqlite "Tu'narath"
python3 -I scripts/fandom-dump/search.py $D/frwiki.sqlite "Vlaakith" --limit 10
python3 -I scripts/fandom-dump/search.py $D/frwiki.sqlite "Havock" --titles
```

- `getpage.py` prints one page as raw wikitext and follows redirects.
- `search.py` lists the pages whose text contains a phrase (case-insensitive), with up to three matching lines each. `--titles` searches page titles instead.
- Table is `pages(title, ns, redirect, text)`. Namespace 0 holds the articles. Search it with SQL if you need more (`text like '%Astral%'`).
- Pages are raw wikitext: infobox fields, `{{Cite ...}}` book citations and `[[links]]`. The citation templates say which book a fact comes from.
- Infobox fields are often blank for 5e entries. The per-edition fields and the prose carry the lore.
- The wiki mixes every edition and every era of the setting. Note the edition or era a fact comes from before using it.

## Research bundles

`scripts/research/bundle.py` builds one research bundle per topic: the wiki pages, plus every line of the campaign files, the source adventure and the whole-campaign reference that mentions the topic, each tagged with `file:line`. Agents without a shell (`source-researcher`) read the bundle from disk. See `scripts/research/bundle.py` for usage and `scripts/research/check_quotes.py` to verify the quotes in a research notes file.

## Rules

- Wiki text is CC BY-SA. Use it as research. Never paste wiki prose into campaign files; write it in our own words.
- Published canon can disagree with the remix. The remix wins. Quote both sides and let the user decide.
- Gods are shared across worlds under local names (see `.claude/skills/vecna-voice/references/vecna-facts.md`). The wiki lists a different page per world; treat matching portfolios as one being only when the user's ruling says so, and verify each match.
