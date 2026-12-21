# Session 6 Handoff
**Date:** 2026-12-21
**Status:** Ready to continue. The Chapter 5 structuring document is finished apart from the Wild Cards' details. Nothing is mid-edit and the working tree is clean.

---

## What Was Done

The session installed the `find-skills` and `pdf` skills, added the *Ravenloft II: The House on Gryphon Hill* module PDF to `sources/`, and recorded in CLAUDE.md that the repository is public while the campaign is written. Its main product is `drafts/chapter-5-structure.md`, a structuring document for Chapter 5 (one spec per future file of the chapter journal and its location journals, plus a 44-row speaking-roles ledger), built from the user's draft ("Chapter 5: Old Shadows Surface") and the module. The user ruled on nearly every open item, the document was revised through three consistency checks, and it is published as a "Planning" page in the campaign viewer (GitHub Pages), which was also made readable on a phone. No NPC entries, profiles, voices or chapter text were written.

---

## Changes Made

### Files Modified
| File | What changed |
|------|-------------|
| `CLAUDE.md` | Repository Visibility section (public while writing; everything tracked is readable); PDF row; skills count 18; premise bullet names Morana as the Academy exception; viewer notes record the Planning page and that Pages is public |
| `campaign/guides/dm-guide/18-the-party.md` | Lines 29 and 51: Chapter 5 is Morana's (tied to her father Escher's service to Strahd); Daelilah supports there and her moment is the Kas fight, seeded in Chapter 9 and paid in Chapter 10 |
| `campaign/guides/dm-guide/08-history-of-the-multiverse.md` | The Creature's recruitment moved from "Decades Ago" to a new "Months Ago" entry; the Years Ago entry now describes only the Apparatus built by the two prisoners |
| `.claude/skills/vecna-voice/references/vecna-facts.md` | Line 35 Morana is the exception to the Academy premise; line 69 Chapter 5 centres on Morana; line 116 split so Strahd's halves are prisoners and Azalin's halves were too and both escaped |
| `scripts/build-viewer.py` | `EXTRA_PAGES` adds `drafts/chapter-5-structure.md` as a "Planning" page without copying it into `campaign/` |
| `.github/workflows/deploy-pages.yml` | Paths filter includes `drafts/chapter-5-structure.md` |
| `.claude/skills/update-campaign-viewer/references/viewer-template.html` | `enhanceTables()` wraps every table in a scroll container |
| `docs/ember.css` | Tables scroll horizontally (cells 9rem to 22rem, narrow number column, smaller table text under 700px); `overflow-wrap: anywhere` replaced by `break-word` |

### Files Created
| File | Purpose |
|------|---------|
| `drafts/chapter-5-structure.md` | The Chapter 5 structuring document (about 12,400 words, 13 sections) |
| `.claude/skills/find-skills/` | Vercel Labs skill for finding and installing skills |
| `.claude/skills/pdf/` | Anthropic's `pdf` skill (Apache 2.0) |
| `sources/ravenloft-ii-house-on-gryphon-hill.pdf` | The module (69 pages), committed by the user's decision while the repo is public |

### Files Deleted
None.

PRs merged this session: #263 to #277, all into `claude/new-session-vrhhwr`.

---

## Key Decisions

### Chapter 5 focus is Morana, not Daelilah
**Decision:** Morana leads Chapter 5, tied to her father Escher's service to Strahd; she stays secretless. Daelilah supports (Sunsword, fights, no personal scene). Daelilah's Kas moment is in both chapters: the seed in Chapter 9, the full beat in Chapter 10. Vecna's Chapter 5 unbidden text for Daelilah stays in Chapter 5.
> "Daelilah will have her moment in a future chapter, when fighting Kas. Let's make this chapter Morana's focus, since she has no secret to tie her to the campaign." — User
> "It's in both. Seed is planted in ch 9, full in ch10." — User

