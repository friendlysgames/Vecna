# Fandom wiki offline copies

The Fandom sites block automated fetches (Cloudflare challenge), so a wiki cannot be read with a web fetch. Fandom publishes an official database dump of most wikis on S3, and the cloud container can reach it. Do not commit a dump or an index. Rebuild them in the scratchpad each session; each takes seconds to a minute.

This method comes from the Waterdeep repo, which used it for the Forgotten Realms Wiki. It works for any Fandom wiki that publishes a dump. Use the wikis for **lore only** (names, places, history, institutions, cast). They rank below the campaign files, the whole-campaign reference and the source adventure.

## Build an index

`<scratchpad>` is your session scratchpad directory. Run from the repo root. `<wiki>` is the wiki's subdomain (the `xxx` in `xxx.fandom.com`).

```bash
python3 -I scripts/fandom-dump/get_dump.py <wiki> <scratchpad>/fandom-dump
```

That downloads the dump, indexes it into `<scratchpad>/fandom-dump/<wiki>.sqlite` and deletes the compressed dump and the XML (`--keep` keeps them). It installs `py7zr` into `<scratchpad>/tools` if it is missing. A wiki with no dump, or one stored in S3 Deep Archive, stops with a clear message.

### When there is no downloadable dump

Fandom's Cloudflare challenge blocks ordinary page fetches, but `api.php` still answers. `api_dump.py` reads the current wikitext straight from the API, 50 pages per request with a 1.5 second delay, and writes the same `<wiki>.sqlite`:

```bash
python3 -I scripts/fandom-dump/api_dump.py https://criticalrole.fandom.com/api.php <scratchpad>/fandom-dump/criticalrole.sqlite
```

A 10,000-page wiki takes about 7 minutes. Only current revisions of the main namespace are fetched (`--namespaces 0,14` adds more); there are no images and no history. WikiTeam3 (`pip install wikiteam3`, then `python3 -m wikiteam3.dumpgenerator --api <url> --xml --curonly --xmlapiexport --namespaces 0`) also works against this API, but it fetches one page per request, about 25 pages a minute, so the same wiki would take 6 to 7 hours.

## Wikis checked for this campaign

| Wiki | Covers | Pages | Status |
|---|---|---|---|
| `forgottenrealms` | Faerûn and the wider Realms multiverse, plus many deities and planes | 173,049 | indexed, dump dated 21 Oct 2026 |
| `dragonlance` | Krynn, Lord Soth, Nightlund, Dargaard Keep | 14,426 | indexed, dump dated 23 Sep 2026 |
| `ravenloft` | Barovia, Strahd, Mordent and the Domains of Dread | 2,983 | indexed, dump dated 23 Sep 2026 |
| `greyhawk` | Oerth (a small wiki: no Rerak page) | 1,665 | indexed, dump dated 25 Oct 2026 |
| `planescape` | Sigil and the planes | 2,978 | indexed, dump dated 23 Sep 2026 |
| `spelljammer` | Wildspace and the Astral Sea (no "Astral Plane" page) | 4,516 | indexed, dump dated 23 Sep 2026 |
| `eberron` | Eberron | not indexed | dump exists (Oct 2025); the campaign does not use it |
| `criticalrole` | Exandria | about 9,700 in the main namespace | indexed through the API with `api_dump.py`, because its dump is in S3 Deep Archive storage and refuses downloads |
| `dungeonsanddragons` | the main D&D wiki | n/a | HTTP 403, no dump |

Coverage varies a lot. A wiki can lack the page you want even when it covers the setting, and the Forgotten Realms Wiki has no pages for Exandria, Wildemount, Marquet, Ank'Harel or the Cobalt Soul. Exandria canon comes from the 5etools mirror (*Explorer's Guide to Wildemount*) through `rules-lookup`. Before trusting that a wiki has nothing on a topic, search its text as well as its titles.

## Look things up

```bash
python3 -I scripts/fandom-dump/getpage.py <scratchpad>/fandom-dump/ravenloft.sqlite "Strahd von Zarovich"
python3 -I scripts/fandom-dump/search.py <scratchpad>/fandom-dump/forgottenrealms.sqlite "Vlaakith" --limit 10
python3 -I scripts/fandom-dump/search.py <scratchpad>/fandom-dump/dragonlance.sqlite "Nightlund" --titles
```

- `getpage.py` prints one page as raw wikitext and follows redirects.
- `search.py` lists the pages whose text contains a phrase (case-insensitive), with up to three matching lines each. `--titles` searches page titles instead.
- Table is `pages(title, ns, redirect, text)`. Namespace 0 holds the articles. Search it with SQL if you need more (`text like '%Astral%'`).
- Pages are raw wikitext: infobox fields, `{{Cite ...}}` book citations and `[[links]]`. A link such as `[[w:c:criticalrole:Deity|Exandrian pantheons]]` points to another Fandom wiki. The citation templates say which book a fact comes from.
- The wikis mix every edition and era of their settings. Note the edition or era a fact comes from before using it.

## Research bundles

`scripts/research/bundle.py` builds one research bundle per topic. It searches every index in `<scratchpad>/fandom-dump/` (or only the ones named with `--wikis`) and puts each wiki's pages in `wiki.txt` under a `=== WIKI PAGE [wiki]: Title` header. It also collects every line of the campaign files, the source adventure and the whole-campaign reference that mentions the topic, each tagged `file:line`. Agents without a shell (`source-researcher`) read the bundle from disk. `scripts/research/check_quotes.py` verifies the quotes in a research notes file against it.

## Rules

- Wiki text is CC BY-SA. Use it as research. Never paste wiki prose into campaign files; write it in our own words.
- Published canon can disagree with the remix. The remix wins. Quote both sides and let the user decide.
- Gods are shared across worlds under local names (see `.claude/skills/vecna-voice/references/vecna-facts.md`). Wikis list a different page per world; treat matching names as one being, and verify each match.
