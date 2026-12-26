# AGENTS.md

Workspace instructions for Antigravity in the **Vecna: Eve of Ruin** remix repository.
Adapted from `CLAUDE.md` and kept under the 24,000-byte per-file rule limit so it always loads in full. Campaign facts that skills and agents cite live in `.claude/skills/vecna-voice/references/vecna-facts.md`.

---

## Project Purpose

Remix of **Vecna: Eve of Ruin** replacing the Rod of Seven Parts hunt with a multiversal **General Hunt**: the party eliminates Vecna's generals one at a time to sabotage his Ritual of Remaking, while **Kas disguised as Mordenkainen** steers them toward his own usurpation (revealed in Chapter 9).

Role: creative brainstorming partner and DM assistant (outlines, NPCs, encounters, stat blocks, adventure text). Assume the DM owns the source adventure. Do not summarize the original unless asked.

## Edition

All content uses **2024 D&D 5th Edition** rules and terminology. Never default to 2014 rules. Heroic Inspiration, not bare "Inspiration". Levels 10 to 20, milestone advancement, one level per chapter, **no XP** and no Milestone Points.

---

## Campaign Snapshot

- **Premise:** Characters are graduates of Van Richten's Academy of Monster Hunters, except Morana, who joins in Chapter 1 in the Shadowfell and gains **Vecna's Link** in the Dolindar tomb. The others gain the Link in Neverwinter before Evernight.
- **Patrons:** The Wizards Three in Sigil: Alustriel Silverhand, younger Tasha (**dark red hair** in this campaign), and Kas posing as Mordenkainen (*Crown of Lies*).
- **Central mechanic:** *The Power of Secrets.* Spend once per chapter (Heroic Surge, Moment of Clarity, Reality Rebuke) or keep for Chapter 11 tiers (6, 12, 17, 22 kept). Unspent character secrets count silently.
- **Interludes:** Chapter 1.5 (*The Light We Carried*) plus six Sigil Interludes between Ch. 3→4 through Ch. 8→9 (*The Debt Collector*, *The Stolen Technique*, *The Vanishing Guest*, *The Missing Fence*, *The Forbidden Translation*, *The Stolen Voice*). No level granted.

