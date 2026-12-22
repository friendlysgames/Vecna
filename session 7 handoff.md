# Session 7 Handoff
**Date:** 2026-12-22
**Status:** Ready to continue. The Chapter 4 structuring document is finished apart from its open items. Nothing is mid-edit.

---

## What Was Done

The session produced `drafts/chapter-4-structure.md`, a structuring document for the rewritten Chapter 4 (The Curator's Gambit), in the shape of the Chapter 5 document. It specifies ten events, a nine-site investigation, a masked ball with an auction (five movements, ten threads), a demiplane boss fight, the outcomes and secrets registries and 17 open items. The user's feedback then reshaped it three times: the players now work out where the Curator will be, who the eight suspects are and why to visit each site, and the ball runs on any plan the players make instead of four assigned roles. The document is published as a "Planning" page in the viewer, and the approved plan is kept in `docs/plans/`. No NPC entries, voices or chapter text were written.

---

## Changes Made

### Files Modified
| File | What changed |
|------|-------------|
| `scripts/build-viewer.py` | `EXTRA_PAGES` adds `drafts/chapter-4-structure.md` as "Chapter 4 structure (planning draft)" |
| `.github/workflows/deploy-pages.yml` | Paths filter includes `drafts/chapter-4-structure.md` |
| `CLAUDE.md` | The two viewer notes name both planning pages (another session also added a DM Guide rule and the Chapter 6 source row; see Rules) |

### Files Created
| File | Purpose |
|------|---------|
| `drafts/chapter-4-structure.md` | The Chapter 4 structuring document (about 20,900 words, sections 0 to 13) |
| `docs/plans/chapter-4-structuring-plan.md` | The plan approved at the start of the session, kept as approved, with a status note at the top. It is published by Pages |
| `session 7 handoff.md` | This file |

### Files Deleted
None.

PRs merged this session, all into `claude/new-session-vrhhwr`: #279 (the document), #280 (viewer), #281 (how the party learns where the Curator will be), #282 (players compare the lists), #283 (what points the party at each site), #284 (any plan), #285 (J'mon's gift), #288 (the plan in `docs/plans`). #286 and #287 came from another session (Chapter 6 sources and the DM Guide rule).

---

## Key Decisions

### The event is a masked ball with an auction inside it
**Decision:** A noble house hosts it at the Golden Pavilion. J'mon is not the host. J'mon's alliance gets the party invited. The user first picked a masked ball and then added the auction ("3 is the closest, but not quite there").
**Reasoning:** It keeps the whodunit and the many moving parts without making J'mon the host.

### The ball is the midpoint, and the boss fight is in a demiplane
**Decision:** The ball ends with the Curator exposed or on the run. The boss fight is in a hidden demiplane inside the Temple of the Mentor's archive, and the Curator dies there. The First Dichotomy stays in Ank'Harel. The party is made honorary members (the Echo in Chapter 11 recalls all three).

### No single focus, and no assigned roles
**Decision:** The user first chose "No single focus" (four ball roles). Then they ruled the roles away.
> "The roles should be something the players figure out themselves. The story should allow for any plan they make." — User, this session
**Result:** Event 5 offers six fixed covers and a Plan Table the players own. Event 6 section 6e is the Curator's six-beat operation (B1 to B6) with a Resolver: any method that makes a stop condition true stops the beat. Unnamed plans work or take one Hard check, a plan aimed at the Curator ends with the Hands and the Curator slipping away, and Plan B keeps every branch on the rail to the demiplane. New outcome Key Secured is read by Events 7 to 10. Lost beats subtract from Head Start.

### J'mon is hinted, never shown
**Decision:** Devo'ssa stays DM Notes only. Hints: molten-metal pupils, heat, a brass scale found on the floor at M4. J'mon never fights in front of the party. J'mon needs the party because the generals' protection stops J'mon from locating the Curator (DM 11 and 12).

### The players find the suspects and the sites themselves
**Decision:** J'mon reads a courier's note that names the Dalmeer auction and the night ("I will take delivery in person") and hands over the Pavilion's invitation roll and the Cobalt Soul's closed-stacks ledger. The eight suspects are the only names on both lists. J'mon never points out the overlap.
> "Let the players figure this out" — User, this session
**Fallback:** if the lists are uncompared when Event 5 opens, Ayira has compared them and says so at the Dossier scene.
**Sites:** the user asked "How does the party know to investigate the site?" Every site now has two pointers (an auction handbill pasted along the portal street, the note and lists, J'mon, Ayira, and what an earlier site's person says). If a character asks Ayira where to look next, Ayira names the lowest-numbered unmet site.

### J'mon gives the party a gift item
**Decision:** It follows the rules for the Vestiges of Divergence but is not a Vestige. It is designed when the final chapter is written.
> "We will also include an item, using the rules for the vestiges of divergence but not an actual vestige, that J'mon gives the party. We will design it when we write the final chapter." — User, this session
**Placement:** Event 10 as thanks (proposed, open item 17).

### Four chosen secrets (proposed, none about a player character, none names Kas)
S1 The Brother at the Gate (Ayira; her brother Tamir is a charmed Hand). S2 The Debt Behind the Ball (the Matriarch). S3 A Whisper Bought a Seat (Lord Idris Maran). S4 The Folio He Did Not Report (Jamil). Nine candidates are listed in section 4.2.

---

## Rules and Instructions

- **Read the DM Guide first.** CLAUDE.md now says: "Always read the DM Guide first (user ruling), along with this file and the latest handoff: every page in `campaign/guides/dm-guide/`, before planning, asking questions or writing." *(Added by another session this session. I did not read every DM Guide page before planning, only DM 08, 10 to 14 and 18, so read all of them next time.)*
- **Do not name Ayira's pronouns or title.** No file gives Ayira's pronouns, and the title "Sentinel" came only from the earlier write-up, so it was removed. Use no pronouns for Ayira.
- **Plan before drafting, wait to be asked.** Planning documents do not become chapter text, NPC entries or voices until the user asks.
- **Questions as multiple choice, every option fully described, and only real decisions.** The user did not object this session. Several of the user's later remarks were corrections of my design, not questions I had to ask: apply, then report.
- **Read the user literally.** "Let the players figure this out" meant the players do the cross-referencing, not Ayira. "Any plan" meant removing the roles, not adding more of them.
- **Standing CLAUDE.md rules still apply:** DM never GM, no em-dashes, zero-prep, no process talk on campaign pages, one PR per agent merged straight away, never commit `docs/index.html`, no module titles or long quotes on campaign pages.
- **Repository is public.** `docs/` is published by Pages, so `docs/plans/` is public too. Add nothing private to `sources/` or `docs/` without asking.
- **The user reads on a phone.** Tables must scroll sideways and rows stay short. Pages caches for about 10 minutes, so tell the user to use an incognito tab after a deploy.

---

## Problems Solved

- **No way to know the Curator would be at the ball, or where the suspects came from:** Event 3 now hands over a courier's note and two lists (assumption A8, three new items).
- **No reason to visit most investigation sites:** table 4a gained a "Pointed to by" column and a handbill (assumption A9).
- **The ball broke any plan but the four assigned ones:** replaced by the Resolver and Plan B (section 6e).
- **Two consistency checks:** the first found 19 issues (5 errors) and the second, on the redesign, found 22 (10 errors). All were fixed except the candidate-secrets table, which is still narrower than Chapter 5's (no "Why it matters later" column).

---

## Outstanding Work

- [ ] **Rule on the open items in section 13** (17 listed). The ones that block the most: 1 the Curator's name and cover (placeholder "Sahir Dovan"), 2 the host house (placeholders House Dalmeer and Matriarch Zuleika Dalmeer; recommended a dupe), 5 the NPC roster beyond the facts sheet's four (recommend adding the Matriarch and Maran), 16 NPC voices, 17 when J'mon gives the gift and what it must do.
- [ ] **Run `rules-lookup`** on open items 6 (does a slain rakshasa return to the Hells; recommend death is final) and 9 (the charm spell and how it ends; recommend it ends at the Curator's death).
- [ ] **Test the Resolver** (open item 4) on two or three sample plans, for example evacuating the room, swapping the key and ambushing the lifter, before drafting.
- [ ] **Write the NPC profiles, entries and voices** for the roster (the Curator, J'mon, Jamil, Ayira, plus any additions) through `character-voices`, only when the user asks. Update CLAUDE.md Known Gaps when Chapter 4 entries exist.
- [ ] **Update the facts sheet** (`.claude/skills/vecna-voice/references/vecna-facts.md`) with the Chapter 4 rulings, since it still says the Chapter 4 roster is "all fresh" and lists no Chapter 4 decisions.
- [ ] **Handouts** to write when the chapter text is written: the auction handbill, the invitation roll (about 60 names), the closed-stacks ledger (about 30 names, 8 shared and spelled identically).
- [ ] **Design J'mon's gift** from the Vestiges of Divergence rules, pulled through `rules-lookup` or a research bundle (the files do not have them). Not now.
- [ ] **Convert the structure into real files** (`campaign/chapters/04-the-curators-gambit/` and the three location journals: golden-pavilion, temple-of-the-mentor, curator-demiplane) only when the user asks.
- [ ] **Chapters 5 and 6 and the three-army rewrite** are separate work. A different session has added the Chapter 6 source (`sources/shadow-of-the-black-rose.*`).

---

## Warnings and Caveats

- **Nearly everything in the document is invented or proposed.** It is tagged `(invented)` or `(proposed)`; the user can veto any. Notable: the Golden Pavilion (the venue name is from the earlier write-up only), the eight suspects, the host house, the courier Pel Tassun, the handbill, the six covers, the lots, the area codes (GP01 to GP10, TM01 to TM09, CD01 to CD07) and backward-facing hands as the unmasking tell (open item 8).
- **The last edits were not rechecked by the consistency checker:** J'mon's gift, the status note on the plan and the fixes for the second checker's findings.
- **Chapter 4's document is about 20,900 words.** The drafter said about 9,000 to 11,000 was its target but could not count; the real size is close to Chapter 5's document.
- **`docs/plans/chapter-4-structuring-plan.md` is the plan as approved.** It still says "four named roles"; its status note says later rulings changed that.
- **The Chapter 5 document assumes Chapter 4's closing beat.** Chapter 4 Event 10 matches it: Level Up to 14, the Link turns toward Mordent, and the party returns to the sanctum.
- **No Chapter 3 return-to-Sigil scene exists in the draft.** Chapter 4 Event 1 assumes the party reaches the sanctum and rests (assumption A1).
- **`docs/index.html` is generated and gitignored.** The deploy workflow rebuilds it on every push that touches the listed paths.

---

## Where to Start Next Session

Read this handoff and `CLAUDE.md`, then every page of `campaign/guides/dm-guide/` (the new rule). Open `drafts/chapter-4-structure.md` (or the Planning page on the site, `https://friendlysgames.github.io/Vecna/`) and read sections 6e (the Resolver), 13 (Decided and Open) and 7 (the ledger) first. Ask the user which open items to rule on, starting with 1, 2, 5 and 16, and whether to run `rules-lookup` on items 6 and 9. Do not write NPC entries, voices or chapter text unprompted.
