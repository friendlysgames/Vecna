> **Status.** This is the plan approved at the start of session 7, kept as it was approved. Later rulings changed it: the ball has no assigned roles and runs on any plan the players make, J'mon gives the party a gift item, and the party learns where the Curator will be from a courier's note. The current design is in `drafts/chapter-4-structure.md`, section 13 (Decided and Open).

# Plan: Chapter 4 structuring document ("The Curator's Gambit")

## Context

Chapter 4 is being rewritten from scratch. The user wants a **structuring document** shaped like `drafts/chapter-5-structure.md` (session 6): a blueprint with one spec per future file of the chapter journal and its location journals, a speaking-roles ledger, an outcomes registry, a secrets registry, an encounter register, zero-prep fixes, design notes and flowchart plans, and an open-items list. It holds no read-aloud, no stat blocks and no check numbers. Nothing is written to a campaign page.

The user's only fixed requirements: **J'mon Sa Ord**, **the Curator of Whispers**, **a wide-area investigation with many points**, and **a big social event (ball with an auction) with many moving parts**. The latest handoff (session 6) says not to start NPC entries or chapter text unprompted, so this plan produces the structuring document only.

## Decisions already made (user, this session)

| Topic | Decision |
|---|---|
| Event | A **masked ball with an auction inside it**, hosted by a noble house in the Golden Pavilion. J'mon is not the host. J'mon's alliance gets the party invited and the Hands guard the doors |
| Climax | The ball is the **midpoint**. It ends with the Curator exposed or on the run with the vault key. The **boss fight is in a hidden demiplane inside the Temple of the Mentor's archive** (the outline's design) |
| Focus | **No single focus.** The ball has four named roles that map to the four PCs, each with its own moment. No personal thread, no PC-tied secret |
| J'mon | **Never shown, only hinted.** Devo'ssa stays DM Notes only. Hints: molten-metal pupils, heat, a brass scale found at a scene. J'mon never fights in front of the party. The reason J'mon needs the party is established lore: the Curator's shield (DM 11 and DM 12) stops J'mon from locating the general; the Link bypasses it |

## Fixed by existing files (not re-asked)

- Level 13 at start, 14 at the close. Portal from the Sigil sanctum opens in Ank'Harel (Exandria page).
- The Curator is a rakshasa, an expelled Cobalt Soul member, after the foundational "secret of making" (*The First Dichotomy*) in the private vault below the Marquesian archive. **The First Dichotomy stays in Ank'Harel** (facts sheet).
- The party is made honorary Cobalt Soul members. Ch. 11's Echo says the party "dismantled my operations in Ank'Harel" and that the Curator fell there.
- Chapter 3's forgery (Mirelle, Tivvum's ruin) was the Curator's agent. A payoff or callback is available.
- Canon cast: Jamil A'alithiya (High Curator), Ayira Maydak (Sentinel, Hands of Ord). Districts and sites are the canon ones on the Ank'Harel page.
- Kas as "Mordenkainen" pushes for speed and violence in the briefing; Alustriel contradicts him (tell for Chapter 9).
- Chapter 4 NPC roster rule: only speaking roles get entries. Facts sheet lists the Curator, J'mon, Jamil and Ayira as the Chapter 4 four.

## Proposed spine (all tagged proposed; the user vetoes freely)

**Events (about 10, Chapter 5 shape):** 1 The Vision and the Briefing (Sigil sanctum). 2 The Jewel of Hope (portal, Suncut Bazaar). 3 The Guardian's Summons (Ayira, audience with J'mon, the alliance, the writ). 4 **Investigation hub** (about 8 sites across districts, no required order, fixed outcomes). 5 The Invitation and the Masks (ball preparation, assigning the four roles). 6 **The Ball** (set piece with concurrent threads and an auction). 7 The Unmasking (Curator exposed or escaping). 8 The Door in the Archive (entry to the demiplane). 9 The Demiplane (boss fight). 10 The Reckoning (honorary membership, level up, Link turns to Mordent).