### Locations are the module's
**Decision:** Every location journal uses the module's own area numbers and names (Mordentshire, House on Gryphon Hill 42 to 47, Heather House M1 to M41, Weathermay Mausoleum T1 to T7). New areas only where no module area serves, with a code outside the module's range and tagged invented. None is kept so far.
> "The actual locations need to be the same as the R2 book." — User
> "use the locations from the module. Not that you can't create new ones where needed. But also don't invent locations where one from the module would work already (for example, don't invent a second tavern)" — User

### The four Chapter 5 secrets (Chapter 1 pattern: one NPC, one keyed area, their own burden)
**Decision:** S1 She Has Not Asked (Virginia, Event 5, Parlor M6); S2 The Creature's Plan (Event 9, fallback Event 11 speech); S3 Released on Terms (Godefroy, Event 8, fallback Sofya in Event 13); S4 The Second Voice (d'Honaire, Event 7, Alienist's House 26, fallback at the funeral in Event 13). Retired candidates are listed by name in section 4.2.
> "I really like S3 now. S1 and S4 need to be more personal for the characters in the story. Look at secrets from other chapters." — User
> "Read how ch1 secrets are learned." — User

### Other rulings recorded in section 13's Decided table
- Apparatus at T5, Hall of the Glorious Dead (stage T3, crypt chamber T4, Godefroy T6). Module occupants: follow the draft.
- Ring: no-check handover on presenting the Missing Page. Batteries: the draft's wording restored (three or more weaken the shield; any destroyed gives the Soul-Echo disadvantage). Byron stabilization, the "more than an hour" clock and Adjusting Difficulty all restored as fixed rules.
- Diary keeps the draft's Barovian years 736 and 756. "Time moves differently in the shadowfel. There is no mapping." — User
- Morana left Escher in Chapter 1, so Vasili's message to Escher is carried by the party (Tasha offers a Sending in Event 13, outcome Message Sent). Morana is an exception to the Academy-graduate premise. Escher stays offstage. Nothing is written about her origin.
- Iron doors: 42N and the lab's doors in 46G are two separate doors (maps at low resolution, "probable"). "44. Slick Slate" is 44A; the cellar's second "44F. Private Study" is 46F.
- Godefroy is Mordent's Darklord, present as a haunt, turnable by freeing Penelope and appeasing Lady Godefroy. All six invented Escher lines kept.
- NPC roster: the facts-sheet six (Byron, Virginia, d'Honaire, Creature Strahd, Vasili, Sofya) plus Lord Godefroy; every other speaker is written inside the chapter text.
- Rod of Rastinon is Vasili's key and has nothing to do with the Rod of Seven Parts.

---

## Rules and Instructions

- **Do small work yourself.** The user said small edits should not go to agents. CLAUDE.md says "Delegate", so ask once which rule wins for an edit that is a few lines. Never stop an agent the user did not tell you to stop. *(User, this session: "This work was so small you could've done it yourself. It's a waste of tokens"; "Did I tell you to stop the stupid agent?")*
- **Do not ask obvious questions, and do not bundle small ones.** Decide what has an obvious answer, apply it and say so. Ask only real decisions, one clear question each. *(User: "Ask these questions properly and stop asking stupid questions.")*
- **Do not prime agents with negatives.** A brief says what to do, not what to avoid mentioning (the PC-versus-NPC mix-up). *(User: "You shouldn't need to tell the agent to not tie secrets to the PCs. You brought attention to it now.")*
- **Questions as multiple choice, every option fully described.** When the user asks for options, put the full wording, the NPC, the place and the weight in each option. *(User: "each option being fully described in the question answer options")*
- **Read the user literally.** "More personal for the characters in the story" meant the NPCs. Check CLAUDE.md and the files before guessing at what a term means.
- **The user reads on a phone.** Tables must scroll sideways; keep rows short. The site is `https://friendlysgames.github.io/Vecna/`. Pages caches for 10 minutes, so tell the user to use an incognito tab or clear site data after a deploy.
- **Apologise plainly when you have made a mistake.** *(User, this session, after a missed apology.)*
- **Standing CLAUDE.md rules still apply:** DM never GM, no em-dashes, zero-prep, no process talk on campaign pages, one PR per agent merged straight away, never commit `docs/index.html`, no module title or long quotes on campaign pages.
- **Repository is public** while the campaign is written. Add nothing private to `sources/` without asking.

---

## Problems Solved

- **Viewer unreadable on a phone:** tables were squashed and words broke letter by letter (`overflow-wrap: anywhere` in `docs/ember.css`). Cards were tried and rejected as too tall. Now horizontal-scroll wrappers; the section 7a table is about 520 px tall instead of about 5,300 px. Verified on the live site at 412 px.
- **Facts-sheet Azalin line:** line 116 kept Azalin as a current prisoner against DM 08. Split correctly.
- **Consistency fixes (three passes):** spend-window gate removed, outcome read-lists matched to event text, Rod route and Fisher Saved timing fixed (with a fallback trigger so Event 10 cannot stall), Virginia's T4 and T5 location, chapel haven note removed, party's rooms at area 1, and others.

---

## Outstanding Work

- [ ] **Wild Cards' details** (Amanya, Ireena, Ismark, Dae, Hyalma: alignment, ancestry, pronouns, profiles) — the user said they will supply the profiles; the ledger headers say "ask" until then.
- [ ] **Write the NPC entries** for the roster (Byron, Virginia, d'Honaire, Creature Strahd, Vasili, Sofya, Lord Godefroy) — needs the user's say-so and voices via `character-voices`; follow `adventure-reloaded` File Type 7. Update CLAUDE.md Known Gaps when Chapter 5 entries exist.
- [ ] **Review the document in the viewer** (Planning page) and the retired secret candidates in section 4.2 if the user wants to revisit.
- [ ] **Chapters 4 and 6** structuring (still being rewritten) and the three-army rewrite — not started.
- [ ] **Convert the structure into the real files** (`campaign/chapters/05-the-house-on-gryphon-hill/` and the four location journals) — only when the user asks.
- [ ] **Stale references to check:** `sources/campaign-bible.md` (private) still carries older Morana and Chapter 5 text; the Players' Guide has no Morana text. Chapter 1 files disagree on whether Morana is still with Escher in Evernight (Escher's entry and the facts sheet) or "She left." (the bible); the user ruled she left him in Chapter 1, but those Chapter 1 files have not been edited to match.
- [ ] **Link texts and a Chapter 5 Vecna note:** Link slots L1 to L6 are empty; Daelilah's Vecna unbidden text stays in Chapter 5 and the Morana slot is empty.
- [ ] **Invented lines are tagged "(invented)" or "(proposed)"** throughout; the user can veto any. Notable: the Wild Card's word to Morana, Sofya knowing the cupbearer, Vasili's confession details and message for Escher, the Creature's remark, Morana's moment with Virginia, Elwin's ironwork order carrying Byron's seal, the mummy lord as one of Godefroy's old prisoners, d'Honaire attending the Gathering and the funeral.

---

## Warnings and Caveats

- **The iron-door conclusion is probable, not confirmed.** The map pages (PDF 59 to 64) are low resolution at 110 dpi; only page 64 is the House on Gryphon Hill map (59 to 62 are Heather House). Re-render at 400 dpi if it matters.
- **Agent work needs checking.** Subagents wrote the document in several passes. Each pass was grepped (no em-dashes, no "GM", no module title, voicecheck run), but the consistency checker found 37 issues across two passes. Run it again before converting the document to real files.
- **A usage limit hit mid-session** (resets at 00:40 UTC); one agent was cut off after a full rewrite and was resumed. Check agents' reports against the file.
- **`docs/index.html` is generated and gitignored.** The deploy workflow rebuilds it on every push that touches the listed paths.
- **The document names the module's areas and paraphrases its content on a public page.** The user knows the repository is public while writing; the Pages "Planning" page is public too.

---

## Where to Start Next Session

Read this handoff only, then `CLAUDE.md`. Open `drafts/chapter-5-structure.md` (or the Planning page on the site) and read sections 4, 7 and 13 first: the secrets, the ledger and the open list. Ask the user whether to start the NPC entries (roster: the facts-sheet six plus Lord Godefroy) or something else, and whether the Wild Cards' profiles are ready. Do not start entries, chapter text or Chapters 4 and 6 unprompted.
