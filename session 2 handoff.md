# Session 2 Handoff
**Date:** 2026-12-03
**Status:** Ready to continue

---

## What Was Done

All 16 skills and 7 agents imported from the Waterdeep repo were converted to the *Vecna: Eve of Ruin* General Hunt remix. The work followed an approved plan: a shared facts sheet, the `ember-*` voice skills renamed `vecna-*`, a chapter-based structure replacing quests, acts and Milestone Points, and the agents retargeted at this repo and at `sources/adventure-veor.json`. Everything is committed on `claude/campaign-skill-agent-conversion-p97pnf` (six conversion commits since `c8e76d2`, plus the handoff and a merge). Per the repo's standing rule, this handoff ends with a pull request into the default branch, `claude/new-session-vrhhwr` (there is no `main`), which Claude merges itself. **Session 1** is a different session's handoff, already on the default branch: it filed the Sigil gazetteer and old-format chapter drafts under `drafts/`. This session merged that work in and did not alter it.

---

## Changes Made

Counts are from `git diff --name-status c8e76d2`: 2 added, 15 deleted, 24 modified, 4 renamed (three skills and `voicecheck.py`).

### Files Modified
| File | What changed |
|------|-------------|
| `CLAUDE.md` | Fixed the stale "no `sources/` folder" line (session 1 had fixed it too; the two versions were merged, keeping the fuller one); documented `sources/`, `source_section.py` and the target folder layout; updated the Skills and Agents sections; added DM, zero-prep, dense boxed text, superset and profanity rules to Standing Rules |
| `.claude/settings.json` | Removed the `claude-sonnet-4-6` env and `teams` model pins and the `mcp__github__merge_pull_request` permission |
| `.claude/skills/adventure-reloaded/SKILL.md` | Rewritten for chapter journals, one level per chapter, Link and Secrets elements, NPC pages on the remix profile fields, a provisional faction page skeleton |
| `.claude/skills/foundry-journal/` (`SKILL.md`, two references, `md2html.py` docstring) | Waterdeep paths and examples replaced; source-quote convention marked not adopted |
| `.claude/skills/character-voices/SKILL.md` | Framework kept; Waterdeep roster replaced with the 34-NPC Vecna roster; no voices written |
| `.claude/skills/update-campaign-viewer/` (`SKILL.md`, `viewer-template.html`) | PowerShell steps replaced with `python3 scripts/build-viewer.py`; `dm` added to the title-case overrides |
| `.claude/skills/deslop-text`, `humanize-prose`, `ttrpg-sourcebook-style`, `dnd-adventure-text`, `dnd-adventure-converter`, `dnd-monster-designer` | Re-pointed at the renamed skills; GM to DM; Ember wording removed |
| `.claude/agents/` (all but `rules-lookup.md`) | `consistency-checker`, `source-researcher`, `prose-drafter`, `journal-converter` rewritten; `encounter-builder` and `prose-polisher` lightly edited (`quest` parameter renamed `context_file`; "no-ai-slop" stage renamed) |
| `scripts/build-viewer.py` | One comment reworded |

### Files Created
| File | Purpose |
|------|---------|
| `.claude/skills/vecna-voice/references/vecna-facts.md` | The single facts sheet: chapter table, Secrets rules, Link, NPC roster, open gaps, banned wording |
| `.claude/skills/character-voices/voices/README.md` | States that no voice profiles are drafted |
| `session 1 handoff.md` | This file |

### Files Renamed
`ember-voice` → `vecna-voice`, `ember-adventure-style` → `vecna-adventure-style`, `ember-setting-style` → `vecna-setting-style` (git detected them as renames, with `voicecheck.py` moving along).

### Files Deleted
| File | Reason |
|------|--------|
| `.claude/skills/character-voices/voices/*.md` (15 Waterdeep faction voice docs, about 2,250 lines) | 100% Waterdeep content |

---

## Key Decisions

### Voice family renamed to `vecna-*`
**Decision:** Rename the three skills and rewrite them around the Vecna tone, keeping Ember as the structural and voice reference.
**Reasoning:** The tone is gothic and cosmic horror at levels 10 to 20, not Ember's Level 3 fantasy.
> "Rename to vecna-voice family" — User, this session (chosen option)