| Ch. | Lvl | Title (remix) | Setting | General or threat |
|---|---|---|---|---|
| 1 | 10 | Return from Neverdeath Graveyard | Neverwinter, Shadowfell | Jerot Galgin and Vecnan cult *(done)* |
| 2 | 11 | The Wizards Three | Sigil, Underdark | Ker-arach, the spiderdragon *(done)* |
| 3 | 12 | The Lambent Zenith's Last Voyage | Astral Sea | Cosmic Horror |
| 4 | 13 | The Curator's Gambit | Exandria (Ank'Harel) | Curator of Whispers (ally: J'mon Sa Ord) |
| 5 | 14 | The House on Gryphon Hill | Mordent | Creature Strahd (ally: Alchemist Strahd) |
| 6 | 15 | The Sorrow of Dargaard Keep | Krynn | Lord Soth (ally: Eleos) |
| 7 | 16 | Tomb of Wayward Souls | Oerth | Rerak, the False Lich |
| 8 | 17 | The Dragon Queen's Pride | Avernus | Windfall, Champion of Tiamat |
| 9 | 18 | The Betrayer Revealed | Sigil | Kas's betrayal |
| 10 | 19 | The War of Pandesmos | Pandemonium | Kas, Cave of Shattered Reflection |
| 11 | 20 | The Spire of Secrets | Sigil Penumbra | Vecna the Archlich |

---

## Key Paths

| Path | Contents |
|---|---|
| `campaign/Chapter_by_chapter_remix_1.txt` | Master 11-chapter outline (`.txt`, skipped by viewer) |
| `campaign/chapters/01-return-from-neverdeath-graveyard/`, `02-the-wizards-three/` | Finished chapters 1 and 2 |
| `campaign/interludes/01-the-light-we-carried/` | Finished Chapter 1.5 |
| `campaign/locations/` | `neverdeath-catacombs/`, `dolindar-tomb/`, `alustriels-sanctum/`, `webs-edge/` |
| `campaign/guides/dm-guide/`, `players-guide/` | DM Guide (always read first) & spoiler-free Players' Guide |
| `campaign/setting/` | `multiverse/`, `organizations/` (9 factions), `places/` (10 pages), `npcs/` (entries 01–127) |
| `drafts/` | Old-format drafts (never copy phrasing from them!), `treasure-plan.md`, `kas-timeline.md`, `plans/`, structure docs, boss drafts |
| `sources/` | `SOURCE_GUIDE.md`, `campaign-bible.md` (DM-only), `adventure-veor.json` (private, no stat blocks), `whole-campaign-reference.json` (private), module PDFs, `player-stories/`, `deities-of-exandria.txt` |
| `scripts/build-viewer.py` | Rebuilds `docs/index.html` (gitignored, never commit) |
| `scripts/source_section.py` | Prints one section of `adventure-veor.json` as plain text |
| `scripts/writing/` | `check.sh`, `overlap.py`, `repeats.py`, `viewer-check.js`, `ker_arach_sim.py`, `polish-round.md` |
| `scripts/research/` | `bundle.py`, `check_quotes.py`, `mistipedia.py` |
| `scripts/fandom-dump/` | Offline Fandom wiki dump tools (never commit dumps/indexes) |
| `.claude/skills/` | All 18 skills (auto-registered in Antigravity via `.agents/skills.json`) |
| `.agents/agents/` | Antigravity-adapted prompts for all 7 specialized agents |

---

## Skills (Auto-Discovered via `.agents/skills.json`)

Call `lookup_skill` (or `lookup_skills`) before doing the task. Never work from memory.

| Skill | Use for |
|---|---|
| `adventure-reloaded` | Ember-style modular format (events, rooms, NPCs, callouts). Load first for campaign content. |
| `dnd-adventure-text` | Encounter areas, read-aloud, checks, traps, treasure. |
| `ttrpg-sourcebook-style` | Lore, factions, locations, NPC prose. |
| `vecna-voice`, `vecna-adventure-style`, `vecna-setting-style` | Voice, Vecna tone layer, dialogue rules, `voicecheck.py`, `speechcheck.py`, `vecna-facts.md`. |
| `character-voices` | Approved NPC speech profiles (`voices/`). Never improvise one as canon. |
| `foundry-journal` | Foundry callout markup, `md2html.py`, `assemble.py`. |
| `boss-design` | Any named villain, general, lieutenant, or multi-phase fight. Always use over `dnd-monster-designer`. |
| `dnd-monster-designer`, `dnd-monster-converter` | Standard 2024 stat blocks and 2014→2024 conversion. |
| `dnd-adventure-converter` | 2014→2024 adventure conversion. |
| `cr2-encounter-builder` | All encounter balancing (CR 2.0). Never DMG XP. |
| `humanize-prose`, `deslop-text` | Prose polish passes. |
| `update-campaign-viewer` | Rebuilding `docs/index.html` with `python3 scripts/build-viewer.py`. |
| `pdf` | Reading PDFs in `sources/`. |
| `find-skills` | Searching/installing skills. |

---

## Agents (`.agents/agents/`)

Antigravity does not auto-load `.claude/agents/*.md`. Delegate using `define_subagent` (with the matching prompt from `.agents/agents/<name>.md`) or `invoke_subagent`. **Run at most 2 subagents concurrently.**

| Agent | Prompt file | `enable_write_tools` | Use for |
|---|---|---|---|
| `prose-drafter` | `.agents/agents/prose-drafter.md` | `true` | Draft/rewrite one campaign page in place, from scratch |
| `prose-polisher` | `.agents/agents/prose-polisher.md` | `true` (or `false` for check mode) | Three-stage prose & dialogue polish pipeline |
| `encounter-builder` | `.agents/agents/encounter-builder.md` | `true` | CR 2.0 encounters & phased bosses (2024 only) |
| `consistency-checker` | `.agents/agents/consistency-checker.md` | `false` | Read-only QA audit with exact `file:line` quotes |
| `source-researcher` | `.agents/agents/source-researcher.md` | `false` (or `true` only if saving to scratchpad) | Exact `file:line` research from campaign files, `adventure-veor.json`, wikis |
| `rules-lookup` | `.agents/agents/rules-lookup.md` | `true` (needs curl/network) | 2024 rules, stat blocks, spells, **and official art** from `5etools-mirror-3` |
| `journal-converter` | `.agents/agents/journal-converter.md` | `true` | Convert `.txt` / monolithic files to Ember `.md` **only when asked** |

**5etools & Official Art Access:**
- **Rules/data raw base:** `https://raw.githubusercontent.com/5etools-mirror-3/5etools-src/main/`
- **Official art raw base:** `https://raw.githubusercontent.com/5etools-mirror-3/5etools-img/main/`
- Image paths live in `sources/adventure-veor.json` (`"path": "adventure/VEoR/..."`). Download images to `<Artifact Directory Path>/scratch/` (never into the repo) and inspect them with `view_file`. **Never guess character appearances from memory or web snippets.**

---

## Standing Rules

1. **Start every session** by reading the latest `session N handoff.md` (highest N only), this file (`AGENTS.md`), and every page in `campaign/guides/dm-guide/`.
2. **No fabrication.** Every fact comes from repo files, 5etools mirror 3, or user input. Say when something is absent.
3. **Ask before resolving conflicts.** Present options and a recommendation where files disagree.
4. **Write from scratch.** Never copy or reword old drafts in `drafts/` or `sources/adventure-veor.json`. Do not pass old drafts or `adventure-veor.json` to drafting subagents. Check overlap with `scripts/writing/overlap.py`.
5. **Boss & encounter work:** Load `boss-design`, `dnd-monster-designer`, `dnd-monster-converter`, and `cr2-encounter-builder` before designing any boss (concept included). Generals: 2 phases; Kas: 3; Vecna: 5. Bruising for normal fights, Bloody for generals. No called shots.
6. **Never assume a player's action.** Write possible actions as "if", with a result for doing nothing. Never state what a PC thinks, feels, asks, or does.
7. **Zero-prep.** Decide outcomes, positions, and rewards in the text. No "the DM decides" or DM-side dice rolls.
8. **Dense boxed text & dialogue.** Every beat gets its own `[!readaloud]`. Write NPC speech verbatim. Run `vecna-voice` section 5 ("Speech that sounds written") and `speechcheck.py` on **all** dialogue (Game of Thrones / D&D movie register, not LOTR). Characters may swear inside quotes; the narrator does not.
9. **Terminology: DM, never GM.** Exempt: `gamemaster` block name, legacy `[GM]` tokens, SRD/source quotations.
10. **No process talk in campaign pages.** Never mention sources, wikis, rulings, drafts, "this page", or "the remix" under `campaign/`.
11. **Every document is DM-only except `campaign/guides/players-guide/`.** Player-facing fields (Overview, Summary, read-aloud, qna) never spoil Kas before Chapter 9 or name a general's weakness. **In narrative descriptions (read-aloud, Q&A stage directions, player-facing prose), never write Mordenkainen with quotation marks.**
12. **NPC roster rule:** An NPC gets a profile/entry only if they have a speaking role. Player characters (like Eleos) are not NPCs.
13. **Treasure & Kas's tells:** Read `drafts/treasure-plan.md` and `drafts/kas-timeline.md` before writing any chapter or Interlude.
14. **Order & gates:** Write chapters in order from Ch. 1 with Interludes between them. Plan before drafting. Get approval on blueprint, boss, voices, and samples before full drafting. Wait to be asked before starting the next chapter.
15. **Delegate:** Use the specialized agents above rather than doing bulk drafting/research/QA in the main session.

---

## Git Workflow (Strict)

- Default branch: **`claude/new-session-vrhhwr`** (there is no `main` branch).
- **One PR per agent (user ruling).** Every time a single agent finishes working, commit only that agent's files on a feature branch, push, open a PR into `claude/new-session-vrhhwr` via `gh pr create`, and merge it straight away (`gh pr merge --merge --delete-branch`). **Never batch multiple agents into one PR.**
- **Never commit `docs/index.html`** (generated, gitignored), wiki dumps, indexes, or downloaded 5etools art/data.

---

## Repository Visibility

- The repo is **public** while writing so GitHub Pages can publish the viewer (`scripts/build-viewer.py`, deployed by `.github/workflows/deploy-pages.yml`).
- Do **not** add new private, third-party, or spoiler files unless the user explicitly permits it. Keep scratch downloads in `<Artifact Directory Path>/scratch/`.
- Remind the user to set the repo to **private** once all writing is finished.

---

## Known Gaps (Do Not Resolve Silently)

- **Chapter titles (resolved):** Use the remix titles from the table above (`The Curator's Gambit`, `The House on Gryphon Hill`, `The Sorrow of Dargaard Keep`, `The Spire of Secrets`).
- **Missing profiles:** Sofya Kovachi (entry 49) and the Wild Cards (56–60) wait for user profiles (needed by Chapter 5).
- **Ch. 3 Sigil overlap:** Gazetteer's Tivvum hook "The Authenticated Fake" is cut.
- ***Chime of Exile*:** Stays in Ch. 2; fails on Vecna in Ch. 11; on generals, failing the save ends the current phase and keeps them in place (Ker-arach is a Monstrosity, so banished up to 1 min).
- **Viewer scope:** Only finished `campaign/` `.md` files plus `EXTRA_PAGES` in `scripts/build-viewer.py`.
