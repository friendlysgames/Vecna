# Session 3 Handoff
**Date:** 2026-12-03
**Status:** Ready to continue

---

## What Was Done

The Introduction was split into four Ember-style journals (46 pages), the viewer deploy was fixed so it runs from the default branch, and every page was then rewritten in the Ember voice (PRs #5 to #12, all merged). The campaign was then re-aimed at one specific party: the campaign bible was filed, the character secrets were trimmed to the three the party holds, and a DM-only page, `18-the-party.md`, was added. The viewer is live at https://friendlysgames.github.io/Vecna/ and now builds 48 pages.

---

## Changes Made

### Files Modified
| File | What changed |
|------|-------------|
| `campaign/guides/dm-guide/01` to `17` | Rewritten in the Ember voice. 02 and 03 reworded: the party no longer chooses the next general. 12 and 14 now state that the Link is how secrets are spent or kept. 14 adds the silent-counting rule. 06 and 07 trimmed to the party's three secrets, with a "Held by" column and PC names. 07's Survivor's Debt now says a disguised Kas saved Daelilah without her knowing. |
| `campaign/guides/players-guide/01` to `08` | Rewritten in the Ember voice. 05 trimmed to the three secrets, with no holder named. 06 points to the Power of Secrets page instead of restating effects. |
| `campaign/setting/multiverse/01` to `13`, `campaign/setting/organizations/01` to `08` | Rewritten in the Ember voice. Unbacked sentences were cut (org 01, 03, 08; Shadowfell). |
| `CLAUDE.md` | Chapter titles, delegate rule, Vecna's Grasp gap, viewer branch, bible row, secrets-trimmed gap. |
| `.claude/skills/...`, `.claude/agents/...`, `sources/SOURCE_GUIDE.md` | Pointed at the split guides; page Overview rule dropped; facts sheet gained the silent-counting rule, the chosen secrets and a party table. |
| `.github/workflows/deploy-pages.yml` | Triggers on `claude/new-session-vrhhwr`. |

### Files Created
| File | Purpose |
|------|---------|
| `campaign/guides/dm-guide/` (17 pages), `players-guide/` (9), `setting/multiverse/` (13), `setting/organizations/` (8) | The four journals. |
| `campaign/guides/players-guide/09-triggers-and-accommodations.md` | Spoiler-free player counterpart of DM 03. |
| `campaign/guides/dm-guide/18-the-party.md` | DM-only party page: four PCs, secrets, relationships, arcs, Kas's hold, current position (Lambent Zenith, Chapter 3, level 12). |
| `sources/campaign-bible.md` | Private reference: the party roster, arcs and secrets. Contains Kas spoilers. Not read by the viewer. |

### Files Deleted
| File | Reason |
|------|--------|
| `campaign/1._Introduction.md` | Content lives in the four journals; coverage check passed. |

---

## Key Decisions

### Chapter titles
**Decision:** The Introduction's titles are the remix titles (The Curator's Gambit, The House on Gryphon Hill, The Sorrow of Dargaard Keep, The Spire of Secrets). The outline's names are the source adventure's own.
**Reasoning:** An agent confirmed the outline's names are tagged "(Remixed to ...)".

### Vecna's Grasp
**Decision:** It survives as a dungeon, is not the final dungeon, and Chapter 10 ends with it. Chapter 11's dungeon is the Sigil Penumbra, which the Spire leads to.
> "Chapter 10 will end with Vecna's Grasp." — User, this session

### No player-safe Overview
> "Not everything needs to end with an overview. Matter of fact, scrap the player safe overview completely." — User, this session

### Silent counting of character secrets
**Decision:** Unspent character secrets count toward the Chapter 11 Keeping Secrets table from the start, without an announcement and without a decision.
**Reasoning:** The user confirmed "silently" means the DM does not announce them.

### Written for one party
**Decision:** The campaign is written for this party, not kept generic. The secrets pages keep only the three the party holds. No party page in the Players' Guide. Flaws and bonds tables stay generic.
> "This whole campaign is being written for this party specifically, so it shouldn't be kept generic." — User, this session

### The party is on the Lambent Zenith
**Decision:** Chapter 3 (level 12). Chapters 1 and 2 are played. Their drafts are record, to be rewritten eventually for consistency.
> "we don't do any chapter rewrites yet, we have more work to do" — User, this session

---

## Rules and Instructions

