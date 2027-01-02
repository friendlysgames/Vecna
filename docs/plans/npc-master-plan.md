# Master Plan: NPC Entries for Chapters 4, 5 and 6

## Context

Chapters 1 to 3, 7 to 11 and Sigil have 93 NPC entries, each with a profile and an approved voice. Chapters 4 to 6 have none, because they were being rewritten. Their structure drafts are now done (`drafts/chapter-4-structure.md`, `chapter-5-structure.md`, `chapter-6-structure.md`), and section 7 of each lists who speaks.

This project turns those casts into 27 entries in the existing format. The entries are **a reference for you during play and for me during writing**. They say who someone is, what they want, know and hide, and how they sound. They do not retell scenes.

This is the master plan. Each chapter gets its own subplan, agreed in plan mode, before any of its entries are written.

## Your decisions

| Topic | Decision |
|---|---|
| Chapter 4 cast | Fifteen entries |
| Wild Cards | A separate batch later, once you send their profiles |
| Numbering | Renumber, so the list stays in chapter order |
| Approval | Voices only. Profiles and entries are written and merged, then you approve the voices |
| Order | Chapter 4, then 5, then 6 |
| Existing entries and setting pages | No content edits. Only the file numbers change |
| Depth | About 1,200 to 1,500 words for one-event ball guests, about 2,000 to 3,000 for everyone else |

## The cast and the new numbers

| Files | Chapter | Entries |
|---|---|---|
| 34 to 48 | 4 | **Full:** the Curator of Whispers (one entry, including its cover identity), J'mon Sa Ord, Ayira Maydak, Jamil A'alithiya, Matriarch Zuleika Dalmeer, Lord Idris Maran. **Shorter:** Merchant-Prince Orfel, Professor Quill-Ashan, Magistrate Danesh, Dame Revka Sul, Heir Dalen Mereth, Lady Teveq, Archivist Orsh, Master Fazil Sorun, Tamir Maydak |
| 49 to 55 | 5 | Sofya Kovachi, Lord Byron Weathermay, Lady Virginia Weathermay, Vasili von Holtz (the Alchemist Strahd), Docteur d'Honaire, Lord Wilfred Godefroy, the Creature Strahd (including the Soul-Echo) |
| 56 to 60 | 5 | Held empty for the five Wild Cards, so adding them needs no second renumbering |
| 61 to 65 | 6 | Lord Soth, Leedara, Caradoc, Lorry Wanwillow, Marantha |
| 66 to 125 | 7 to 11, Sigil | Today's 34 to 93, each moved up by 32 |

**No entry:** Eleos (a player character), and the one-scene speakers your earlier rulings keep in chapter text: Wersten Kern, the five souls, Lady Godefroy, Penelope, Arlie, the Mordentshire villagers and the Chapter 4 investigation contacts.

## Step 0: Setup (one PR, before the Chapter 4 batch)

1. **Renumber.** A one-off script runs `git mv` on files 34 to 93, then replaces those exact filenames in the three drafts, `CLAUDE.md`, the facts sheet and the skills. It matches full filenames only, because the Chapter 5 draft has room files such as `44-rooftop.md` that must not change. Number ranges in prose ("74 to 80") are fixed by hand. Old handoffs and old plans stay as history.
2. **Sort fix.** `.claude/skills/foundry-journal/scripts/md2html.py:394` sorts filenames as text, which would put 100 before 34. It gets a numeric sort. The viewer already sorts by number.
3. **Tool notes that are now false.** `.claude/agents/prose-drafter.md` and `.claude/skills/character-voices/SKILL.md` still say that no voices exist, so a drafting agent could ignore the approved ones. Both are corrected.
4. **Facts sheet.** Add the Chapter 4 rulings (still missing from it), the three final casts, and your ruling that entries are a reference.
5. Save this plan as `docs/plans/npc-master-plan.md`.

## The workflow for each chapter

