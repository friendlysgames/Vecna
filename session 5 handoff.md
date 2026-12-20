# Session 5 Handoff
**Date:** 2026-12-20
**Status:** Ready to continue. Every NPC with a speaking role in Chapters 1 to 3, 7 to 11 and Sigil has a profile, an entry and an approved voice. Chapters 4 to 6 are deliberately not started.

---

## What Was Done

The NPC profiles file was recalibrated to the NPCs the campaign actually has, and 93 Setting Guide NPC entries (`campaign/setting/npcs/01` to `93`) were written, polished, consistency-checked and merged, each carrying its NPC's approved voice. The work ran chapter by chapter: Chapters 1 to 3, 7, 8, 9, 10 and 11, then Vecna (three registers, including a writing voice), then the 13-person Sigil cast. Kas's two entries were merged into one. The Sigil page, the gazetteer and the Sigil side-quest draft were then rewritten to match the entries, and the open rulings from the whole session were applied and recorded on the facts sheet.

---

## Changes Made

### Files Created
| File | Purpose |
|------|---------|
| `campaign/setting/npcs/01` to `93` (93 files) | One DM-only entry per speaking NPC: Ch1 (01-10), Ch2 (11-19), Ch3 (20-33), Ch7 (34-41), Ch8 (42-59), Ch9 Velgar (60), Ch10 (61-72), Vecna (73), Ch11 cast (74-80), Sigil cast (81-93). Kas is 13, Tivvum 20, Velgar 60 |
| `.claude/skills/character-voices/voices/ch01`, `ch02`, `ch03`, `ch07` to `ch11`, `sigil-the-city-of-doors.md` | Approved voice docs; the README lists them |
| `sources/player-stories/` | Private: Daelilah's Survivor's Debt story and Rudolph's Infernal Contract account (the user supplied both) |
| `scripts/research/mistipedia.py` | Fetcher for Mistipedia, the Ravenloft wiki (rate-limited) |
| `npc-entry-fixes.md` | The Chapter 1 and 2 entry fix list, to apply when those chapters are rewritten |

### Files Modified
| File | What changed |
|------|-------------|
| `campaign/Vecna__Eve_of_Ruin_Remix_-_NPC_Profiles.txt` (CRLF, 1,003 lines) | Recalibrated: sections for Chapters 1-3, 7-11 and a new "Sigil: The City of Doors" section. The Chapter 4 to 6 sections are stale |
| `.claude/skills/vecna-voice/references/vecna-facts.md` | Roster per chapter and every ruling of this session (read its Chapter 8 to 11, "Sigil cast", "Open-item rulings" and "Further rulings" bullets first) |
| `campaign/guides/dm-guide/06, 07, 09, 18` and `players-guide/05` | Daelilah's secret rewritten to her player's story; Oganath made Rudolph's contract; DM 09: Vecna learns of the Link only after his return; Anya met Mordenkainen "once as a child" (18) |
| `campaign/setting/multiverse/11-sigil-the-city-of-doors.md` | Places and people by ward, 12 factions, the Penumbra's three districts, the siege note |
| `campaign/setting/places/08-the-red-belvedere.md` | Sanctioned-bout and pit-master exceptions to the house rules; Soul Coin rates |
| `campaign/Sigil_Gazetteer__The_City_of_Doors.txt`, `drafts/sigil-side-quests.md` | Reconciled with the Sigil entries (planning documents; mechanics kept) |
| `CLAUDE.md`, `.claude/skills/character-voices/SKILL.md` and `voices/README.md` | "Approved voices for Chapters 1 to 3, 7 to 11 and the Sigil cast"; Known Gaps updated |

### Files Deleted
| File | Reason |
|------|--------|
| `13-kas-muse.md` | Merged into `13-kas.md` (a single entry of about 3,550 words) |

About 260 commits since the session 4 handoff, merged through pull requests (one per agent).

---

## Key Decisions

