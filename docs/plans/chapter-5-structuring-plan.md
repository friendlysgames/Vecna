# Plan: Chapter 5 structuring document ("The House on Gryphon Hill")

## Context

Chapter 5 is due for a full rewrite, and the Chapter 4 to 6 NPC entries were skipped for that reason (session 5 handoff). The user wants to write NPC entries for this chapter, but entries depend on who speaks, and that depends on how the chapter is structured. So the next step is a **structuring document**: a blueprint of the chapter exactly as it will be built, plus a speaking-roles ledger. It is not chapter text: no read-aloud, no stat blocks, no DCs.

**The blueprint follows the structure skills** (`adventure-reloaded`, `vecna-adventure-style`, `dnd-adventure-text`, `foundry-journal`, read this session). The final chapter is one Foundry chapter journal, `campaign/chapters/05-the-house-on-gryphon-hill/`, with `overview.md`, `flowchart.md`, flat `ev-NN-slug.md` event pages and `design-notes.md`, plus separate location journals under `campaign/locations/<slug>/` (an `area-overview.md` and one keyed-room file per area). The structuring document is therefore organised as **one spec per future file**, so the later write-up is a fill-in, not a restructure.

Inputs read: the user's draft ("Chapter 5: Old Shadows Surface", 18.4K words, `sources/whole-campaign-reference.json` pages[6]), the outline section (`campaign/Chapter_by_chapter_remix_1.txt` lines 22 to 27), the Gryphon Hill module PDF (text extracted in the scratchpad), `places/05-mordent-and-gryphon-hill.md`, the facts-sheet rulings, `sources/campaign-bible.md`, DM guide 10, 14 and 18, and the structure skills above.

CLAUDE.md rules that shape the method: **Delegate** (the main session does not do the work; the agents do), **plan before drafting**, **wait to be asked** (stop after this deliverable), DM-only documents, "DM" never "GM", no em-dashes, one PR per agent merged straight away. The user pointed out that the first pass read the sources in the main session; research and drafting are delegated from here.

## Decisions already made by the user

| Topic | Decision |
|---|---|
| Source draft | "Old Shadows Surface" plus the outline |
| Spine | The draft as written: four parts, sandbox, no clock, fixed outcomes. The module supplies lore and cast only. No hypnosis scene, card-draw conversions or random guises |
| Plan and ending | Creature wants to erase Vasili and wear his life. Vasili sacrifices himself in the Apparatus and the Soul-Echo is destroyed |
| Party | Daelilah central, Morana light (Escher thread), Anya and Rudolph short hooks. Ritsi's arc is dropped (stale PC) |
| Lieutenant | Lord Godefroy's haunt fills the gap left by Azalin, who is not in Mordent in Chapter 5 |
| Wild Cards | The Barovia reunion stays. The user will supply their profiles; entries come later |
| Roster | Not decided. The ledger lists everyone by scene and marks speakers; the user decides who gets an entry |
| Location | `drafts/chapter-5-structure.md` (outside `campaign/`, so the viewer skips it) |

## Assumed unless the user vetoes (marked "assumed" in the document)

