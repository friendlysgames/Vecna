# Session 8 Handoff
**Date:** 2026-12-22
**Status:** Ready to continue. The Chapter 6 structuring document is written, checked, ruled on and merged. Nothing is mid-edit.

---

## What Was Done

The session added *Shadow of the Black Rose* to `sources/`, then planned and wrote `drafts/chapter-6-structure.md`, the structuring document for the rewritten Chapter 6 (The Sorrow of Dargaard Keep): 12 events, five new souls, four secrets, a keyed location plan, the ledgers and an open-items list. It is live in the viewer's Planning section. No chapter text, NPC entries or voices were written.

---

## Changes Made

### Files Modified
| File | What changed |
|------|-------------|
| `CLAUDE.md` | New standing rule (read the DM Guide first); source row for the module; viewer notes name the Chapter 6 planning page |
| `scripts/build-viewer.py`, `.github/workflows/deploy-pages.yml` | Chapter 6 draft added as "Chapter 6 structure (planning draft)" |
| `.claude/skills/vecna-voice/references/vecna-facts.md` | Chapter 6 rulings, the Eleos history correction, the Chapter 6 roster row |
| `campaign/setting/places/06-dargaard-keep-and-nightlund.md` | Wersten Kern is "she"; the Siphon stands in Soth's sanctum, fed by the fire |
| `campaign/setting/multiverse/05-krynn.md` | "find and end Lord Soth" is now "find and stop Lord Soth" |
| `campaign/guides/dm-guide/03-triggers-and-accommodations.md`, `campaign/guides/players-guide/09-triggers-and-accommodations.md` | "Family Violence & Child Death" line |

### Files Created
| File | Purpose |
|------|---------|
| `sources/shadow-of-the-black-rose.pdf`, `.txt` | Private Chapter 6 source (user's ruling: commit both) |
| `drafts/chapter-6-structure.md` | The structuring document (about 19,000 words, sections 0 to 13) |
| `docs/plans/chapter-6-structuring-plan.md` | The plan as approved. Published by Pages. Later rulings changed parts of it |
| `session 8 handoff.md` | This file |

PRs merged, all into `claude/new-session-vrhhwr`: #286, #287 and #291 to #296, plus this handoff's.

---

## Key Decisions

### Chapter 6 rulings
- Eleos is a fifth player. Fights are built for five.
- Soth cannot be destroyed. Beaten, he reforms with no Siphon left to feed.
- The Soul Siphon is a machine apart, in Soth's sanctum (H3), fed by the central fire.
- Soth is away when the party arrives. The last Siphon part is one Vecna supplies ("the Coupling" is a proposed name).
- Five new souls, one echoing each character. "Shared" spotlight.
- Caradoc killed Korinne on Soth's order.
  > "Caradoc should be \"I killed his first wife at his orders.\"" — User
- Eleos brings neither the mirror nor the dragonlance, stays on Krynn afterwards, and what Eleos shares is decided in play.
- Lorry's medallion keeps its risk to a player character's soul. Leedara is not freed.

### Secrets picked (user chose 1, 3, 7, 2 from nine)
S1 Leedara, S2 Marantha, S3 Caradoc, S4 Lorry. Exact wording is in section 4 of the draft.

### The earlier party is not this party
> "He does not remember the party. He remembers Eleos. The party that went through Shadow of the Dragon Queen is different than this party. Eleos was a member of that party." — User

Soth, Leedara, Caradoc and Wersten Kern remember Eleos only.

---

## Rules and Instructions

- **Read the DM Guide first**, with the handoff and CLAUDE.md.
- **"Plan" means plan mode.**
  > "I asked for a plan. That means plan mode." — User
- **Secrets come after full character research.**
  > "Secrets should be written after you do full character research" — User
- **The prose writer owns the event structure.**
  > "events are subject to change by what the prose writer thinks is the best event structure, using the skills available." — User
- **The drafter decides the speaking cast.**
  > "Speaking cast: whoever actually speaks in the chapter. This is decided by the drafter, not by us ahead of time." — User
- **Ask questions with the question tool**, and give full answers even on mobile.
  > "Ask me the questions using the tool" — User
- **A finished planning draft belongs in the viewer straight away** (the user noticed it was missing: "It's not in the viewer").
- **Questions about a villain's fate:** say "survived", not "beat", of what Eleos did to Soth, and do not offer ways to destroy him.

---

## Problems Solved

- **The module's PDF text extracted garbled:** re-extracted column by column with pdfplumber. Handouts are still scrambled, so read them from the PDF pages.
- **Two secrets could be missed:** a torn journal page in the Great Hall, Caradoc on the first landing and Lorry at the foot of the tower stair put them on the required path (all invented).
- **The draft assumed this party had met Soth's circle:** corrected everywhere to Eleos only.

---

## Outstanding Work

- [ ] **Open items, section 13 of the draft:** 6 where the eleventh skeletal knight stands; 9 whether Leedara is a ghost or a banshee; 10 keep or cut "Siphon Fed"; 11 whether Soth keeps his mace and mail; 12 check the "years later" dating in S2; 13 Marantha's post; 14 verify tower routes against the module's map (especially the way to the Northwest Tower); 15 Visitor's Journal room (B3 stands); 19 keep or strike the invented items on the required path.
- [ ] **NPC profiles, entries and voices** for Soth, Leedara, Caradoc, Marantha and Lorry, only when the user asks. Approve each voice first (open item 17).
- [ ] **Convert the structure** into `campaign/chapters/06-the-sorrow-of-dargaard-keep/` and the `dargaard-keep` location journal, only when the user asks.
- [ ] **`sources/SOURCE_GUIDE.md`** has no entry for the new module (not asked for).
- [ ] Chapter 4 and 5 open items are unchanged (see the session 7 handoff).

---

## Warnings and Caveats

- **The campaign is written for four characters except in Chapter 6.** Eleos leaves the party after it.
- **Much of the draft is invented or proposed** and tagged so, including all five souls' histories and the Chapel staff as the thing that quenches the fire.
- **The last round of edits was not rechecked by the consistency checker.** The first check's 25 findings were fixed before the final rulings were applied.
- **The DM triggers line says the husband murders his wife**, while the chapter has Caradoc do it on Soth's order. It was written as a content warning before being checked against that ruling; reword it if the difference matters.
- **The repository is public**, so the module PDF, `docs/plans/` and the planning pages are public.

---

## Where to Start Next Session

Read this handoff, `CLAUDE.md` and every page of `campaign/guides/dm-guide/`. Then read sections 0 and 13 of `drafts/chapter-6-structure.md`. Ask what the user wants next; do not write chapter text, NPC entries or voices unprompted.