### The Kas merge and the Chapter 10 war
**Decision:** One Kas entry. Chapter 10 has THREE armies (Kas's Ambush Force, Vecna's Last Guard, and Lolth's forces under the balor Camlash at Hurricane Tower); Miska is cut and Lolth is not Vecna's ally. The spyder-fiend officers serve Kas and get no entries.
> "We will rewrite everything eventually, don't worry. Just keep a facts sheet." — User, this session (on the stale two-army pages)

### Vecna meets the party at the end of Chapter 10
**Decision:** The party defeats Kas at the Victor's Throne; the Hand and the Eye awaken and overwrite him, so Vecna rises in his body, thanks the party and leaves for Sigil. The finale reimagines *Die, Vecna, Die!* as mood only; only the chorus voice carries over.
> "I meant as vibes btw, not events" — User, this session

### Vecna's three voices
**Decision:** Whisper (end of Chapter 10), chorus (Chapter 11), and a writing register (orders to generals, margin notes, unbidden text, Link texts) with three marks on every page: three numbered propositions with "It follows", the closing line "Let it stand.", and a struck word with the true one beside it. Vecna is unaware of the Link until his return; the network the Link attunes to writes in the style he built.

### Alignments follow stat blocks
**Decision:** Each NPC's alignment on the Identity line comes from the 5etools stat block; published NPCs keep their published alignment (Sril, Newmy, Shemeshka, Fall-from-Grace).
> "you can check alignment by looking at the statblocks from 5etools. This is true of every npc." — User, this session

### Player secrets
**Decision:** Oganath made Rudolph's contract (his entry says Rudolph took him for a "minor devil"); Daelilah's Survivor's Debt is the months-ago mercenary band, a cloaked figure and "I saved your life. A debt is owed." Kas's fixed Chapter 9 line: "I saw potential in you when you were nothing but a frightened girl bleeding among the dead. I saved you. Now, help me save the multiverse from a true tyrant."

### Mordenkainen
**Decision:** Mordenkainen (the real man and the face Kas copies) is a bald man in his late forties with a waxed mustache and a pointed goatee streaked with gray, earring, red-stone clasp. He lives on Oerth with a research residence in Avernus. His greatest rival Iggwilv is the Witch Queen the younger Tasha will become. Anya met him once as a child; he greets her by name.
> "Mordenkainen is both bald in his late 40s, with a streaked beard" — User, this session

### Sigil
**Decision:** Thirteen Sigil entries (81-93). Planescape canon wins for published names (Shemeshka a rakshasa, Ruskin a female tiefling of the Incanterium, Factol Faith leads the Harmonium after Sarin's death, Rhys leads the Transcendent Order); canon wards (Festhall and Hall of Speakers in the Clerk's Ward, Gymnasium in the Guildhall, Wayfarer in the Lower Ward). Fall-from-Grace enters "as the gazetteer has her"; no game is named on any page.

### Open items ruled in the final round
Malaina visits Velgar in Chapter 9; "minor devil" stays; Guardians and Spirit Lights are neutral; Kas meets the party at the Cave entrance and falls at the Victor's Throne with no sword (the Torment's Sword of Kas is the real one); Ruskin's keys cost 500, 2,000 or 5,000 gp; Alustriel and Fall-from-Grace are old acquaintances; the Torv- names stay with a table note; the campaign's Keeping Secrets table governs Chapter 11.

---

## Rules and Instructions

These must be respected in all future sessions.

- **Every document is DM-only except the Players' Guide.** > "the documents are for the DM only except for the players guide" — User, session 5. Entries state secrets plainly.
- **NPC roster rule:** only speaking roles get a profile and an entry; a player character (Eleos) is not an NPC.
- **Workflow per batch:** research first (local files, wiki bundles, Mistipedia, `source-researcher`), ask the roster and design questions, brief `prose-drafter` agents (up to 5 at once), then voicecheck and greps, one PR per agent merged straight away, `prose-polisher`, `consistency-checker`, apply the clear fixes, show the voices, assemble the voice doc only after approval.
- **Ask only what the files cannot settle.** The user rejected a question whose own default was "leave it to the chapter" and rejected asking whether two characters are linked when the entry already says so. Give the full open-items list at once, never in pieces. Read the existing entries before asking.
- **Question tool:** at most four questions per call; use as many calls as needed.
- **Swearing means vulgarity, not oaths** (profanity inside quotation marks; narrator never swears).
- **No process talk on campaign pages;** no em-dashes; "DM", never "GM"; no "lich-god" in narrator voice; campaign year 1517 DR with no wiki dates; Inspirations are film, TV and book characters only.
- **The Lady of Pain's "ward" is warding magic against gods;** the Lady's Ward is named for statues of powerful women.
- **Never invent a background for a published character without researching canon first;** list every invention under "Invented" in the reply, never on the page.
- **Private material is never committed:** research bundles, fetched wiki text, old-module texts, `sources/` stays private. Never name an old module on a page.
- **PRs:** open every PR with `gh api` REST (porcelain `gh pr` is refused), merge it immediately, one per agent. Never commit `docs/index.html`.

