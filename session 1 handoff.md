# Session 1 Handoff
**Date:** 2026-12-02
**Status:** Ready to continue

---

## What Was Done

The user is feeding in their earlier-written campaign documents one batch at a time. This session filed the Sigil gazetteer (`campaign/`, `.txt`) and four old-format drafts (chapters 1 to 3 and the six Sigil side quests) under a new `drafts/` folder, then recorded open questions in `CLAUDE.md`. Nothing was rewritten or converted. The user said more documents are coming and that the old format "will change in a different session".

---

## Changes Made

### Files Modified
| File | What changed |
|------|-------------|
| `CLAUDE.md` | Added workspace rows for the gazetteer and `drafts/`. Replaced the stale "no `sources/` folder" line with a pointer to `sources/SOURCE_GUIDE.md`. Added Known Gaps notes for the gazetteer and the drafts. Removed two notes the user corrected. |

### Files Created
| File | Purpose |
|------|---------|
| `campaign/Sigil_Gazetteer__The_City_of_Doors.txt` | Sigil gazetteer draft (six wards, seven key locations with NPC profiles and hooks, three faction HQs, A'kin, Fall-from-Grace, d12 encounters). Foundry-style HTML. Copied byte for byte. |
| `drafts/chapter-1-return-from-neverdeath-graveyard.md` | Chapter 1 draft (887 lines). Copied byte for byte. |
| `drafts/chapter-2-the-wizards-three.md` | Chapter 2 draft (1,228 lines). Copied byte for byte. |
| `drafts/chapter-3-the-lambent-zeniths-last-voyage.md` | Chapter 3 draft (221 lines, dense HTML). Copied byte for byte. |
| `drafts/sigil-side-quests.md` | Six Sigil side quests for levels 11 to 14. Copied byte for byte. |
| `session 1 handoff.md` | This file. |

### Files Deleted
None.

---

## Key Decisions

### Gazetteer goes in `campaign/` as `.txt`
**Decision:** `campaign/Sigil_Gazetteer__The_City_of_Doors.txt`, unconverted.
**Reasoning:** It is a planning draft in HTML. `.txt` matches the outline and NPC profiles, and `scripts/build-viewer.py` only reads `.md`, so the viewer ignores it.

### Chapter drafts go in `drafts/`, outside `campaign/`
**Decision:** New top-level `drafts/` for the four `.md` files.
**Reasoning:** `build-viewer.py` renders every `.md` under `campaign/` (skipping only `campaign/structure/`), and `CLAUDE.md` says the viewer shows only finished content. These are old-format drafts with Obsidian-style callouts and raw HTML.
> "It's in a standard adventure format, which we'll change in a different session." — User, this session

### Commit and push each batch
**Decision:** Each batch was committed and pushed to `claude/add-docs-pclpqt`. No pull request.
**Reasoning:** The session's branch rule and the `CLAUDE.md` Git rule (no PR unless asked).

---

## Rules and Instructions

- **Read the remix guide and introduction before commenting on consistency.** The user rebuked a note made after only grepping them. Read `campaign/Chapter_by_chapter_remix_1.txt` and the relevant parts of `campaign/1._Introduction.md` first.
- **The rod is scrapped.** The campaign is the General Hunt. Do not point out the original's Rod of Seven Parts as a discovery. The source guide already covers it.
- **Shemeshka's reward is information about a general, not its location.** Vecna's Link supplies locations. *(User: "Information about someone and their location is different.")* The draft wording does say "location of one of his generals". Tighten it during conversion if the user wants.
- **Factions are not a concern.** *(User: "Factions are irrelevant to the plot. We'll fix the rest later.")* Do not raise the Planescape faction mismatch again unless asked.
- **Wait to be asked.** Per `CLAUDE.md`, do not start converting or drafting unprompted. Plan an outline before drafting prose.
- **2024 D&D 5e only.** `CLAUDE.md` standing rule.
- **Do not commit `docs/index.html`.** It is generated.

---

## Problems Solved

- **Stale `CLAUDE.md` line:** it said no `sources/` folder existed, but `sources/` and `SOURCE_GUIDE.md` were already committed (`c8e76d2`). Line now points to the guide.
- **Wrong flag on "Magic in the Sanctum":** I first said it existed only in the original adventure. `drafts/chapter-2-the-wizards-three.md:141` has the same rules under "Magic in Sigil". The gazetteer cites the old name.

---

## Outstanding Work

- [ ] Receive and file the remaining documents (the user said more are coming). The same `drafts/` pattern applies to old-format chapters. Chapters 4 to 11 and the Chapter 9 NPC profiles are not in the repo yet.
- [ ] Convert the drafts to Ember format in a separate session (the user's stated plan). Load `adventure-reloaded` first and agree an outline per chapter.
- [ ] Reconcile the "Magic in the Sanctum" (gazetteer) vs "Magic in Sigil" (Chapter 2 draft) name.
- [ ] Merge or drop the duplicate Tivvum plot. Chapter 3's Sigil section (Torvin Shadowmantle, forger Mirelle) overlaps the gazetteer's "The Authenticated Fake".
- [ ] Decide whether the Chapter 11 "Sigil Penumbra" reuses the gazetteer's wards.
- [ ] Confirm whether the *Chime of Exile* (Chapter 2 draft only) is canon. It is not in the outline or introduction.
- [ ] Resolve the existing chapter-title mismatches for Chapters 4, 6 and 11 (outline vs introduction). Ask the user first.
- [ ] Check stat block names and DCs in the side quests against 2024 rules. The Ultroloth is cited from *Monsters of the Multiverse*, which conflicts with the 2024-only rule. Use `rules-lookup`.
- [ ] Chirper's Morale line in the gazetteer has `*Ring of Invisibility*` in markdown asterisks inside HTML.

---

## Warnings and Caveats

- **The chapter drafts were not read in full.** Only headings and a few cross-checks were done. Chapters 1 to 3 may contain conflicts with the outline that have not been found.
- **`sources/adventure-veor.json` is a private copy of a published adventure.** `SOURCE_GUIDE.md` says the repo must stay private while it is there. Do not quote it at length or publish it.
- **The skills, agents and NPC voice files were imported from the Waterdeep campaign** and still name Waterdeep content. Treat them as placeholders.
- **The viewer CSS is still the Ember look.** `docs/index.html` is generated by CI, so never hand-edit it.

---

## Where to Start Next Session

Read `CLAUDE.md` (especially Known Gaps and the Standing Rules), then `campaign/Chapter_by_chapter_remix_1.txt`. If the user sends more documents, file them the same way: planning `.txt` in `campaign/`, old-format `.md` in `drafts/`. If they ask for the Ember conversion, load `adventure-reloaded` and propose an outline for one chapter before writing anything. Branch: `claude/add-docs-pclpqt`.
