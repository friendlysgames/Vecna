# CLAUDE.md

> **Status: basic first draft.** The tooling in `.claude/` was imported from the Waterdeep campaign repo and has not been adapted to this campaign yet. Rules below marked *provisional* are defaults to confirm or replace.

---

## Project Purpose

This is a campaign design workspace for a remix of **Vecna: Eve of Ruin**. The remix replaces the original artifact hunt with a multiversal **General Hunt**: the party eliminates Vecna's most powerful generals one at a time to sabotage his Ritual of Remaking, while a patron they trust, Kas disguised as Mordenkainen, manipulates them toward his own usurpation.

The primary role here is creative brainstorming partner and DM assistant: outlines, NPCs, encounters, stat blocks and adventure text. Assume the DM owns the source adventure and knows it. Do not summarize the original unless asked. Focus on remix, improvement and original design.

---

## Edition

All content uses **2024 D&D 5th Edition** rules and terminology. Never default to 2014 rules.

---

## Campaign Snapshot

- **Levels:** 10 to 20, milestone advancement, one level per chapter.
- **Premise:** Characters are graduates of Van Richten's Academy of Monster Hunters. A Vecnan ritual in Neverwinter gives them **Vecna's Link**, which guides them to each general and lets them bypass the protections around them.
- **Patrons:** The Wizards Three in Sigil: Alustriel Silverhand, Tasha, and **Kas posing as Mordenkainen** (revealed in Chapter 9).
- **Central mechanic:** *The Power of Secrets.* Secrets learned in play can be spent for a one-time effect, or kept for a cumulative bonus against Vecna in Chapter 11.

| Ch. | Level | Title (per outline) | Setting | General or threat |
|---|---|---|---|---|
| 1 | 10 | Return from Neverdeath Graveyard | Neverwinter, Shadowfell | Jerot Galgin and the Vecnan cult |
| 2 | 11 | The Wizards Three | Sigil, Underdark | Ker-arach, the spiderdragon |
| 3 | 12 | The Lambent Zenith's Last Voyage | Astral Sea | Cosmic Horror |
| 4 | 13 | The Ruined Colossus | Exandria (Ank'harel) | Curator of Whispers (ally: J'mon Sa Ord) |
| 5 | 14 | Death House (The House on Gryphon Hill) | Mordent | Creature Strahd (ally: Alchemist Strahd) |
| 6 | 15 | Night of Blue Fire (Dargaard Keep) | Krynn | Lord Soth (ally: Eleos) |
| 7 | 16 | Tomb of Wayward Souls | Oerth | Rerak, the False Lich |
| 8 | 17 | The Dragon Queen's Pride | Avernus | Windfall, Champion of Tiamat |
| 9 | 18 | The Betrayer Revealed | Sigil | Kas's betrayal |
| 10 | 19 | The War of Pandesmos | Pandemonium | Kas, at the Cave of Shattered Reflection |
| 11 | 20 | Eve of Ruin (Sigil) | Sigil Penumbra | Vecna the Archlich |

---

## Workspace Structure

| Path | Contents |
|---|---|
| `campaign/Chapter_by_chapter_remix_1.txt` | The 11-chapter outline. Treat as the master plot. |
| `campaign/1._Introduction.md` | Chapters 0.1 to 0.3: Session 0, character flaws, bonds and secrets, the multiverse primer, factions, history timeline, Vecna's roleplaying notes, adventure summary, Vecna's Link, the Power of Secrets. |
| `campaign/Vecna__Eve_of_Ruin_Remix_-_NPC_Profiles.txt` | NPC profiles in the Roleplaying Information / Character Information format. |
| `campaign/Sigil_Gazetteer__The_City_of_Doors.txt` | Planning draft: Sigil's six wards, seven key locations with services, prices, NPC profiles and quest hooks, three faction headquarters, two Important NPCs, and a d12 random encounter table. Foundry-style HTML (`fvtt advice` callouts, `narrative` divs), not markdown. |
| `drafts/` | Earlier written chapters in the old standard adventure format, kept for later conversion to Ember style: `chapter-1-return-from-neverdeath-graveyard.md`, `chapter-2-the-wizards-three.md`, `chapter-3-the-lambent-zeniths-last-voyage.md` and `sigil-side-quests.md` (six side quests built on the gazetteer). Outside `campaign/` on purpose, so the viewer skips them. |
| `01 - Ember.zip` | The Ember export, the structural and voice reference for page layout. Extract it to the scratchpad before using it: `unzip -q "01 - Ember.zip" -d <scratchpad>/ember`. |
| `.claude/skills/` | 16 skills, imported from Waterdeep. See below. |
| `.claude/agents/` | 7 agents, imported from Waterdeep. See below. |
| `scripts/build-viewer.py`, `docs/`, `.github/workflows/deploy-pages.yml` | The campaign viewer and its GitHub Pages deploy. See below. |

`sources/` holds the published adventure JSON and `sources/SOURCE_GUIDE.md`, which maps it. Read the guide before working from the source. Remix planning drafts such as the Sigil gazetteer live in `campaign/` as `.txt`, not in `sources/`.

---

## Known Gaps and Inconsistencies

Resolve these before treating the files as final. Do not silently pick a side.