---

## Problems Solved

- **Flaky PR creation:** GitHub intermittently returned empty JSON or 404 on merge; the helper retried up to five times. The helper script lived in the scratchpad (`pr2.sh`) and is gone with it; recreate the loop around `gh api -X POST repos/.../pulls` and `.../merge`.
- **CRLF profiles file:** edited only with Python `open(..., newline='')`; the line count equals the CR count after every splice (check with `file` and a byte count).
- **`bundle.py` wrote to `/tmp`** when `SCRATCH` was unset; always export it first.
- **Alignment gaps:** about 24 entries lacked one; added from the downloaded 5etools bestiary.

---

## Outstanding Work

- [ ] Chapters 4 to 6 NPC entries, profiles and voices (the Curator of Whispers, J'mon Sa Ord, Jamil A'alithiya, Ayira Maydak, the two Strahds, Sofya Kovachi, Soth, Caradoc, Leedara) — skipped because those chapters are being fully rewritten; the Chapter 4 to 6 sections of the profiles file are stale.
- [ ] Apply `npc-entry-fixes.md` to the Chapter 1 and 2 entries, including Alustriel's wording on the Chime (the facts sheet has her offering it) — deferred to the rewrite.
- [ ] Remove "Tower Arcane" and arcanaloth references from `drafts/chapter-3-the-lambent-zeniths-last-voyage.md` (the Incanterium replaces them) — deferred to the Chapter 3 rewrite.
- [ ] Rewrite the two-army pages (`places/09-pandesmos.md`, `10-vecnas-grasp.md`, `organizations/08`, `09`, `10`, DM Guide 10) to three armies — user declined it for now.
- [ ] Chapter journals for all eleven chapters (`campaign/chapters/` does not exist yet); the chapters own mechanics, DCs and timers that the entries deliberately omit (the Penumbra's twelve hours, spell failure and no teleporting; Oganath's price; the Forgetter's and the guardians' statistics).
- [ ] Vecna's writing register has no page for Chapters 9, 10 or 11 and no Link text after Chapter 10; Chapters 4 to 6 documents may move when those chapters are rewritten.
- [ ] The gazetteer still has em-dashes inside sentences the reconciliation did not rewrite.
- [ ] The viewer CSS is still Ember's and is to be changed to fit this campaign (`docs/ember.css`).

---

## Warnings and Caveats

- **The scratchpad is gone with the session:** research notes (`research/*.md`), briefs, canon files, voice drafts, wiki bundles and the downloaded bestiary were never committed. Entries, profiles, voice docs and the facts sheet are in git. Redownload the 5etools bestiary from the 5etools-mirror-3 repository if alignments need checking again.
- **Inventions on the entries are flagged only in session replies,** not on pages: the planetar's oath, the Forgetter's origin, the Echo's knowledge that it is an echo, the erinyes' history, the Sphinx's vault, Chirper's flock, Fall-from-Grace's backstory, the Wayfarer's split (Riaen Blackhome keeps the taproom, Bennis the floors above). Treat them as the campaign's own.
- **The Penumbra, the Oracle Engine and the Sphinx's riddle** come from the user's earlier write-up and have no published backing.
- **Unit-447 and the Torv- names:** Unit-447 shares a style with a published rogue modron (Unit 87), and Torven Goldwright and Torvin Shadowmantle are near-identical; the user chose to keep all three, with a table note on the two Torv- entries.
- **Voice docs carry sample lines that are not facts;** fixed lines are the published or earlier-write-up lines, tidied.

---

## Where to Start Next Session

Read `CLAUDE.md`, then the facts sheet `.claude/skills/vecna-voice/references/vecna-facts.md` (especially its latest ruling bullets). Nothing is half-done. The next step is whatever the user picks: Chapters 4 to 6 once they are rewritten (the workflow above applies unchanged), the chapter journals, or the deferred fixes in Outstanding Work. Do not start any of them unprompted.
