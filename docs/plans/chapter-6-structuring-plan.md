# Plan: Chapter 6 structuring document ("The Sorrow of Dargaard Keep")

## Context

Chapter 6 is being rewritten from scratch. The user wants a **structuring document** shaped like `drafts/chapter-4-structure.md` and `drafts/chapter-5-structure.md`: a blueprint with one spec per future file of the chapter journal and its location journal, the registries and ledgers, and an open-items list. It holds no read-aloud, no stat blocks and no check numbers. Nothing is written to a campaign page. The source for Dargaard Keep is *Shadow of the Black Rose* (in `sources/`).

## Decisions already made (user, this session)

| Topic | Decision |
|---|---|
| Table | Eleos is a **fifth player**. Fights are built for five |
| Soth | **Cannot be destroyed.** Beaten, he reforms later with no Siphon left to feed |
| Siphon | **A machine apart**, in Soth's sanctum (H3), fed by the central Cataclysmic Fire |
| Soth at start | **Away for Vecna**, gathering a last part |
| History | The group played *Shadow of the Dragon Queen*: met Leedara, dealt with Caradoc, fought Wersten Kern, used the mirror. Eleos survived Soth |
| Spotlight | **Shared.** Five new souls, one per character |
| Cast | Being rewritten; worked out as we write. Soth speaks |

## Fixed by existing files (not re-asked)

- Level 15 at start, 16 at the close. Krynn, Nightlund, Dargaard Keep.
- Three banshees, no Tarsis, Pyre is a greater death dragon, Soth rejected Takhisis for Vecna (facts sheet).
- Soth built the Siphon from parts gathered across Ansalon (DM 08). The goal is to destroy it (DM 10).
- Eleos is a player character: no NPC lines, no entry.
- Area numbers and names are the module's, as ruled for Chapter 5. New areas only where no module area serves.
- Vecna's Link guides and bypasses protections (DM 11, 12). Secrets follow DM 14.

## Starting spine (not fixed)

**The prose writer may change the events** (your ruling): `prose-drafter` picks the best event structure using the skills (`adventure-reloaded` first). It may add, cut, merge, split or reorder events. Your rulings above and the design principles below still hold, and the report says what changed and why.

| # | Event | Areas |
|---|---|---|
| 1 | The vision and the briefing | Sigil sanctum |
| 2 | Nightlund, Eleos joins | Dargaard village |
| 3 | The bridge and the yards | A1 to A5 |
| 4 | Leedara again | A10 |
| 5 | Caradoc's offer | B2, B3, B12, D6 |
| 6 | **The five souls hub**, any order | soul rooms, braziers E2 to E6 |
| 7 | Rest in the Chapel of Mishakal | C6 |
| 8 | Soth's study and library | H1, H2 |
| 9 | The central fire and the Siphon | roof, H3 |
| 10 | Soth comes home on Pyre | roof |
| 11 | Soth falls; the Link turns to Oerth | the keep |

Events 1 to 4 are linear, 5 to 8 open with no clock, 9 to 11 linear.

**Design principles, from the Chapter 4 rulings:**
- The players work out which bones belong to which brazier and where they lie. Each soul has at least two pointers, with a fallback so nothing stalls. Leedara does not hand them the list.
- Any plan works: the guards, Caradoc, the banshees and Soth have stop conditions, not one scripted solution.

**Proposed souls**

| Character | Soul and room | Who they were |
|---|---|---|
| Anya | Librarian, C5 | Read what no one was meant to read about their lord, and died saving the proof |
| Daelilah | Prisoner, D17 | Spared once by Soth, then held for the debt |
| Rudolph | Drunkard, A7 | Traded Caradoc a favor and drank while waiting for it to be called |
| Morana | Musician, A16 | Kept by the household to play, and never allowed to leave |
| Eleos | Drowned woman, C9 | A healer who attended Lady Korinne and could not save the child |

**Secrets: none yet.** They are written only after full character research (your ruling). One person each, their own burden, none about a player character, none naming Kas. The four earlier lines are withdrawn.

**Calls made (strike any):** the amulet of the true knight is dropped, since it can no longer destroy Soth. Lorry and the banshee sisters stay "ask" in the ledger.

## Method (work delegated, as before)