### Chapter-based structure
**Decision:** `campaign/chapters/NN-slug/` replaces the quests and acts tree; one level per chapter; the Milestone Points ladder, Eyes and faction missions are dropped. Event Outcomes kept as a generic mechanic.
> "Chapter-based, one level per chapter (Recommended)" — User, this session (chosen option)

### No invented voices
**Decision:** `character-voices` keeps the template and a roster; nothing is drafted until the user approves a profile per chapter.
> "Framework plus Vecna roster, no invented voices (Recommended)" — User, this session (chosen option)

### Stale subagent model pin removed
**Decision:** Dropped the sonnet-4-6 env and `teams.model` entries so each agent's own `model:` line applies.
> "Remove the subagent pin so agent model lines apply (Recommended)" — User, this session (chosen option)

### Terminology and rulings after the first report
> "DM" — User, this session
> "Remove ref to that skill" — User, this session
> "Confirm 3" — User, this session
> "Change settings.json" — User, this session
> "Confirm that as well" — User, this session

**Interpretation, applied as follows (all pushed):**
- **DM:** "GM" became "DM" in prose across skills and agents; the summary title is now "DM's Summary".
- **Remove ref to that skill:** every mention of `no-ai-slop` removed. The six extra checks stay inside `prose-polisher` as an "additional pattern pass".
- **Confirm 3:** read as confirming the four inherited Waterdeep rules (zero-prep, dense boxed text, profanity policy, superset rule). They are now in CLAUDE.md.
- **Change settings.json:** read as removing `mcp__github__merge_pull_request`. `create_pull_request` stays.
- **Confirm that as well:** read as confirming the "clarity first" ruling in `vecna-voice` (section 2a). The caveat is removed.

If any of these readings is wrong, the user can correct it; each was a short instruction.

---

## Rules and Instructions

