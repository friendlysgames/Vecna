# Session 4 Handoff
**Date:** 2026-12-10
**Status:** Ready to continue. The setting guide is finished; nothing is half-done.

---

## What Was Done

The setting guide (`campaign/setting/`) was expanded from 21 stub pages to 34 finished pages: 14 in `multiverse/`, 10 in `organizations/` (the hub plus nine factions) and 10 new ones in `places/`. It ran as eight batches (A to H, in play order), each through the same pipeline: research bundles, `source-researcher` and `rules-lookup`, gate questions to the user, one `prose-drafter` per page, `voicecheck.py`, `prose-polisher`, a `consistency-checker` pass, one fixes PR, then a report. Every agent's output went into its own PR, merged straight away (pull requests up to #112 on `claude/new-session-vrhhwr`). This session also fixed guides, the outline and the NPC profiles where rulings required it, and recorded every ruling in `.claude/skills/vecna-voice/references/vecna-facts.md`, which is the source of truth for campaign facts.

---

## Changes Made

### Files Modified (35, in the main groups)
| File | What changed |
|------|-------------|
| `campaign/setting/multiverse/01` to `13` | Expanded from stubs into finished plane, world and hub pages |
| `campaign/setting/organizations/01` to `04` | Hub rewritten (nine factions); Wizards Three, Vecnan Cults and Cobalt Soul expanded |
| `campaign/guides/dm-guide/01, 08, 10, 12, 13, 18` | "lich-god" removed from the narrator's voice; Soth traveled the continent himself (08); Rerak/Acererak and Windfall wording (10, 18); the Link's blessing, permanence and Vecna's unawareness added (12) |
| `campaign/guides/players-guide/06-vecnas-link.md` | Added "The Blessing" section and removed "the god of secrets" as a plain description |
| `campaign/Chapter_by_chapter_remix_1.txt` | Rerak/Acererak and Windfall fixes; "lich-god" to "lich"; line 55 no longer says the Grasp became the Sigil Penumbra |
| `campaign/Vecna__Eve_of_Ruin_Remix_-_NPC_Profiles.txt` (CRLF) | Windfall she/her; Rerak "Guardian of the Tome"; Sangora profile replaced by Escher Belasco's |
| `campaign/Sigil_Gazetteer__The_City_of_Doors.txt` | Citation fixed to "Magic in Sigil" |
| `.claude/skills/vecna-voice/references/vecna-facts.md`, `adventure-reloaded`, `character-voices`, `vecna-setting-style`; `.claude/agents/consistency-checker.md`, `source-researcher.md`; `CLAUDE.md`; `sources/SOURCE_GUIDE.md` | Rulings recorded; File Type 9 gained "Characters of Interest"; the Link guardrail corrected; workspace table updated |

### Files Created
| File | Purpose |
|------|---------|
| `campaign/setting/places/01` to `10` | Neverwinter, Evernight, The Underdark and Web's Edge, Ank'Harel and Marquet, Mordent and Gryphon Hill, Dargaard Keep and Nightlund, The Isle of Serpents, The Red Belvedere, Pandesmos, Vecna's Grasp |
| `campaign/setting/organizations/07` to `10` | Van Richten's Academy, Lolth's Forces, The Ambush Force, Vecna's Last Guard |
| `campaign/setting/multiverse/14-domains-of-dread.md` | Domains of Dread page |
| `sources/whole-campaign-reference.json`, `sources/deities-of-exandria.txt` | Private reference material (never paste; the repo must stay private) |
| `scripts/fandom-dump/*`, `scripts/research/bundle.py`, `check_quotes.py` | Offline wiki research tooling |

### Files Deleted
| File | Reason |
|------|--------|
| `organizations/05-the-ulmist-inquisition.md`, `06-the-blue-fire-wardens.md` | Cut (user ruling); Soth's Legion and Forces of Tiamat renumbered 05 and 06 |
| `session 4 handoff.md` (an earlier draft) | Written without being asked; replaced by this file |

---

## Key Decisions

### Only Exandria's gods are shared
**Decision:** Vecna is the Whispered One, Lolth the Spider Queen, Tiamat the Scaled Tyrant (Takhisis on Krynn). Every other world's gods are simply themselves.
> "Not all gods are shared. The gods from Exandria are shared." — User, this session

### Chapter 7 and the "general"
**Decision:** Acererak is the true general but does not care about Vecna; he left the Tome of Lost Time with Rerak. No Secret of Making in Chapter 7. Acererak he/him.
> "Acererak is the true "general", but he doesn't really care about Vecna, which is why he left the tome with Rerak." — User, this session
> "Here canon wins." — User, this session

### Conflicting accounts are versions of one myth
> "So, the conflict is different versions of the same myth. The truth is in the History of the Multiverse." — User, this session

### Sigil, the no-gods rule and the Chime
**Decision:** Sigil floats above the Spire at the center of the Outlands. Vecna can enter because he is not a god yet. The Chime of Exile fails on Vecna and appears on no setting page.
> "he is not a god. Yet." and "The chime won't work on Vecna. Despair. Then, the Dark Powers reclaim him. It won't work on him because he has no home plane anymore." — User, this session

### No Sigil Penumbra page
> "Why are we including the penumbra in the setting guide???" — User, this session

### The campaign year is 1517 DR
**Decision:** Mount Hotenow erupted sixty-six years ago (1451 DR); the Wild Cards ended Strahd's rule twenty-six years ago (1491 DR). A "years ago" figure must be checked against 1517 DR first.
> "If I say specifically that the campaign year has been changed in multiple docs, why would you assume it hasn't?" — User, this session

