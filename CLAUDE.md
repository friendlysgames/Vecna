# CLAUDE.md

> **Status: basic first draft.** The tooling in `.claude/` was imported from the Waterdeep campaign repo and has been converted to Vecna (voice skills renamed `vecna-*`, chapter-based structure, agents retargeted). Rules below marked *provisional* are defaults to confirm or replace. Campaign facts that skills and agents cite live in `.claude/skills/vecna-voice/references/vecna-facts.md`.

---

## Project Purpose

This is a campaign design workspace for a remix of **Vecna: Eve of Ruin**. The remix replaces the original artifact hunt with a multiversal **General Hunt**: the party eliminates Vecna's most powerful generals one at a time to sabotage his Ritual of Remaking, while a patron they trust, Kas disguised as Mordenkainen, manipulates them toward his own usurpation.

The primary role here is creative brainstorming partner and DM assistant: outlines, NPCs, encounters, stat blocks and adventure text. Assume the DM owns the source adventure and knows it. Do not summarize the original unless asked. Focus on remix, improvement and original design.

---

## Edition

All content uses **2024 D&D 5th Edition** rules and terminology. Never default to 2014 rules.

---

## Campaign Snapshot

- **Levels:** 10 to 20, milestone advancement, one level per chapter.
- **Premise:** Characters are graduates of Van Richten's Academy of Monster Hunters, except Morana, who joins in Chapter 1 when the party meets her in the Shadowfell and gains the Link there, in the Dolindar tomb. A Vecnan ritual in Neverwinter gives the others **Vecna's Link**, which guides them to each general and lets them bypass the protections around them.
- **Patrons:** The Wizards Three in Sigil: Alustriel Silverhand, Tasha, and **Kas posing as Mordenkainen** (revealed in Chapter 9).
- **Central mechanic:** *The Power of Secrets.* Secrets learned in play can be spent for a one-time effect, or kept for a cumulative bonus against Vecna in Chapter 11 (tiers at 6, 12, 17 and 22 kept).
- **Interludes:** six required Sigil episodes, one in each break from Chapter 3 to 4 through Chapter 8 to 9: The Debt Collector, The Stolen Technique, The Vanishing Guest, The Missing Fence, The Forbidden Translation, The Stolen Voice. They pace the campaign and give no level.