1. **Research.** Agents gather every line about each NPC from the draft, setting pages, facts sheet and `sources/`, plus published canon for published characters (`scripts/research/bundle.py`, `mistipedia.py`). Alignments come from 5etools stat blocks, as you ruled in session 5.
2. **Subplan, in plan mode.** It gives a row for each NPC (role, wants, hides, tie to others, length), the full list of open questions at once, and what I propose to invent. You rule on it.
3. **Profiles.** The stale section of the NPC Profiles `.txt` is replaced in the seven-field format. The file has CRLF line endings, so it is edited with Python and `newline=''`.
4. **Entries.** `prose-drafter` agents write them to File Type 7 in `adventure-reloaded`, up to five at once, without a Voice section yet. `voicecheck.py`, `prose-polisher` and `consistency-checker` follow. Each agent's work gets its own PR, merged straight away.
5. **Voices.** I show you every voice, with sample lines and a note on how characters who share a scene differ. After you approve them, they go into `voices/ch04`, `ch05` or `ch06` and into each entry.
6. **Records.** Update the draft's section 7 and its settled open items, the facts sheet, the voices README and roster, and `CLAUDE.md`. Then stop until you ask for the next chapter.

**Rules for every entry:** secrets are stated plainly, the approved secret wording is kept exactly, and mechanics stay in the chapter. Pages carry no process talk and never name a source module. Every invention is listed for you in chat, not on the page. If a new entry would contradict an existing page, I bring it to you instead of editing that page.

## What each subplan has to settle

**Chapter 4**
- The Curator's cover name ("Sahir Dovan") and the host house (House Dalmeer and its Matriarch) are placeholders.
- Alignment, ancestry and pronouns are missing for Ayira and all eleven ball guests.
- The Curator must sound like the original of its Echo, whose voice is already approved.
- Does its death in Ank'Harel hold under the 2024 rakshasa rules? What charm does it use, and how does that end? `rules-lookup` checks both.
- Do its hands face backward?
- Tamir needs two voices, charmed and free.

**Chapter 5**
- The two Strahds need clearly different voices that still sound like one man divided.
- The Creature speaks of "the consort who loved him", while Escher's entry describes fascination and dread. We need wording that fits both.
- Your draft's inspirations are used, as you ruled. The old Byron, Virginia and d'Honaire profiles are not.
- Sofya's link to the Wild Cards is kept to what is ruled, so your later profiles are not boxed in.
- The Mordent page still gives Heather House a laboratory that you ruled out. The entries follow your ruling and the page stays as it is.

**Chapter 6**
- Is Leedara a ghost or a banshee? The keep has three banshees without her, so I recommend a ghost.
- Does Soth keep his mace and mail when he reforms?
- Does "years later" in Marantha's secret fit the dates?
- Who made Soth doubt Isolde? The setting page says Caradoc, and the draft says the elf maidens.
- Only Eleos is remembered by Soth, Leedara and Caradoc.

## Files changed

- **New:** 27 files in `campaign/setting/npcs/`, three voice docs, and the plans in `docs/plans/`.
- **Edited:** the NPC Profiles `.txt` (Chapters 4 to 6 only), `vecna-facts.md`, `CLAUDE.md`, `character-voices/SKILL.md` and its `voices/README.md`, `adventure-reloaded/SKILL.md` (numbering note), `prose-drafter.md`, `md2html.py`, and the three drafts (references, section 7, settled items).

## Verification

- **After Step 0:** 93 entries still exist and `git diff -M` shows renames with no content change. A search finds no old filename outside handoffs and old plans. `python3 scripts/build-viewer.py` runs, and a browser check shows the list in the right order.
- **After each batch:** the entry count matches the subplan and every File Type 7 section is present. `voicecheck.py` reports no tells. Searches find no em-dashes, "GM" or process talk. `consistency-checker` compares the entries with the draft, facts sheet, setting pages and related entries. The profiles file still has CRLF on every line, and the viewer builds.
- **At the end:** 120 entries, with 56 to 60 held for the Wild Cards.

## Next step

On approval I run Step 0, then start the Chapter 4 research and bring you the Chapter 4 subplan with its questions. No entries are written before you approve that subplan.