0. **Sync.** Merge the default branch into `claude/upbeat-cannon-wzs5pu`. Save this plan as approved to `docs/plans/chapter-6-structuring-plan.md`. Pages publishes it.
1. **Chapter research (`source-researcher`, two runs in parallel, exact quotes with file and line):**
   - Module facts: areas, occupants, items, quests, finale, from `sources/shadow-of-the-black-rose.txt` (stat numbers and handouts read from the PDF pages).
   - Campaign ledger: facts sheet, setting pages for Krynn, Dargaard Keep and the Legion, DM 08, 10, 14, 18, the old Chapter 6 reference (lore only), and what the group saw in *Shadow of the Dragon Queen* (its text and the Dragonlance wiki, research only).
2. **Character research (`source-researcher`), before any secret is written.** One dossier for every character who could hold a secret: Soth, Isolde, Leedara, Caradoc, Wersten Kern, the three banshee sisters, Lorry, Korinne and anyone else the module gives a history, plus the five souls as proposed. Each dossier covers:
   - who they were and are, what they want and fear, and their ties to the others, with exact quotes and file and line;
   - what the module, *Shadow of the Dragon Queen*, the Dragonlance wiki (edition or book given) and our own files each say, and where they disagree;
   - what your group may already have learned from them.
3. **Secrets.** Written from the dossiers: about nine candidates, each with the fact it rests on, its gate, fallback and Moment of Clarity answer. **You pick the four** before they go into the document. What research shows you is reported in the chat.
4. **Draft (`prose-drafter`)** writes `drafts/chapter-6-structure.md` with `drafts/chapter-5-structure.md` as the template. It chooses the event structure itself; the starting spine is only a suggestion. Invented lines are tagged (invented) or (proposed).
5. **Check (`consistency-checker`)** against the facts sheet, DM Guide and setting pages. Fix what is clear; the rest goes on the open list.
6. **Voice and greps:** `voicecheck.py`; no em-dashes, no "GM", no module title, no process talk.
7. **Viewer:** add it as "Chapter 6 structure (planning draft)" in `EXTRA_PAGES` (`scripts/build-viewer.py`) and the paths filter in `.github/workflows/deploy-pages.yml`; update the CLAUDE.md viewer notes.
8. **Git:** one PR per agent into `claude/new-session-vrhhwr`, merged straight away. Never commit `docs/index.html` or research notes.
9. **Report** what was invented and what is open. Then stop.

## Contents of `drafts/chapter-6-structure.md`

0 header and status; 1 `overview.md` spec; 2 event list with a spec per event (scenes, read-aloud beats, `social` and `qna` needs, checks as who learns what, outcomes, next steps, Link beat); 3 outcomes registry; 4 secrets registry; 5 location journal `dargaard-keep` with a keyed table by level; 6 items; 7 speaking-roles ledger; 8 encounter register (`boss-design` for Soth, `cr2-encounter-builder` for the rest, numbers deferred); 9 zero-prep fixes; 10 party threads and Link slots; 11 `design-notes.md` plan; 12 `flowchart.md` plan; 13 open items.

## Critical files

- Create: `drafts/chapter-6-structure.md`, `docs/plans/chapter-6-structuring-plan.md`
- Edit: `scripts/build-viewer.py`, `.github/workflows/deploy-pages.yml`, `CLAUDE.md`
- Read only: `sources/shadow-of-the-black-rose.*`, `sources/whole-campaign-reference.json`, `.claude/skills/vecna-voice/references/vecna-facts.md`, `campaign/setting/places/06-dargaard-keep-and-nightlund.md`, `campaign/setting/multiverse/05-krynn.md`, `campaign/setting/organizations/05-lord-soths-legion.md`, `campaign/guides/dm-guide/`
- Skills for the agents: `adventure-reloaded` first, then `vecna-adventure-style`, `dnd-adventure-text`, `foundry-journal`, `vecna-voice`

## Out of scope

NPC entries, profiles and voices; chapter text; `campaign/chapters/` and `campaign/locations/`; stat blocks; Chapters 4 and 5; edits to campaign pages (the Krynn page's "find and end Lord Soth" is flagged, not changed).

## Open items for the user's list

- The speaking cast, including Lorry and the banshee sisters.
- What the group already heard from Leedara, Caradoc and Wersten Kern.
- What the last Siphon part is, and where Soth is getting it.
- A Session 0 note for spousal murder and child death.

## Verification

- Every section of the Chapter 5 document has a Chapter 6 counterpart.
- Every outcome read by an event is marked by an earlier one with the identical name; every secret has a gate, fallback and answer.
- Every area code exists in the module text or is tagged invented.
- `consistency-checker` returns no unresolved contradictions.
- `python3 scripts/build-viewer.py` runs cleanly and the page's tables scroll on a phone.