| Ch. | Level | Title (remix, per Introduction) | Setting | General or threat |
|---|---|---|---|---|
| 1 | 10 | Return from Neverdeath Graveyard | Neverwinter, Shadowfell | Jerot Galgin and the Vecnan cult |
| 2 | 11 | The Wizards Three | Sigil, Underdark | Ker-arach, the spiderdragon |
| 3 | 12 | The Lambent Zenith's Last Voyage | Astral Sea | Cosmic Horror |
| 4 | 13 | The Curator's Gambit | Exandria (Ank'Harel) | Curator of Whispers (ally: J'mon Sa Ord) |
| 5 | 14 | The House on Gryphon Hill | Mordent | Creature Strahd (ally: Alchemist Strahd) |
| 6 | 15 | The Sorrow of Dargaard Keep | Krynn | Lord Soth (ally: Eleos) |
| 7 | 16 | Tomb of Wayward Souls | Oerth | Rerak, the False Lich |
| 8 | 17 | The Dragon Queen's Pride | Avernus | Windfall, Champion of Tiamat |
| 9 | 18 | The Betrayer Revealed | Sigil | Kas's betrayal |
| 10 | 19 | The War of Pandesmos | Pandemonium | Kas, at the Cave of Shattered Reflection |
| 11 | 20 | The Spire of Secrets | Sigil Penumbra | Vecna the Archlich |

---

## Workspace Structure

| Path | Contents |
|---|---|
| `campaign/Chapter_by_chapter_remix_1.txt` | The 11-chapter outline. Treat as the master plot. |
| `campaign/chapters/01-return-from-neverdeath-graveyard/` | **Chapter 1, finished** (session 11): overview, flowchart, ten events, design notes. The model for voice, length and dialogue in every later chapter. |
| `campaign/locations/neverdeath-catacombs/`, `campaign/locations/dolindar-tomb/` | Chapter 1's two location journals: C1 to C26 and B1 to B6. |
| `campaign/chapters/02-the-wizards-three/` | **Chapter 2, being written from scratch** (session 12) to `drafts/plans/chapter-2-plan.md`, one event at a time, each read by the user before the next begins. Agreeing to a fact or an idea is not approval of a page. Event 1 is finished: after it the user said to carry on with the rest of the chapter. Events 2 to 15, the sanctum's rooms (`campaign/locations/sigil-sanctum/`, written to hold for the whole campaign) and the Web's Edge overview with rooms W1 to W12 and Ker-arach's page (`campaign/locations/webs-edge/`) are approved. The version from sessions 10 and 11 was removed at the user's request: don't restore it or copy from it. |
| `campaign/interludes/01-the-light-we-carried/` | **Chapter 1.5, finished:** Ritsi's burial and the downtime after it. |
| `campaign/guides/dm-guide/` | DM Guide: Session 0, triggers, character flaws, bonds and secrets (flaws and bonds in full tables, secrets trimmed to the party's chosen three), secret explanations, history of the multiverse, Vecna's roleplaying notes, adventure summary, the General Hunt, Vecna's Link, the Wizards Three, the Power of Secrets, pacing, non-deadly resolutions. |
| `campaign/guides/players-guide/` | Welcome, setting expectations, flaws, bonds, secrets, Vecna's Link, the Power of Secrets, milestone progression, triggers and accommodations. Spoiler-free. |
| `campaign/setting/multiverse/` | Lore of the multiverse and one page per plane, world or realm (14 pages). |
| `campaign/setting/organizations/` | Factions overview and nine faction pages: the Wizards Three, Vecnan Cults, the Cobalt Soul, Lord Soth's Legion, Forces of Tiamat, Van Richten's Academy, Lolth's Forces, The Ambush Force (Kas's army, named so that no title spoils him) and Vecna's Last Guard. The Ulmist Inquisition and the Blue Fire Wardens were cut (user ruling). |
| `campaign/setting/places/` | One lore page per place the party visits, in chapter order (10 pages: Neverwinter, Evernight, the Underdark and Web's Edge, Ank'Harel and Marquet, Mordent and Gryphon Hill, Dargaard Keep and Nightlund, the Isle of Serpents, the Red Belvedere, Pandesmos, Vecna's Grasp). There is no Sigil Penumbra page (user ruling). |
| `campaign/setting/npcs/` | One entry per NPC with a speaking role, in chapter order, each carrying the NPC's approved voice (created as written; see File Type 7 in `adventure-reloaded`). DM-only. |
| `campaign/Vecna__Eve_of_Ruin_Remix_-_NPC_Profiles.txt` | NPC profiles in the Roleplaying Information / Character Information format. Being recalibrated to the NPCs the campaign actually has (session 5). Planning document, CRLF line endings. |
| `campaign/Sigil_Gazetteer__The_City_of_Doors.txt` | Planning draft: Sigil's six wards, seven key locations with services, prices, NPC profiles and quest hooks, three faction headquarters, two Important NPCs, and a d12 random encounter table. Foundry-style HTML (`fvtt advice` callouts, `narrative` divs), not markdown. |
| `drafts/` | Earlier written chapters in the old standard adventure format, kept for later conversion to Ember style: `chapter-1-return-from-neverdeath-graveyard.md`, `chapter-2-the-wizards-three.md`, `chapter-3-the-lambent-zeniths-last-voyage.md` and `sigil-side-quests.md` (six side quests built on the gazetteer). Outside `campaign/` on purpose, so the viewer skips them. |
| `drafts/treasure-plan.md`, `drafts/kas-timeline.md` | Campaign-wide plans that every chapter follows (session 10): treasure for levels 10 to 20 with the growing items, and Kas's tells from Chapter 2 to 9. Not shown in the viewer. |
| `01 - Ember.zip` | The Ember export, the structural and voice reference for page layout. Extract it to the scratchpad before using it: `unzip -q "01 - Ember.zip" -d <scratchpad>/ember`. |
| `.claude/skills/` | 18 skills: 16 converted from Waterdeep, plus `find-skills` and `pdf`. See below. |
| `.claude/agents/` | 7 agents, converted from Waterdeep. See below. |
| `scripts/build-viewer.py`, `docs/`, `.github/workflows/deploy-pages.yml` | The campaign viewer and its GitHub Pages deploy. See below. |
| `sources/SOURCE_GUIDE.md` | Our own map of the source adventure. **Read it before writing or changing any chapter, encounter, NPC or location.** |
| `sources/campaign-bible.md` | The party profile: the four PCs, their secrets and arcs. DM-only, contains Kas spoilers, private. |
| `sources/adventure-veor.json` | Private reference copy of the published adventure (5etools JSON). Private use only: do not quote it at length in campaign files or publish it. It is tracked in git, so it is publicly readable for as long as the repository is public (see Repository Visibility). It has no stat blocks. |
| `sources/ravenloft-ii-house-on-gryphon-hill.pdf` | Private reference: the published AD&D module *Ravenloft II: The House on Gryphon Hill* (TSR #9181, 69 pages), the source behind Chapter 5. It has a text layer (the cover and last page are images). Read it with the `pdf` skill: `pdftotext` without `-layout` gives reading order, and `pdftoppm` renders maps and stat blocks. Private use only: never quote it at length or paste from it, and never name it on a campaign page. Tracked in git by the user's decision, so it is publicly readable while the repository is public (see Repository Visibility). |
| `sources/shadow-of-the-black-rose.pdf`, `.txt` | Private reference: *Shadow of the Black Rose* (Dragonlance Nexus, 50 pages), the source behind Chapter 6's Dargaard Keep: area numbers, names, lore. The `.txt` is a column-by-column extraction with stray spaces; its handouts are scrambled and many stat numbers are missing, so read those from the PDF pages. Private use only: never quote it at length or paste from it, and never name it on a campaign page. Tracked in git by the user's decision, so it is publicly readable while the repository is public. |
| `sources/whole-campaign-reference.json` | Private reference: the user's earlier whole-campaign write-up as a Foundry JournalEntry export (13 pages: Chapters 1 to 11, the Sigil Gazetteer, the Sigil side quests). Several chapters are due for rewrites, so use it for lore (names, places, history, institutions), not for structure or encounters. Read it with `python3 -I`, never paste from it. Its chapter titles differ from the Introduction's; see `sources/SOURCE_GUIDE.md`. |
| `sources/player-stories/` | Private: the players' own accounts of their characters' secrets (Daelilah's Survivor's Debt story, Rudolph's Infernal Contract account), as the DM supplied them. The campaign files use only their facts, recorded on the facts sheet. Never quote them on a campaign page. |
| `sources/deities-of-exandria.txt` | Private reference: epithets and provinces of Exandria's gods. Our own prose names deities; never paste the file. The gods are shared across worlds under local names (see `vecna-facts.md`). |
| `scripts/source_section.py` | Reads one section of the source as plain text. `python3 scripts/source_section.py "<section>"`. |
| `scripts/fandom-dump/` | Offline Fandom wikis (the Fandom site blocks fetches; the official S3 dumps do not). `get_dump.py <wiki>` downloads and indexes any wiki that publishes a dump (Forgotten Realms, Dragonlance, Ravenloft, Greyhawk, Planescape and Spelljammer work), and `api_dump.py` reads a wiki straight from its API when no dump can be downloaded (Critical Role). `getpage.py` prints a page and `search.py` finds pages by phrase. The method comes from the Waterdeep repo. Never commit a dump or an index. |
| `scripts/writing/` | Checks used while writing: `check.sh` (voice, banned words, copying), `overlap.py` (phrasing shared with an old draft), `repeats.py`, `voice_lines.py` (dialogue copied from the voice guidance), `structure.py` (what an event or room is missing against the Eight Habits in `adventure-reloaded`, a reminder and not a gate), `brief.py` (the fixed part of every brief), `names.py` (names from the published lists, read live and never saved here), `viewer-check.js` and the report-only polish brief `polish-round.md`. |
| `scripts/research/` | `bundle.py` builds a per-topic research bundle (wiki pages plus every campaign, source and reference line that mentions the topic, each as `file:line`) for agents that have no shell. `check_quotes.py` verifies the quotes in a research notes file against it. `mistipedia.py` fetches pages of Mistipedia, the Fraternity of Shadows Ravenloft wiki (a different site from the Ravenloft wiki on Fandom; it rate-limits, so it fetches slowly). Bundles and fetched pages live in the scratchpad and are never committed. |

### Target layout for new content (created only when content is written)

```
campaign/chapters/NN-slug/   overview.md, flowchart.md, ev-NN-slug.md, design-notes.md   (one Foundry Journal Entry per chapter)
campaign/interludes/NN-slug/ same pages as a chapter journal   (one per Interlude, in play order; 01 is Chapter 1.5, The Light We Carried, and 02 to 07 are the six Sigil Interludes)
campaign/locations/slug/     area-overview.md and keyed rooms
campaign/guides/             players-guide/, dm-guide/, secrets tracker
campaign/setting/            multiverse/, organizations/, places/, npcs/   (lore, faction, place and NPC pages)
```

`sources/` holds the published adventure JSON and `sources/SOURCE_GUIDE.md`, which maps it. Read the guide before working from the source. Remix planning drafts such as the Sigil gazetteer live in `campaign/` as `.txt`, not in `sources/`.

---

## Known Gaps and Inconsistencies

Resolve these before treating the files as final. Do not silently pick a side.

- **Chapter titles (resolved).** The Introduction's titles are the remix titles: The Curator's Gambit (4), The House on Gryphon Hill (5), The Sorrow of Dargaard Keep (6), The Spire of Secrets (11). The outline's The Ruined Colossus, Death House, Night of Blue Fire and Eve of Ruin are the source adventure's own chapter names, tagged "(Remixed to ...)". The outline `.txt` is left as is.
- **Secrets trimmed to the party.** The Players' Guide secrets page, DM 06 and DM 07 were trimmed to the party's three chosen character secrets (1 The Survivor's Debt, 3 The Infernal Contract, 4 The Forbidden Text). The d12 rows 2 and 5 to 12 were removed and are restorable from git history. Unspent character secrets count toward the Chapter 11 table silently (see DM 14).
- **NPC profiles and entries cover Chapters 1 to 11 and the Sigil cast** (122 entries in `campaign/setting/npcs/`, Fernitha (128) added in session 12, Brother Corvel and Kevetta Dolindar included, voices in `character-voices/voices/`). Sofya Kovachi (Chapter 5, file 49) waits for the profile her player is writing. The Wild Cards wait for the profiles the user will send. The entries are numbered in chapter order, with 49 held for Sofya and 56 to 60 for the Wild Cards, so handoffs before session 9 use older numbers.
- **Sigil gazetteer** (`campaign/Sigil_Gazetteer__The_City_of_Doors.txt`) and `drafts/sigil-side-quests.md` were reconciled with the thirteen Sigil NPC entries in session 5 (canon wards, Planescape factions, the rakshasa Shemeshka, the tiefling Ruskin, Factol Faith). The Sigil page was rewritten to match. The gazetteer still carries a few em-dashes inside sentences the reconciliation did not rewrite.
- **Drafts in `drafts/`** are old-format, unchecked chapters. Known overlaps and open items:
  - Chapter 3's Sigil section (Torvin Shadowmantle accuses Tivvum of a forged wand, forger Mirelle in Sootfall Alley) duplicates the gazetteer's Tivvum hook "The Authenticated Fake". Resolved: the gazetteer hook is cut (user ruling, session 10).
  - `sigil-side-quests.md` expands the gazetteer's other hooks. It assumes the Cobalt Soul and Alustriel as faction hand-offs.
  - The *Chime of Exile* (Kas's banishment device) is in the Chapter 2 draft and in the published adventure's Chapter 2, where Kas, posing as Mordenkainen, retrieves it from one of the sanctum's cabinets. In the source it is Alustriel's property and can send Vecna back to Oerth. User ruling (session 5): it stays in Chapter 2, and it fails on Vecna in Chapter 11 (see the facts sheet). Kas's NPC entry states both facts.
- **Viewer scope (decided).** The viewer shows only finished campaign content, the guides and setting journals. Planning documents (the chapter outline and NPC profiles) stay out of it. They are `.txt`, which the viewer ignores. If one is ever converted to `.md` under `campaign/`, it would start appearing, so keep planning documents out of `campaign/` or as `.txt`. One exception, by the user's request (session 6): the viewer also shows `drafts/chapter-4-structure.md`, `drafts/chapter-5-structure.md` and `drafts/chapter-6-structure.md` as pages in a "Planning" section, titled "Chapter 4 structure (planning draft)", "Chapter 5 structure (planning draft)" and "Chapter 6 structure (planning draft)", added by `EXTRA_PAGES` in `scripts/build-viewer.py` without copying the file into `campaign/`. In session 10 the user also asked for `drafts/chapter-1-structure.md`. `EXTRA_PAGES` is the full list. The repository is public, so that Pages page is public too.

---

## Skills

All skill files live in `.claude/skills/`. Load a skill before doing its task; never work from memory for these. They were imported from the Waterdeep campaign and have been converted to Vecna. The conventions carried over from Waterdeep (zero-prep, dense boxed text, the profanity policy in `character-voices`, the superset rule) are confirmed Vecna rules; see Standing Rules. Campaign facts live in `.claude/skills/vecna-voice/references/vecna-facts.md`.

| Skill | Use for |
|---|---|
| `adventure-reloaded` | Ember-style modular format: chapter journals (one level per chapter), event pages, keyed rooms, NPC pages, callouts. Load first for any campaign content task. |
| `dnd-adventure-text` | Adventure prose: encounter areas, read-aloud, checks, traps, treasure. |
| `ttrpg-sourcebook-style` | Lore, factions, locations and NPC prose. |
| `vecna-voice`, `vecna-adventure-style`, `vecna-setting-style` | The writing voice: the plain Ember narrator plus the Vecna tone layer. `vecna-voice` has a `voicecheck.py` checker (baseline still Ember's, provisional) and the facts sheet. |
| `character-voices` | NPC speech profiles. Approved voices for Chapters 1 to 11 and the Sigil cast are in `voices/`; later chapters are drafted chapter by chapter with the user's approval. Never improvise one. |
| `foundry-journal` | Foundry callout markup and the `md2html.py` and `assemble.py` conversion scripts. |
| `boss-design` | Any named villain, general, lieutenant or multi-phase fight. Always use over `dnd-monster-designer`. |
| `dnd-monster-designer`, `dnd-monster-converter` | Standard 2024 stat blocks. |
| `dnd-adventure-converter` | 2014 to 2024 conversion. |
| `cr2-encounter-builder` | All encounter balancing (CR 2.0). Never the DMG XP system. |
| `humanize-prose`, `deslop-text` | Prose polish passes. |
| `update-campaign-viewer` | Rebuilding the viewer with `python3 scripts/build-viewer.py`; optional Artifact publish. See the viewer section. |
| `pdf` | Reading and extracting text and tables from PDFs (`pypdf`, `pdfplumber`, `pdftotext`, OCR), including the module in `sources/`. Anthropic's `pdf` skill, Apache 2.0. |
| `find-skills` | Searching for and installing skills with `npx skills`. Read a skill's files before installing it; the CLI's security audit is sometimes skipped. |

## Agents

Defined in `.claude/agents/`: `source-researcher`, `consistency-checker`, `encounter-builder`, `prose-drafter`, `prose-polisher`, `journal-converter`, `rules-lookup`. They have been retargeted to this repo: the source adventure, the chapter layout and the Vecna rules. `source-researcher` and `consistency-checker` return exact quotes with file and line; reject reports that only paraphrase. `journal-converter` runs only when you ask for a conversion.

**Skills are loaded, not requested** (user ruling, session 12, after briefs that told agents to skip their reading). Each writing, checking, encounter and conversion agent names its required skills in the `skills:` field of its file, so they should be in its context in full before it starts. That can fail without a word (it did in session 12), so every brief also lists them, with an order to read any that isn't there. A brief adds to them and never tells an agent to skip one. Write every brief with `python3 -I scripts/writing/brief.py write` or `check`, which fills in the voices, the facts, the standing rules and the Eight Habits, and then add what is to be written. An agent's report ends with one line for each skill, and a report without those lines goes back. The agents' own `model:` lines now apply, because the stale sonnet-4-6 pin in `.claude/settings.json` was removed.

---

## Campaign Viewer

`scripts/build-viewer.py` reads every `.md` file under `campaign/` (skipping `campaign/structure/`), converts callouts to Foundry-style HTML with `foundry-journal/scripts/md2html.py`, and writes `docs/index.html` from the template in `.claude/skills/update-campaign-viewer/references/viewer-template.html`. Styling is `docs/ember.css` plus `docs/assets/`, which is still the Ember look. **The CSS is to be changed later to fit this campaign.** The build also adds `drafts/chapter-4-structure.md`, `drafts/chapter-5-structure.md` and `drafts/chapter-6-structure.md` as "Planning" pages (user's request, sessions 6 and 7; the list is `EXTRA_PAGES` in the script, and the deploy workflow's paths filter includes all three files). The repository is public, so the published Pages site, planning page included, is public too.

`.github/workflows/deploy-pages.yml` rebuilds the viewer and deploys `docs/` to GitHub Pages on every push to `main`, `master` or the default branch `claude/new-session-vrhhwr` that touches `campaign/**`, `docs/**`, the template or the build script. `docs/index.html` is generated and gitignored. Never hand-edit it. GitHub Pages must be set to the "GitHub Actions" source in the repository settings before the first deploy works.

---

## Standing Rules (provisional)

- **No fabrication.** Facts about the adventure come from the files in this repo or from material the user supplies. Say when something is not in the files.
- **Ask before resolving conflicts.** Where files disagree (see Known Gaps), present the options and a recommendation instead of choosing.
- **Boss and encounter work** goes through `boss-design` and `cr2-encounter-builder`. Bruising for normal fights, Bloody for generals, harder for Kas and Vecna. Generals have 2 phases, Kas 3, Vecna 5 (user ruling, session 10). Load `boss-design`, `dnd-monster-designer` and `dnd-monster-converter` before designing any boss, the concept in a plan included (user ruling).
- **Stat blocks follow the 2024 format and wording** of `dnd-monster-designer` and `dnd-monster-converter` (user ruling, session 12). Tactics go in their own box, never in the stat block. Where a tactic can be a rule, write the rule into the block, so that the block shows how the monster fights.
- **Never assume a player's action** (user ruling, session 10). No page says what a player character thinks, feels, asks or does. Write possible actions as "if", with a result for doing nothing.
- **Characters look like their official art** (user ruling). Read `drafts/plans/character-art.md` before describing anyone. The images themselves stay out of the repository.
- **Treasure and Kas's tells** follow `drafts/treasure-plan.md` and `drafts/kas-timeline.md`. Read both before writing any chapter or Interlude.
- **Chapters are written in order from Chapter 1,** with each Interlude between the chapters it separates (user ruling, session 10).
- **Plan before drafting.** Agree an outline for a chapter or section before writing its prose.
- **Wait to be asked.** Finish the current task, then stop. Do not start the next chapter or section unprompted.
- **Lore source order and the wiki.** Campaign files and the whole-campaign reference first, then `sources/adventure-veor.json`, then published canon: the Fandom wikis through a research bundle (`scripts/research/bundle.py`), Mistipedia (the Fraternity of Shadows Ravenloft wiki, `scripts/research/mistipedia.py`, the better source for Ravenloft and Domains of Dread lore) and `rules-lookup` for 5etools, which holds the setting books in full. **Remember them for each chapter (user, session 12):** *Forgotten Realms: Adventures in Faerûn* and *Heroes of Faerûn* (FRAiF, FRHoF) and the *Sword Coast Adventurer's Guide* for Chapters 1 and 2, *Explorer's Guide to Wildemount*, *Call of the Netherdeep* and *Tal'Dorei Campaign Setting Reborn* (EGW, CRCotN, and the last in the 5etools homebrew collection) for Chapter 4, *Van Richten's Guide to Ravenloft* and *Ravenloft: The Horrors Within* (VRGR, RHW) for Chapter 5, *Shadow of the Dragon Queen* (DSotDQ) for Chapter 6, Greyhawk in the 2024 *Dungeon Master's Guide* (XDMG) for Chapter 7, and *Sigil and the Outlands* (SatO) for Sigil. The wikis are CC BY-SA and mix every edition, so they are research only: never paste it, and give the edition or book with each fact. Anything no source backs goes on a "needs your input" list.
- **No process talk in campaign pages.** A campaign page never mentions how it was made: no sources, wikis, references, rulings, drafts, "this page", "the remix", "canon over", "left unnamed" or "may change when the chapter is rewritten". Where a difference matters to the DM, state it as a fact about the setting ("Exandria tells Vecna's history differently from the History of the Multiverse"). Sourcing, rulings and conflicts go in the reply or the facts sheet.
- **Terminology: DM, never GM.** Exempt: the `gamemaster` block type, legacy `[GM]` zone tokens, and quotations from the SRD or the source.
- **Delegate.** Do not do the work in the main session; use the specialised agents in `.claude/agents/` (source-researcher, journal-converter, prose-drafter, prose-polisher, consistency-checker, encounter-builder, rules-lookup).
- **Zero-prep.** Outcomes, positions and rewards are decided in the text, never left to a DM-side die roll or a "the DM decides" placeholder. Player-facing character-creation tables may keep their dice.
- **Dense boxed text.** Give every beat the players experience its own `[!readaloud]` block, and write NPC speech out verbatim.
- **Superset rule.** Everything in a Players' Guide page appears in its DM counterpart. Secrets exist only in the DM version.
- **Every document is DM-only except the Players' Guide** (user ruling, session 5: *"the documents are for the DM only except for the players guide"*). Pages outside the Players' Guide may state secrets plainly. New NPC entries do not hide Kas or Devo'ssa behind callouts, carry no player-safe Overview and describe no cover-only persona. Existing setting pages keep their callouts unless the user asks for a change.
- **NPC roster rule** (user ruling, session 5). An NPC gets a profile and an entry only if they have a speaking role. A named character with no lines gets neither. A character a player plays (Eleos) is not an NPC.
- **Dialogue can sound like AI too** (user ruling). Every NPC line gets the check in `vecna-voice` section 5, "Speech that sounds written", and `speechcheck.py`. No prose pass skips the quotation marks. No character is exempt. The register is *Game of Thrones* and the D&D movie, not *The Lord of the Rings*: plain and blunt, with class and swearing in it, a little anachronism allowed, no novel-voice portent.
- **Voices are guidance, never a source of lines** (user ruling: *"no line taken from voices verbatim. Those are examples, not the actual lines of speech. It's guidance."*). Every line on a page is written new for that scene. This covers voice files, voices drafts and the Voice section of NPC entries, "Fixed lines" included. A habit, such as a pet name or an oath, can still turn up. The ruling covers the whole campaign, including lines quoted in the Kas timeline (session 12: *"example dialogues in voices are just that. examples. don't feel the need to quote them exactly"*). Pages already finished in Chapters 1 and 1.5 stay as they are. Run `python3 -I scripts/writing/voice_lines.py <pages>` on every new page. Examples in new voice work come from moments that don't happen in the chapter, so there's nothing to copy.
- **Scenes happen in events, fights happen in locations** (user ruling, session 12). An event page holds every scene: who is met, what is said, what the party can do about it, and the outcomes. A location page holds the room itself: layout, description, checks, treasure, what **Cover** changes, and the fight with its boxes. Each points to the other. **Scenes in different locations that aren't immediately related go in different events** (user, session 12), so a large location has one event for the place itself and one for each scene. Chapter 1's finished pages stay as they are.
- **One moment with two outcomes is two events** (user ruling, session 12, from Ember's arrival at Helkas: *"When one event is the same event but two different outcomes, they are separated"*). The event before marks the outcome and names the next event for each one. Each version is a complete event, and a later event brings them back together. Small differences, such as another line in the same conversation, stay in one event. The full rule is in `adventure-reloaded`.
- **The Eight Habits** (user, session 12, from a full reading of Ember's Chapter 1): some characters already know, a way on when the players are stuck, pointers to the scene, the location's overview first, rooms that change with outcomes, a way to end every fight, what a choice closes, and a summary before each conversation. They are in `adventure-reloaded`, and every new event and room carries them.
- **Tag every line of dialogue** (user ruling, session 12). When more than one person speaks in a box, each line comes with a few words of narration that say who is talking ("the bald man interjects"). Never give a list of speakers in order.
- **An argument is about something that matters** (user ruling, session 12, on a rejected version: *"I liked the back and forth, that wasn't the issue. what they were talking about felt forced, and how they were talking. it felt like a cartoon argument about nothing"*). Fast exchanges between NPCs are welcome. Each person has a real case, wants something from the others, and talks like an angry adult. No bickering about habits, meals or belongings, and no lines written to be enjoyed.
- **The main session never writes dialogue** (user ruling: *"From now on, you don't write dialogue yourself. Let the agents do it."*). An agent writes every spoken line. Its brief gives the situation, the facts and what each person wants, and never a line or a sample line. The same goes for fixing a line that a check has flagged: it goes back to an agent.
- **Never get a check to pass by adding an exception** (user ruling). No skip list for a reader, no filter, no looser threshold, no "weighed and kept" list, unless everything it would hide has been checked first and the user has agreed to it. Only the user's own rulings are protected lines. A reader's finding about dialogue is fixed or shown to the user, never overruled.
- **Never make up a name** (user ruling, session 12: *"Pell is an overused AI name"*). Every new name of a person is drawn from D&D's published name lists with `python3 -I scripts/writing/names.py <species or culture>`, which leaves out names that the campaign already uses. Pick one that suits the character and say where it came from. The tables cover the peoples of Faerûn, Eberron and Theros, most playable species and the 2024 *Dungeon Master's Guide*. For a region whose books have no lists, `--people wildemount`, `netherdeep`, `taldorei`, `faerun`, `ravenloft`, `dragonlance`, `sigil` or `greyhawk` shows who lives there, for the sound of it. Never take a published person's whole name. The user can also paste a list from fantasynamegenerators.com, which refuses automated visitors. A brief gives every new person's name, so that no agent invents one.
- **Profanity.** Characters swear as they would in life, inside quotation marks; the narrator does not. A line or veil agreed at Session 0 overrides this for that table.
- **Start every session from the latest handoff only.** Read the most recent `session N handoff.md` (the highest N) and none of the earlier ones.
- **Always read the DM Guide first** (user ruling), along with this file and the latest handoff: every page in `campaign/guides/dm-guide/`, before planning, asking questions or writing.
- **Output:** campaign documents are `.md` source files. Convert `.txt` sources to `.md` only when asked.

## Git

- Develop on the branch the session names. Commit with a message that says why the change was made.
- Open a pull request into the default branch every time an agent finishes working, whatever it produced: a first draft, a polish pass, a consistency fix (user ruling). Commit and push the agent's finished files, open the PR, then merge it. Do not batch several agents into one PR. No need to wait to be asked. A hook asks about it (user request, session 12): `.claude/hooks/merge_check.py` notes which files each agent wrote, refuses to start another agent while any of them isn't merged, and asks again at the end of a turn.
- **The order for every page** (user ruling, session 12): the writer agent, then a PR and merge, then the prose checker agent (`prose-polisher`), then a PR and merge. The checker applies its own fixes, dialogue included. It fixes real faults and leaves what works alone. The page goes to the user for approval after the second merge.
- Every pull request Claude opens is merged by Claude straight away (merge commit, into the default branch). The user authorized this. It covers only PRs Claude opened, never anyone else's.
- Do not commit generated output (`docs/index.html`).

## Repository Visibility

- **The repository is public while the campaign is being written** (user ruling, session 6), because the GitHub Pages viewer needs it. The user will set it to private again once the writing is done.
- **Everything tracked is publicly readable meanwhile,** including `sources/` (the published adventure JSON, the Gryphon Hill module PDF, `campaign-bible.md` with its Kas spoilers, the players' stories). The user knows this and chose it.
- **Add nothing to `sources/` or anywhere else unless the user has said it may go on a public repository.** For anything new that is private, third-party or a spoiler, ask first, or keep it local and out of git (the scratchpad, or `.git/info/exclude`).
- **Making the repository private later does not recall copies.** Anything pushed while it was public can already be cloned, forked or cached, and it stays in git history. Treat private files as exposed from the first push.
- **Reminder for the end of the writing:** set the repository to private, then check that GitHub Pages and the deploy workflow still behave as wanted, since a private repository's Pages site needs a plan that supports it.