**Investigation sites (canon districts):** Suncut Bazaar, Guided District (Temple of the Mentor, Jamil), Sigil District (university, Hands' jail), Sand-Herald (Ord Bastion, Cerulean Palace), River District, Alluvium rooftops, Circlet Walk, Bone Garden. Each site has one person, one clue and one lead that **changes something at the ball** (an exit sealed, a guest cleared, a lot switched, an agent identified). Any clues narrow a fixed suspect list of about eight nobles, so a miss never blocks the chapter.

**Ball:** structured as five movements (arrival, the floor, the auction, the unmasking, the vault) with threads running together: auction floor, court politics, Cobalt Soul exhibit, Hands security, the Curator's charmed agents, the vault job underneath, J'mon's appearance. A fixed outcome list records what the investigation and the ball achieved; the demiplane fight reads them.

**Secrets:** four, Chapter 1 pattern (one NPC, one keyed area, their own burden, none about a PC). The document carries about nine candidates by slot for the user to pick from, as Chapter 5 did.

**Locations:** keyed journals for the Golden Pavilion, the Temple of the Mentor and its vault, and the Curator's demiplane. Other sites are scenes inside the investigation event, not separate journals.

## Method

1. **Research (read-only, agent):** `source-researcher` returns exact quotes with file and line for J'mon, the Curator, Jamil, Ayira, the Cobalt Soul page, Exandria page, the Echo entry, DM 08 and DM 11 to 14, and the old Chapter 4 reference (lore only, never pasted). Fetch Exandria canon through a `scripts/research/bundle.py` bundle for the Golden Pavilion, the Code of Ord and Vestiges of Divergence; give edition or book with each fact.
2. **Draft:** `prose-drafter` writes `drafts/chapter-4-structure.md` from this brief, using `drafts/chapter-5-structure.md` as the template. Sections 0 to 13 as in Chapter 5: header and status, overview spec, event list and per-event specs, outcomes registry, secrets registry, location journals, items table, speaking-roles ledger, encounter register, zero-prep fixes, party threads and Link slots, design notes plan, flowchart plan, open items. Invented lines are tagged (invented) or (proposed). Encounters route to `boss-design` (the Curator) and `cr2-encounter-builder` (everything else); numbers are deferred.
3. **Check:** `consistency-checker` pass on the document against the facts sheet, DM guides and setting pages; fix findings.
4. **Voice:** `voicecheck.py`; grep for em-dashes, "GM", module titles and process talk.
5. **Git:** commit to `claude/gracious-darwin-xwuusc`, one PR per agent, merged straight away (CLAUDE.md). `docs/index.html` is never committed. Adding the document to the viewer as a Planning page would need an `EXTRA_PAGES` entry and a workflow paths change; **not done unless the user asks**.

## Critical files

- Template: `drafts/chapter-5-structure.md`
- New: `drafts/chapter-4-structure.md`
- Sources read: `campaign/setting/places/04-ank-harel-and-marquet.md`, `campaign/setting/organizations/04-the-cobalt-soul.md`, `campaign/setting/npcs/77-echo-of-the-curator.md`, `campaign/guides/dm-guide/` (08, 10 to 14, 18), `.claude/skills/vecna-voice/references/vecna-facts.md`, `sources/SOURCE_GUIDE.md`, `campaign/Vecna__Eve_of_Ruin_Remix_-_NPC_Profiles.txt` (Chapter 4 section, stale)
- Skills: `adventure-reloaded` (page model), `foundry-journal`, `vecna-voice`, `boss-design`, `cr2-encounter-builder`

## Open items to put on the user's list ("needs your input")

- The Curator's name and the cover persona it wears at the ball (facts sheet: "left unwritten").
- The host noble house and its head; whether the host is a dupe.
- What "the Seat" is and the text of the Code of Ord.
- Whether the four ball roles are fixed (Anya archive and vault, Rudolph plan, Daelilah security, Morana performance) or the players choose.

## Verification

- Every section of the Chapter 5 document has a Chapter 4 counterpart (compare the heading lists).
- Every event's outcomes are read by a later event; no outcome is unread; every secret has a gate, a fallback and a Moment of Clarity answer.
- Grep: no em-dashes, no "GM", no module or source titles, no "(invented)" left untagged.
- `consistency-checker` returns no unresolved contradictions with the facts sheet.
- Document renders as markdown and tables scroll on a phone (same shape as the Chapter 5 document).