- **Chapter titles differ between files.** Chapter 4 is "The Ruined Colossus" (outline) vs "The Curator's Gambit" (introduction). Chapter 6 is "Night of Blue Fire" vs "The Sorrow of Dargaard Keep". Chapter 11 is "Eve of Ruin" vs "The Spire of Secrets".
- **NPC profiles are incomplete.** None exist for Chapter 9. The Chapter 5 section says the Strahd profiles are "in the previous document", which is not in the repo.
- **Sigil gazetteer** (`campaign/Sigil_Gazetteer__The_City_of_Doors.txt`) is a draft and has not been checked against the other files.
  - Its Planescape factions (Harmonium, Mercykillers, Dustmen, Fraternity of Order, Society of Sensation, Athar, Xaositects, Believers of the Source) do not appear in `1._Introduction.md` or the outline.
  - Its "Running Sigil" callout cites "Magic in the Sanctum" in Chapter 2. The Chapter 2 draft (`drafts/chapter-2-the-wizards-three.md`, line 141) has those rules under the heading "Magic in Sigil". Pick one name and fix the citation.
  - Shemeshka's reward is information about "one of Vecna's generals". That overlaps what Vecna's Link already does, so decide what it should give instead.
  - Its wards are not tied to the Chapter 11 "Sigil Penumbra" (distorted districts built from Vecna's stolen secrets). Decide whether the Penumbra reuses them.
- **Drafts in `drafts/`** are old-format, unchecked chapters. Known overlaps and open items:
  - Chapter 3's Sigil section (Torvin Shadowmantle accuses Tivvum of a forged wand, forger Mirelle in Sootfall Alley) duplicates the gazetteer's Tivvum hook "The Authenticated Fake". Keep one.
  - `sigil-side-quests.md` repeats the gazetteer's other six hooks and has the same Shemeshka reward (a tip about "one of his generals"). It also assumes the Cobalt Soul and Alustriel as faction hand-offs.
  - The Chapter 2 and Chapter 3 drafts already use the General Hunt premise, so the "rod" in the source guide does not apply to them. Chapter 2 introduces a *Chime of Exile* as Kas's banishment device.
- **Viewer scope (decided).** The viewer shows only finished campaign content, currently just `1._Introduction.md`. Planning documents (the chapter outline and NPC profiles) stay out of it. They are `.txt`, which the viewer ignores. If one is ever converted to `.md` under `campaign/`, it would start appearing, so keep planning documents out of `campaign/` or as `.txt`.

---

## Skills

All skill files live in `.claude/skills/`. Load a skill before doing its task; never work from memory for these. **They were written for the Waterdeep campaign.** Names, factions, sample text and some rules inside them refer to Waterdeep, and `character-voices/voices/` holds Waterdeep NPC profiles. Treat that content as placeholder until it is replaced.

| Skill | Use for |
|---|---|
| `adventure-reloaded` | Ember-style modular format: quest journals, event pages, keyed rooms, callouts, Milestone Points. Load first for any campaign content task. |
| `dnd-adventure-text` | Adventure prose: encounter areas, read-aloud, checks, traps, treasure. |
| `ttrpg-sourcebook-style` | Lore, factions, locations and NPC prose. |
| `ember-voice`, `ember-adventure-style`, `ember-setting-style` | The Ember writing voice. `ember-voice` has a `voicecheck.py` checker. |
| `character-voices` | NPC speech profiles. Needs Vecna content. |
| `foundry-journal` | Foundry callout markup and the `md2html.py` and `assemble.py` conversion scripts. |
| `boss-design` | Any named villain, general, lieutenant or multi-phase fight. Always use over `dnd-monster-designer`. |
| `dnd-monster-designer`, `dnd-monster-converter` | Standard 2024 stat blocks. |
| `dnd-adventure-converter` | 2014 to 2024 conversion. |
| `cr2-encounter-builder` | All encounter balancing (CR 2.0). Never the DMG XP system. |
| `humanize-prose`, `deslop-text` | Prose polish passes. |
| `update-campaign-viewer` | Rebuilding the viewer. Written for Windows PowerShell and an Artifact publish; see the viewer section. |

`no-ai-slop`, referenced by the Waterdeep rules, was a global skill there and is not in this repo.

## Agents

Defined in `.claude/agents/`: `source-researcher`, `consistency-checker`, `encounter-builder`, `prose-drafter`, `prose-polisher`, `journal-converter`, `rules-lookup`. Their prompts name Waterdeep files, factions and rules and need adapting before they are reliable here. `source-researcher` and `consistency-checker` return exact quotes with file and line; reject reports that only paraphrase.

---

## Campaign Viewer

`scripts/build-viewer.py` reads every `.md` file under `campaign/` (skipping `campaign/structure/`), converts callouts to Foundry-style HTML with `foundry-journal/scripts/md2html.py`, and writes `docs/index.html` from the template in `.claude/skills/update-campaign-viewer/references/viewer-template.html`. Styling is `docs/ember.css` plus `docs/assets/`, which is still the Ember look. **The CSS is to be changed later to fit this campaign.**

`.github/workflows/deploy-pages.yml` rebuilds the viewer and deploys `docs/` to GitHub Pages on every push to `main` or `master` that touches `campaign/**`, `docs/**`, the template or the build script. `docs/index.html` is generated and gitignored. Never hand-edit it. GitHub Pages must be set to the "GitHub Actions" source in the repository settings before the first deploy works.

---

## Standing Rules (provisional)

- **No fabrication.** Facts about the adventure come from the files in this repo or from material the user supplies. Say when something is not in the files.
- **Ask before resolving conflicts.** Where files disagree (see Known Gaps), present the options and a recommendation instead of choosing.
- **Boss and encounter work** goes through `boss-design` and `cr2-encounter-builder`.
- **Plan before drafting.** Agree an outline for a chapter or section before writing its prose.
- **Wait to be asked.** Finish the current task, then stop. Do not start the next chapter or section unprompted.
- **Output:** campaign documents are `.md` source files. Convert `.txt` sources to `.md` only when asked.

## Git

- Develop on the branch the session names. Commit with a message that says why the change was made.
- Do not open a pull request unless the user asks.
- Do not commit generated output (`docs/index.html`).
