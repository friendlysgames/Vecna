# Session 10 Handoff
**Date:** 2026-12-26
**Status:** Ready to continue. Chapters 1 and 1.5 are finished. Chapter 2 is planned and approved, and its blueprint is half written.

`CLAUDE.md` calls the later part of this session "session 11". There was only one session after session 9, and this is its handoff.

---

## What Was Done

The session wrote the campaign's first finished chapter: Chapter 1, *Return from Neverdeath Graveyard*, and Chapter 1.5, *The Light We Carried*, 51 pages in all. It also fixed the treasure and Kas's clues for the whole campaign, and changed the rules for how text and dialogue are written. Chapter 2 is planned and approved. Its boss, voices and half its blueprint exist as drafts, and none of its pages are written.

---

## Changes Made

Everything is merged into the default branch, `claude/new-session-vrhhwr`. There is no branch called `main`.

### Files Created
| File | Purpose |
|------|---------|
| `campaign/chapters/01-return-from-neverdeath-graveyard/` | Chapter 1: overview, ten events, flowchart, design notes |
| `campaign/locations/neverdeath-catacombs/`, `dolindar-tomb/` | Its rooms, C1 to C26 and B1 to B6 |
| `campaign/interludes/01-the-light-we-carried/` | Chapter 1.5 |
| `campaign/setting/npcs/126-brother-corvel.md`, `127-kevetta-dolindar.md` | New entries |
| `drafts/treasure-plan.md`, `drafts/kas-timeline.md` | Treasure for levels 10 to 20, and Kas's clues for Chapters 2 to 9 |
| `drafts/chapter-1-structure.md`, `drafts/kevetta-boss.md` | Chapter 1's blueprint and boss |
| **`drafts/plans/chapter-2-plan.md`** | **The approved plan for Chapter 2 (PR 410). Read this first** |
| `drafts/plans/chapter-2-design.md` | The detailed design behind it, event by event and room by room |
| `drafts/plans/chapter-2-layout.md` | Both printed maps in words: every room, size and door |
| `drafts/chapter-2-structure.md` | The blueprint. Sections 0 to 2 of 13, all seven events included |
| `drafts/ker-arach-boss.md`, `drafts/plans/chapter-2-fight-review.md` | The boss draft, and what's wrong with it |
| `drafts/chapter-2-voices.md` | New lines for eight characters |
| `scripts/writing/` | The checks used on Chapter 1, and Ker-arach's fight simulation |
| `.claude/skills/vecna-voice/scripts/speechcheck.py` | Dialogue checker |

### Files Modified
| File | What changed |
|------|-------------|
| `.claude/skills/vecna-voice/references/vecna-facts.md` | Every ruling, in sections for the Interludes and treasure, Chapter 1 and Chapter 2 |
| `.claude/skills/vecna-voice/SKILL.md` and the other writing skills and agents | The dialogue rules |
| `campaign/setting/npcs/01` to `10` and their voices | Matched to the finished Chapter 1 |
| `CLAUDE.md`, `scripts/build-viewer.py`, `.github/workflows/deploy-pages.yml` | New rules, new files, new Planning pages |

---

## Key Decisions

### Chapter 2
**Decision:** The full list is in the plan and in the facts sheet's Chapter 2 section. In short: Web's Edge is a caper, Ker-arach has two phases, the mining camp is settled inside Web's Edge, Raina's secret points at Kas, Alustriel's loans come from a fixed shelf, and Sigil opens in Chapter 3.
> On Ylellith: "she's likely dead by now. if not, she flees" — User

### The hook of Chapter 2
**Decision:** Silk threads hum when anyone in Web's Edge lies, but can't hear the party. The cultists have had to stop lying. In the last hall the silk hears the party too, so a lie draws Ker-arach. The user approved the silk with the plan. Using a lie in the fight came later and isn't approved yet.

### Phases
**Decision:** "Every general gets 2 phases, Kas 3, Vecna 5." — User. Bosses stay "Simple and brutal". Earlier ideas were turned down as "Too complicated, Too far from the original".