1. **Dates.** Diary uses relative dates, not Barovian year numbers; the split was about a year before the chapter; Azalin's test and escape come after Strahd's, off-page.
2. **Sofya's Darklord line** points at Lord Wilfred Godefroy and the two prisoners (the draft's "fractured, broken Darklord" contradicts the ruling).
3. **Godefroy** wants his wife and son laid to rest; the Creature holds them over him; the party can turn him by freeing Penelope and Lady Godefroy. He speaks.
4. **Arlie Esterbridge** stays as a deceptive-spawn scene (the draft's own creation); entry decision left to the ledger.
5. **Vasili's rooms:** rented the smithy room before the split, moved to Heather House after.
6. **Link texts and Vecna's writing register** for Chapter 5 are marked as empty slots, not written.

## Method (all work delegated)

**Step 0, preparation (read-only, main session).** Export `SCRATCH` (`bundle.py` writes to `/tmp` otherwise). Module text is extracted at `<scratchpad>/gryphon-hill.txt` (`pdftotext` without `-layout`); draft text at `<scratchpad>/ch5/old-shadows-surface.txt`. Both are regenerable and never committed.

**Step 1, two `source-researcher` runs in parallel** (exact quotes with file and line; reject paraphrase):
- **A. Module facts.** Cast, the six items (Apparatus, Rod, Ring, Soul Searcher, diary, missing entry), the finale conditions, the Epilogue. Each fact marked "module only", "also in the draft" or "contradicts the draft".
- **B. Draft and campaign ledger.** Every beat and speaking character in the draft with line numbers; the draft's NPC claims against the facts sheet, DM 10, DM 14 and 15 (how a chapter hands out secrets), DM 18, place 05, the stale profiles section, `voices/README.md`; alignments, ancestry and pronouns for every ledger NPC (alignment follows the 5etools stat block per the session 5 ruling; where nothing is written, mark "ask").
- Optionally verify quotes with `scripts/research/check_quotes.py` against a `bundle.py` bundle on "Mordent / Strahd / Weathermay". Notes stay in the scratchpad.

**Step 2, `prose-drafter`** writes `drafts/chapter-5-structure.md`. Brief: planning document, DM-only, plain markdown with tables; load `adventure-reloaded` first, then `vecna-adventure-style`, `dnd-adventure-text` and `foundry-journal` for conventions; no read-aloud, stat blocks or DCs; no module quotes beyond a few words; never name the module; relative dates; "DM" not "GM"; no em-dashes.

**Step 3, `consistency-checker`** against the facts sheet, place 05, DM 10, 14 and 18, the bible and the outline.

**Step 4, fixes.** Clear fixes applied; anything needing a ruling goes on the open list.

**Step 5, git.** Commit on `claude/exciting-gates-hjx18p`; one PR per agent into `claude/new-session-vrhhwr` via `gh api` REST (porcelain `gh pr` is refused); merge immediately with a merge commit, retrying up to five times. Never commit `docs/index.html`, research notes or extracted texts. The repo is public, so cite the module only generically.

**Step 6, report.** Summary, the ledger, a list of everything invented (in the reply, never on a page), and the open items. Then stop. No NPC entries, profiles or voices.

## Contents of `drafts/chapter-5-structure.md` (one spec per future file)

0. **Header and status.** Planning document; target folders; page order for Foundry (overview, events in sequence, flowchart; `design-notes.md` is dropped at conversion).

1. **`overview.md` spec.** The `[!gamemaster]` block fields filled in as facts: Requirements (Chapter 4's Link beat points here), Level (14, party reaches 15), General or Threat (Creature Strahd, Soul Harvester; ally Alchemist Strahd), Vecna's Link (narrated as a sensation, no new rules), Power of Secrets (the secrets below). Plus DM backstory paragraph outline, Involved Characters list (bold names, one-line roles) and Dangers & Enemies roster. No player-safe Overview.

2. **Event list**, in order, each with: file name (`ev-NN-slug.md`), type (Social, Exploration or Combat), trigger, scene headings (H3 in-fiction names, never "Combat" or "Rewards"), the readaloud beats it needs (every beat the players experience gets one), the `[!social]` NPCs and the `[!qna]` topics each needs, exploration checks as "who does what to learn what" (gate stated, number left to drafting), hazards and combat, Event Outcomes created, Next Steps and branches, `## Overview` and `## Summary` (one-line placeholders), and any Link beat. Proposed events (final list set by the drafter):
   1. The Vision and the Briefing (Sigil: Alustriel, Tasha, Kas)
   2. Homecoming (Academy, Wild Cards, Hyalma sends the party to Sofya)
   3. Sofya and the Mists (the journey; Morana's thread)
   4. The Summons (Mordentshire, the Blackard, Weathermay guards)
   5. Heather House (Byron, Virginia, Vasili's entrance)
   6. The Alchemist's Confession (Daelilah's moment)
   7. Mordentshire Investigation (sandbox hub: docks and converted fisher, smithy and rented room, sanitarium and the Rod, burned church, bookseller)
   8. The House on Gryphon Hill (sandbox hub: the haunts, Godefroy, Penelope, Lady Godefroy, Arlie, the chapel and the bound Deva, laboratory, cells)
   9. The Gathering (Vasili reads the page, the Ring from Byron, the fisher test)
   10. The Serpent's Triumph (abduction and the note)
   11. The Weathermay Mausoleum (Creature's speech, phase one)
   12. The Soul-Echo (phase two, the sacrifice, the Blade of the Redeemed)
   13. The Price of Redemption (funeral, Sofya, Sigil debrief with Kas; Level Up and the Link's pull toward the next chapter)

3. **Event Outcomes registry.** Every named outcome (exact names), who marks it and when, and which later event reads it (for example the Ring secured, the fisher saved, Godefroy turned, Penelope freed, the Deva freed, the banshee appeased, Vasili spared or not). Names are written once and reused verbatim.

4. **Secrets registry.** The secrets the chapter highlights, the gate for each ("Any character who ..." with social, investigation or empathy, per DM 14), and the event that holds it. Proposed from the draft's "Secrets Learned" (soul-splitting, the Creature's plan, Vasili's redemption, the Apparatus); anything beyond what DM 14 and the facts sheet back is flagged as invented.

5. **Location journals.** One spec each, with area-overview fields (Levels & Elevation, Illumination, Terrain, Inhabitants, Enemies, named mechanics) and a keyed-room table with new area codes and file names (`[code]-[room-name].md`, not the module's numbering):
   - `mordentshire` (village sites)
   - `heather-house`
   - `house-on-gryphon-hill` (about 35 areas in the draft, grouped by floor and purpose)
   - `weathermay-mausoleum`
   Each area is marked: readaloud needed, NPC present, check, hazard or combat, secret, item.

6. **Items table.** Diary, missing page, Rod of Rastinon, Ring of Reversion, Apparatus, ruby brooch, Blade of the Redeemed: function, holder, location, how the party gets it, what it teaches.

7. **Speaking-roles ledger.** Character, scene and event, what they say or do, origin (draft, module, new), on the facts-sheet roster (Byron, Virginia, d'Honaire, Creature, Alchemist, Sofya), the `Name (Alignment, Ancestry, pronouns)` header fields where a file writes them ("ask" where not), status (roster, candidate, non-speaking, awaiting the user's profile). The user decides entries from this table.

8. **Encounter register.** Each fight or hazard: event, creatures by name, role, route (`cr2-encounter-builder`; `boss-design` for the Creature, the Soul-Echo and Godefroy; standard stat block otherwise). Numbers deferred. Notes that the draft's "Vampire stat block with modifications" is replaced by a boss-design build.

9. **Zero-prep fixes.** Every place the draft leaves an outcome to the DM ("DM's discretion" psychic echoes, gryphon statues animating for "stolen property determined by the DM", the Deva's alternatives, the 1d4-days banishment, and similar) with the proposed fixed result.

10. **Party threads and Link beats.** Daelilah (Sunsword, the Creature's taunts, Vasili), Morana (Escher), Anya and Rudolph hooks, Kas's impatience in the debrief, slots for Link texts left empty.

11. **`design-notes.md` plan.** Topics, each answering the skill's three questions (what was wrong, what replaced it, what it accomplishes), plus planted payoffs: the change from the published adventure's Death House, the split-soul premise, Ritsi removed, Azalin absent, Godefroy's promotion, the sacrifice. Written without naming any old module on the page.

12. **`flowchart.md` plan.** Text diagram of event order and branches.

13. **Open items** still unruled.

## Skills the agents must load

`adventure-reloaded` (first), `vecna-adventure-style`, `dnd-adventure-text`, `foundry-journal`, `vecna-voice`; `boss-design` and `cr2-encounter-builder` are only consulted for the encounter register's routing, not run.

## Critical files

- Create: `drafts/chapter-5-structure.md`
- Read, do not modify: `campaign/Chapter_by_chapter_remix_1.txt`, `sources/whole-campaign-reference.json`, `sources/ravenloft-ii-house-on-gryphon-hill.pdf`, `sources/campaign-bible.md`, `sources/SOURCE_GUIDE.md`, `campaign/setting/places/05-mordent-and-gryphon-hill.md`, `campaign/guides/dm-guide/10, 14, 15, 18`, `.claude/skills/vecna-voice/references/vecna-facts.md`, `.claude/skills/character-voices/voices/README.md`, `drafts/chapter-2-the-wizards-three.md` (existing draft format for reference)
- Reuse: agents in `.claude/agents/` (source-researcher, prose-drafter, consistency-checker); `scripts/research/bundle.py` and `check_quotes.py`; `python3 .claude/skills/vecna-voice/scripts/voicecheck.py <file>` for a voice pass

## Out of scope

NPC entries, profiles and voices; chapter text; Chapters 4 and 6; the three-army rewrite; creating `campaign/chapters/` or `campaign/locations/`; stat blocks; changes to CLAUDE.md or the facts sheet (rulings made here go in the reply and, if the user asks, onto the facts sheet afterwards).

## Verification

- Every beat in the draft's four parts and epilogue maps to an event, and every speaking character in the draft or in the module's cast used by it appears in the ledger (grep the draft for speakers and compare).
- Every future file named in the skills' layout (overview, flowchart, each event, each location overview and keyed room, design notes) has a spec section, and every Event Outcome that is read later is marked by an earlier event with the identical name.
- `consistency-checker` returns no unresolved findings, each quoted with file and line.
- Greps on the new file: no `GM`, no em-dashes, no "Ritsi", no "Tower Arcane", no module title, no `lich-god`, no Barovian year numbers, "Azalin" only as absent or as contrast, no DCs or stat numbers.
- The facts-sheet Chapter 5 roster (Byron, Virginia, d'Honaire, Creature, Alchemist, Sofya) is all in the ledger.
- `git status` clean after merge; PRs merged into `claude/new-session-vrhhwr`; the PDF and `docs/index.html` untouched in the diff; the viewer unaffected because the file sits outside `campaign/`.