### Chapter 10 and Vecna's plan
**Decision:** The party arrives on Carapace Ridge in Pandesmos; The Ambush Force (undead and mercenaries, led by Kas) fights Vecna's Last Guard (aberrations and constructs); the party reaches Vecna's Grasp, dismantles its three unrealities and meets Kas at the Cave of Shattered Reflection's entrance. Vecna's original plan was to do the ritual in the Grasp with what his generals supplied; the unrealities are his experiments. Kas struck him ahead of the party. After his defeat and return he improvises: he uses the Link to reach Sigil and retries his earlier attempt at godhood through the Spire. The ritual is woven in Chapter 11.
> "Chapter 10 will end with Vecna's Grasp." — User (session 3 handoff)
> "The shape of that chapter is completely right." — User, this session
> "chapter 11, eeedyat" — User, this session

### Vecna's Link
**Decision:** The Chapter 1 draft holds the mechanics (a blessing: Advantage on Wisdom (Insight) checks, *See Invisibility* once per Long Rest, permanent unless removed by powerful magic such as *Wish*). DM 12 and Players' Guide 06 now carry them. Setting pages point to **Vecna's Link** and do not restate them.
> "draft holds the actual mechanics" — User, this session

### Smaller rulings (all in the facts sheet)
- Evernight: the party lands in an open coffin in a grave pit. **Escher Belasco** (not Sangora) runs the Corpse Market. Waterdeep may be named as a Realms city.
- "a world on one of the multiverse's Material Planes" is correct; I had wrongly changed it. *"technically this is right"*
- Titles are "Krynn", "Oerth", "Avernus", "Faerûn" (no product-name parentheticals).
- Morana is not an Academy graduate; the party meets her in the Shadowfell in Chapter 1.
- The private-source overlap check found 81 short shared passages (longest 21 words). *"I don't see any issues with it."*

---

## Rules and Instructions

These must be respected in all future sessions.

- **No handoff unless asked.** *"did I ask you for a handoff???????????????"* The user asked for this one with `/handoff`.
- **Read before asking.** Use the docs, handoffs and earlier messages before putting a question to the user. *"Do you have to ask stupid questions when the answers are in the docs?"* and *"Are you actually ignoring what I write?"* Ask only what the files cannot settle, and report the defaults applied.
- **Kas stays in `[!gamemaster]` blocks** on setting pages until he is revealed (Chapter 9). The faction page is titled **The Ambush Force** so no published title names him.
- **No process talk** and no real-world publication or setting names ("Forgotten Realms", "Dungeons & Dragons") on campaign pages.
- **No "lich-god"** in the narrator's voice. "The god of secrets" stays as Vecna's title.
- **Check the year** (1517 DR) before writing any "years ago".
- **Git:** every finished agent gets its own PR, merged by Claude straight away; commit WIP to the branch when the Stop hook asks. Never commit `docs/index.html`.
- **NPC profiles file has CRLF endings:** edit it with `open(..., newline='')`.

---

## Problems Solved

- **Hotenow date:** "forty years ago" was wrong; now sixty-six years ago, 1451 DR. A facts-sheet rule guards against a repeat.
- **Link guardrail:** I had written "the Link has no rules, add none" into the facts sheet, the `adventure-reloaded` template and the `consistency-checker` agent. All three now point to the Chapter 1 draft.
- **Shadowfell arrival read-aloud** put the party on streets; it now matches the grave-pit ruling.
- **Chapter 10 ritual wording:** the Pandesmos and Pandemonium pages said Vecna weaves the ritual in the Cave; now Chapter 11.

---

## Outstanding Work

- [ ] Rework the Chapter 10 NPC profiles (Camlash, Vaeve, Naxa) and the Vecna profile's "ally of Lolth" line, which still assume the published adventure's war. User: *"we will rework these in a while."*
- [ ] Settle DM 09 line 25 ("more interested in how they managed it (Vecna's Link)") against DM 12 ("unaware of the Link until his return").
- [ ] Fix the old drafts when Chapters 1 and 2 are converted: Evernight's purple sky (now gray fog), "an eye within a withered hand" (now "a staring eye gripped in a withered left hand"), "Tooth of Vecna" (now "Teeth of Vecna").
- [ ] Decide whether the setting pages should say Kas's homeland is on Oerth (the Grasp's DM Notes do; no guide does).
- [ ] Rewrite Chapters 5, 6, 7 and 10 and the Chapter 11 notes. The setting pages take lore only, so they stay valid.
- [ ] Check the Sigil gazetteer, the side quests and the Chapter 1 and 2 drafts against the finished pages (Known Gaps in `CLAUDE.md`).

---

## Warnings and Caveats

- `sources/` is private. The repo must stay private; never paste from the reference, the adventure or the deities file.
- The research briefs and bundles lived in the scratchpad and are gone; the pipeline is described above and in `CLAUDE.md`.
- DM 08 says Vecna achieved godhood on Oerth; the Sigil page says he is not a god yet. The Oerth page's "more than one account" and the user's "different versions of the same myth" ruling are what reconcile them.
- Evernight's rulers: the Evernight page says a caste of intelligent ghouls (the 2014 DMG); the user's Chapter 1 reference says vampire lords made the market's pacts. The pages leave the pacts unattributed.
- Escher Belasco's Inspirations line (Lestat, Varys) is a proposal for the user to swap.
- Subagents hit usage limits several times; a failed agent is resumed with `SendMessage` to its agent id.

---

## Where to Start Next Session

Read `CLAUDE.md`, then this file, then `.claude/skills/vecna-voice/references/vecna-facts.md` (the "Chapter 10 (Batch H)" section and "Open gaps"). The setting guide needs no further work. Do nothing further until the user names the next task; the most likely ones are the Chapter 10 profile rework and the Chapters 5, 6, 7 and 10 rewrites.