### Treasure and Kas
**Decision:** "Richer" treasure, one growing item for each character, and Kas can be suspected before Chapter 9 but never proved.

---

## Rules and Instructions

- **Write from scratch.** "Same events, same mechanics, write from scratch, including descriptions, dialogue etc." Never reword an old draft or the book.
- **Dialogue.** "Dialogue can sound like AI too. That needs to be fixed where needed." The register: "Think Game of Thrones and the DnD Movie, not LOTR".
- **Use the agents.** The user has asked "why no agents?" twice. Do the work in the main session only where an agent can't, and say why. Run two at most, because five hit the usage limit.
- **Load the skills first.** "just remember to load the monster and boss building skills"
- **"don't assume player's actions"**
- **No called shots.** "called shots not possible in 5e"
- **Merge after every agent,** "so I can read it in the viewer".
- **Prose passes** run "until nothing comes up". Report-only rounds, with each finding judged, worked best. Agents that applied their own fixes flattened good lines.
- **Voices, bosses and samples** need the user's approval before pages are built on them.

---

## Problems Solved

- **Agents kept copying old text,** up to 41% shared phrasing. Fix: they get a brief of facts and never see the old draft or the book. `scripts/writing/overlap.py` measures it.
- **The whole cast was witty in the same way,** because every pass skipped the quotation marks. Fix: the dialogue rules and `speechcheck.py`.
- **The old Chapter 2 draft contradicts the printed map.** The layout file is right. There is one secret door, and W3, W4, W7 and W8 are open to each other.

---

## Outstanding Work

- [ ] **Finish the blueprint,** sections 3 to 13, from `chapter-2-design.md` and `chapter-2-layout.md`. The `prose-drafter` that wrote sections 0 to 2 was cut off on 24 December by the usage limit. Then run `consistency-checker`, which hasn't seen any of it.
- [ ] **Fix Ker-arach** from `chapter-2-fight-review.md`, rerun `scripts/writing/ker_arach_sim.py`, and ask the user the two questions at its end.
- [ ] **Fix the alarm, Maaltok's teleport and the borrowed demon,** in the same file, when the rooms are specified.
- [ ] **Write the two samples:** Event 1, *The Answer to a Wish*, and W5, Maaltok's room.
- [ ] **Then stop for approval** of the blueprint, Ker-arach, the voices and the samples together. No reply on the boss or the voices yet.
- [ ] **After approval,** write the 36 pages in the order in the plan, and change NPC entries 11 to 19, DM Guide 08, `kas-timeline.md`, `treasure-plan.md`, the Web's Edge and Lolth's Forces pages, and one line in C25. None of these has been changed yet.
- [ ] **Profiles from the user:** Sofya (entry 49) and the Wild Cards (56 to 60). Needed by Chapter 5.
- [ ] **When all the writing is done,** remind the user to make the repository private.

---

## Warnings and Caveats

- **Ker-arach's page overstates its Challenge Rating.** It carries a warning at the top.
- **Tasha's entry calls spiderdragons "aberrations".** Ker-arach is a Monstrosity, which matters for *Banishment*. Fix the entry with the new voices.
- **The simulation is a rough model,** with guessed party numbers and no healing.
- **The blueprint tags its inventions (proposed).** The user hasn't seen them. They include the dead agent Dessa Farrow, the mantel clock, the stone face at the door, the candles and the blue doorknob.
- **Not in the repository on purpose:** the map images, the downloaded 5etools data and the user's original Chapter 1.5 file. The maps and data can be downloaded again from the 5etools mirror.

---

## Where to Start Next Session

Read this handoff, `CLAUDE.md` and every page of `campaign/guides/dm-guide/`. Then read `drafts/plans/chapter-2-plan.md`, `chapter-2-design.md`, `chapter-2-layout.md` and `chapter-2-fight-review.md` in `drafts/plans/`. Have `prose-drafter` finish the blueprint and `encounter-builder` fix Ker-arach, one or two agents at a time. The model for finished pages is Chapter 1.