- **Delegate:** "never do the work yourself. You have specialised agents." Use the agents in `.claude/agents/`. Agents without a shell cannot run `voicecheck.py`, git or the build; use a general-purpose agent or run them from the main session.
- **DM, never GM; "Dungeon Master" is the same as DM:** "DM and Dungeon Master are the same thing." Stop flagging it.
- **The DM never reads the DM Guide to players:** "Any information the players need should be in the PG."
- **2024 rules, Heroic Inspiration** with no "a point of". The bible's wording is reference only.
- **Superset rule, Kas spoiler rule, zero-prep, dense boxed text, no fabrication, ask before resolving conflicts, plan before drafting, wait to be asked** (CLAUDE.md).
- **Git:** work on `claude/intro-chapter-ember-structure-2t58n1`; when finished, open a PR into `claude/new-session-vrhhwr` and merge it. Never commit `docs/index.html`. Commit only finished files; agents edit in place and must finish first.
- **Voice:** follow Ember's actual text over our skills where they differ. The brief is at `/tmp/claude-0/-home-user-Vecna/14bbee42-34ae-5167-922d-5fd2f821a07b/scratchpad/ember-voice-brief.md` and may not survive; re-extract `01 - Ember.zip` if needed.

---

## Problems Solved

- **Viewer not deploying:** workflow only triggered on `main`/`master`; added the default branch. User enabled Pages.
- **Superset leaks and unbacked claims:** found by `consistency-checker`, fixed (organizations 01, 03, 08; Shadowfell; four player-page facts).
- **Link and secrets:** the tie is original (the Introduction's player speech) but the DM pages had dropped it; DM 12 and 14 now state it.
- **Chapter order wording and the "lieutenants" term:** fixed to "generals" and fixed order.

---

## Outstanding Work

- [ ] Convert Chapter 3 tailored to the party, then Chapters 1 and 2 later. Drafts are in `drafts/` in the old format. User has not yet said to start.
- [ ] Rule on the Vecna's Grasp wording in the outline (line 55 and the Chapter 10 summary) and Chapter 9's "(Pandemonium)" label.
- [ ] Reveal-frequency wording: DM 14 says "Once per chapter", the read-aloud on DM 15 (copied to Players' Guide 07) says "Once during this leg of your journey". User has not ruled.
- [ ] DM 15 still tells the DM to "read the following aloud". Proposed: make Players' Guide 07 the one rules statement and have DM 15 point to it. Not approved.
- [ ] DM 02 and 03 still say to use their lists with players. Under the "DM never reads DM Guide to players" rule, reword. Not done.
- [ ] Players' Guide 05 tells players unspent secrets count silently. Confirm the user wants players to know.
- [ ] DM 10 calls Windfall both "penultimate" and "seventh" general; DM 08 line 12 and DM 09 line 32 still say "lieutenants" (probably fine).
- [ ] Missing profiles: Valendar, Gazaia, Chapter 9 NPCs, Strahd pair, Kas profile.
- [ ] Event pages' Overview/Summary in the `adventure-reloaded` template: asked, no answer.
- [ ] Faction page skeleton: first use, unconfirmed.
- [ ] Bible lists no flaws or bonds for the PCs. User said to keep the tables generic.
- [ ] Hyalma Stonepond (Dean) and Dae Goltorah (Headmistress) both appear on DM 18. Check against NPC profiles.
- [ ] Organizations and multiverse pages got no `prose-polisher` pass beyond targeted fixes; the drafters skipped the style skills.

---

## Warnings and Caveats

- **Kas spoilers are public:** the DM Guide and DM 18 are in the published viewer. The site is public unless GitHub Pages is private.
- **`sources/campaign-bible.md` and `adventure-veor.json`** are private reference. Keep the repo private.
- **Skills misquote Ember in places** (Rules Override quote, "no dice tables", word-length targets). Ember's real text won.
- **Table cells keep em-dashes** (Daelilah's secret row, two flaws rows): table text was left verbatim.
- **Deploy** rebuilds on push to the default branch only when `campaign/**`, `docs/**`, the template or the build script change.

---

## Where to Start Next Session

Read `CLAUDE.md`, `sources/campaign-bible.md` and DM 18 (`campaign/guides/dm-guide/18-the-party.md`) first. Ask the user which outstanding item to take; they said more work comes before any chapter rewrites. When Chapter 3 conversion is approved, read `sources/SOURCE_GUIDE.md` and `drafts/chapter-3-the-lambent-zeniths-last-voyage.md`, load `adventure-reloaded`, and use `source-researcher`, `prose-drafter` and `journal-converter` per CLAUDE.md. Finish with `consistency-checker`, `voicecheck.py` and `python3 scripts/build-viewer.py`.