- **Edition:** 2024 D&D 5th Edition only. *(CLAUDE.md)*
- **Terminology:** DM, never GM. Exempt: the `[!gamemaster]` block type, legacy `> **[GM]**` zone tokens, quotations from the SRD or the source, and `dnd-adventure-converter` (left unchanged on purpose).
- **Zero-prep:** outcomes, positions and rewards decided in the text; no DM-side die rolls.
- **Dense boxed text:** a `[!readaloud]` for every beat the players experience; NPC speech written out.
- **Superset rule:** a Players' Guide page's content appears in its DM counterpart; secrets only in the DM version.
- **Profanity:** characters swear as they would in life, inside quotation marks; the narrator does not. *(User, Waterdeep project, confirmed this session: "Never be scared to actually use profanity. Say fuck, shit, pussy, cunt, whatever the character needs to say.")*
- **Clarity first:** where any voice rule seems to call for more words, clarity wins. Voice splits by text type (`vecna-voice` 2a).
- **No fabrication; plan before drafting; wait to be asked; ask before resolving conflicts.** *(CLAUDE.md)*
- **Private source:** `sources/adventure-veor.json` is a private reference copy. Quote only what carries a fact; never write its text into `campaign/` or `docs/`; never use it as a conversion source.
- **Pull requests:** open one into the default branch whenever finished work on the session branch is pushed, without waiting to be asked (a session handoff always ends with one); never for work in progress. *(Widened at the user's instruction "Change the rule then"; originally only handoffs.)* Claude merges every pull request it opened, straight away, as a merge commit into the default branch. It covers only PRs Claude opened. *(User, recorded in CLAUDE.md by session 1; confirmed this session: "Handoffs are always merged.")*
- **Do not commit** `docs/index.html` (generated, gitignored).

---

## Problems Solved

- **Wrong claim about Vecna's Link:** the facts sheet said "no mechanical rules beyond narration". The Introduction (line 429) calls it "the central narrative and mechanical device of the campaign", with guidance and bypassing protections. Corrected in `vecna-facts.md`, `adventure-reloaded`, `consistency-checker` and `prose-drafter`.
- **Missed Waterdeep leftovers:** a Volothamp Geddarm historian paragraph in `vecna-setting-style` (line ~117) survived the first sweep because the grep terms were too narrow. Replaced with "no in-world historian".
- **Windows-only viewer skill:** replaced with the existing `scripts/build-viewer.py`.
- **Hard-coded Windows path** in `journal-converter` removed.

---

## Outstanding Work

- [ ] **Run the `code-review` skill over the branch diff.** Plan step 6; not done.
- [ ] **Resolve the Known Gaps** (the user must decide; nothing has been resolved): chapter titles for chapters 4, 5, 6 and 11; Chapter 9 setting label ("Pandemonium" in the outline heading, Sigil in the text); no Chapter 9 NPC profiles; Strahd pair profiles missing; no Kas profile for Chapter 10; Lolth's role in Chapter 10; Chapter 11 and Link mechanics.
- [ ] **Add Chapter 5 and the Chapter 9 label to CLAUDE.md's Known Gaps.** The checker found them; CLAUDE.md lists chapters 4, 6 and 11 plus session 1's gazetteer and drafts notes, not these two.
- [ ] **Intro wording to rule on** (`campaign/1._Introduction.md`): Secret 12 says "Vecna's Grasp" (line 190) where the remix says Sigil Penumbra; "a point of Heroic Inspiration" at lines 447, 454, 469 (2024 rule is a yes/no state); chapters 0.1 and 0.3 share a heading; six `voicecheck.py` TELLs (lines 286, 291, 294, 324, 344, 429).
- [ ] **Re-measure the `voicecheck.py` baseline** after one finished Vecna chapter exists (the numbers are Ember's, labelled provisional).
- [ ] **Draft voice profiles** one chapter at a time with user approval (`character-voices`).
- [ ] **Convert `docs/ember.css` and `docs/assets/`** to this campaign's look (scheduled in CLAUDE.md; untouched).
- [ ] **Check Foundry pins in `assemble.py`** (core 14.364, dnd5e 5.3.3) against the user's install.
- [ ] **Faction page skeleton** (`adventure-reloaded` File Type 8) is provisional; confirm its shape before writing the first faction page.
- [ ] **Verify `cr2-encounter-builder` has tier 3 and 4 rows** (levels 10 to 20). Planned, not checked.
- [ ] **Smoke-test the other five agents** (`prose-drafter`, `prose-polisher`, `journal-converter`, `encounter-builder`, and a full `rules-lookup` fetch). Only the host reachability for `rules-lookup` was tested.

---

## Warnings and Caveats

- **Agent registry may be stale.** The session listed the old Waterdeep agent descriptions after the files were rewritten. The two smoke tests therefore ran as general-purpose agents told to read the new agent files. A fresh session should load the new definitions, but this was not confirmed.
- **Example names in specs are illustrative.** Folder slugs such as `campaign/chapters/02-the-wizards-three/` and `a01-entry-hall.md` are placeholders. The target layout is a default, and no `campaign/chapters/` folder exists yet.
- **`vecna-voice` Section 8 examples are illustrative**, written for the skill, and labelled as such. Replace them with approved Vecna text.
- **Quotes inside the style skills come from Ember** (verbatim reference text such as Krafton and Helkas). They are not Vecna canon. The Ember zip is `01 - Ember.zip`.
- **`GM` still appears** in `dnd-adventure-converter` (intentional), in `md2html.py` and `viewer-template.html` (legacy `[GM]` tokens), and the block type stays `gamemaster`. Do not "fix" those.
- **Grep false positives:** "sharper" matches "harper" in `dnd-adventure-text` and `boss-design`; "matches" matches "Ches". Neither is a Waterdeep leftover.
- **`settings.json` and merging.** This session first removed `mcp__github__merge_pull_request` from the allow list, then restored it at the user's instruction ("Restore it"), because CLAUDE.md has Claude merge its own pull requests. The model pins stay removed. The restore and the widened PR rule were merged in a follow-up pull request.
- **Default branch is `claude/new-session-vrhhwr`**, not `main`. The Pages workflow triggers on `main` or `master`, so it will not fire on this repo until that is settled.

---

## Where to Start Next Session

Read `CLAUDE.md`, then `.claude/skills/vecna-voice/references/vecna-facts.md` (the facts sheet and open gaps), then this file's Outstanding Work, then `session 1 handoff.md` for the gazetteer and `drafts/` that the converted skills have not yet been applied to. The safest first step is the `code-review` pass on the branch, followed by asking the user to rule on the Known Gaps. Drafting any chapter requires an agreed outline first, and the next skill to load for content is `adventure-reloaded`. Do not start a chapter unprompted.
