# Session 9 Handoff
**Date:** 2026-12-23
**Status:** Ready to continue. The NPCs of Chapters 4, 5 and 6 are written, voiced, approved and merged. Nothing is mid-edit. Sofya and the Wild Cards wait for profiles from the user.

---

## What Was Done

The session planned and wrote the NPCs of the three chapters that exist only as structure drafts: 26 entries in `campaign/setting/npcs/`, their profiles and their approved voices. The older entries were renumbered to make room. The user gave many rulings that change the three drafts and five finished pages, and all of them are applied. No chapter text was written.

---

## Changes Made

All work is merged into `claude/new-session-vrhhwr` (PRs #299 to #349, plus this handoff's).

### Files Modified
| File | What changed |
|------|-------------|
| `campaign/setting/npcs/34-…` to `93-…` | Renamed to 66 to 125 (content unchanged) |
| `campaign/Vecna__Eve_of_Ruin_Remix_-_NPC_Profiles.txt` | Chapters 4, 5 and 6 sections replaced (CRLF kept) |
| `drafts/chapter-4-structure.md`, `chapter-5-structure.md`, `chapter-6-structure.md` | Rulings, cast tables, contradictions fixed, settled open items removed |
| `campaign/setting/multiverse/05-krynn.md`, `organizations/05-lord-soths-legion.md`, `organizations/06-forces-of-tiamat.md`, `places/06-dargaard-keep-and-nightlund.md`, `npcs/90-tiamat.md` | Soth no longer "rejected Takhisis". He serves Vecna in secret and she still thinks he is hers |
| `.claude/skills/vecna-voice/references/vecna-facts.md` | Every session 9 ruling, by chapter. **The source of record for what follows** |
| `.claude/skills/character-voices/SKILL.md`, `voices/README.md`, `CLAUDE.md` | Rosters and counts (119 entries) |
| `.claude/skills/adventure-reloaded/SKILL.md`, `.claude/agents/prose-drafter.md` | New numbering and voice locations |
| `.claude/skills/foundry-journal/scripts/md2html.py` | Pages sort by number, so 100 follows 99 |

### Files Created
| File | Purpose |
|------|---------|
| `campaign/setting/npcs/34` to `48` | Chapter 4: the Curator, J'mon, Ayira, Jamil and eleven ball guests |
| `campaign/setting/npcs/50` to `55` | Chapter 5: Byron, Virginia, Vasili, d'Honaire, Godefroy, the Creature Strahd |
| `campaign/setting/npcs/61` to `65` | Chapter 6: Soth, Leedara, Caradoc, Lorry, Marantha |
| `.claude/skills/character-voices/voices/ch04-…`, `ch05-…`, `ch06-….md` | Approved voices |
| `docs/plans/npc-master-plan.md`, `npc-chapter-4-plan.md`, `npc-chapter-5-plan.md`, `npc-chapter-6-plan.md` | Approved plans, with later corrections noted |

---

## Key Decisions

### NPC entries are a reference
**Decision:** Writing an entry does not mean editing existing pages to match, unless the user agrees to that edit.
> "The NPC files are meant as a reference for me during play and for you during writing." — User

### Alignment no longer follows the stat block
> "Named NPCs get the alognment they'd have, regardless of statblock" — User

Replaces the session 5 ruling. Chapters 4 to 6 follow it. Older entries were left alone.

### Chapter 4
- It takes place in 840 PD, after *Critical Role* campaign one and before campaign three. J'mon asked Lord Percival and Lady Vex'ahlia de Rolo for help first and takes the party for their envoys.
- J'mon fought Vecna in the past. Their look and voice follow the published character.
- House Dalmeer's debt notes are in the Curator's demiplane.

### Chapter 5: Strahd's constant
> "Strahd never lied, and never lost composure. This is the only thing that is kept in both personalities. (Just because he didn't lie doesn't mean he wouldn't hide things, or rather, \"forget to mention them\")" — User

It holds for Vasili, the Creature and the Soul-Echo in every scene. Their shared manners stay ("keep the shared manners").

- Godefroy murdered his wife Estelle and their daughter Penelope.
- Escher did love Strahd once, briefly. He never admits it.
- One face, two versions: the Creature is dark-haired and pale, Vasili is fair.

### Chapter 6: when it is
- "Very early winter", 348 AC. The earlier Dragonlance game "started in spring and ended in late summer/early autumn" of that year.
> "the headcanon was that the Companions never met, which is why they're not the heroes." — User

Eleos's party are the heroes, and they brought the gods back. Use nothing from the published course of the war.

### Chapter 6: Soth
- He admits every crime, knows that he deserves the curse, and speaks in "One word sentences, or close to".
- He is a man of honor.
  > "Soth is still a man of honor. He will never attack somebody from behind. He will never fight someone that's unarmed." — User

  Armed means able to fight back, so a monk's hands and a caster's magic count. To anyone who won't fight he says "Arm", and he captures them if they refuse.
- He rode for the Dragon Queen from the spring while secretly serving Vecna.
  > "His reasoning? Vecna may create a new universe in which his sins are removed from history." — User
- The lie about Isolde was romantic: she had another man. Nothing about wanting him dead.

### Chapter 6: the others
- Leedara is a banshee, a fourth who broke away. She wants Soth to suffer without Krynn suffering too. If she learns of his hope, "she is tempted. Because it would erase her sins too."
- Eleos's party freed Lorry from the wall of the temple that flew over Kalaman, and she bit Eleos in the fight with Kern. In Chapter 6 she snaps only when someone near her falls unconscious.
- Leedara met Eleos in the shape of a living elf, in Vogler and aboard the citadel.

---

## Rules and Instructions

- **PR and merge as each agent finishes.**
  > "Remember, PR and merge as each agent is done working" — User
- **Run the prose polisher, and again after later edits.** The user asks. Passages added after a polish pass need one of their own, and so do voices.
- **Voices need the user's approval** before they go into an entry. Send the file, and send it again after every change.
- **Use the research agents,** and tell them that an empty search is normal.
  > "a lot of it will come back empty, since a lot of NPCs are invented" — User
- **Ask what is always true of a character before planning them.** The user's one-line facts about Strahd and Soth changed both more than any research did.
- **Check the user's earlier campaigns.** For Krynn that is *Dragonlance: Shadow of the Dragon Queen* (5etools `adventure-dsotdq.json`). Where the user's table differed, the user wins.
- **Never write that a player ran Sofya or Eleos** on a campaign page. Player names and art stay out of the repository, which is public.
- **Ask with the question tool,** and give full answers even on mobile.

---

## Problems Solved

- **A script half-failed and its PR merged anyway** (Leedara's temptation, #340, fixed in #341): edit scripts now check every replacement before writing any file, and shell steps use `set -e`.
- **A polisher weakened a ruling** (it cut "never attacks from behind"): read every polish diff against the rulings before merging.
- **The old Black Rose module misled three details** (Isolde wanting Soth dead, Lorry's fifty years in the wall, Soth refusing Takhisis): treat it as weaker than the user and the original campaign.
- **PR merges sometimes return 405 "Base branch was modified":** retrying works.

---

## Outstanding Work

- [ ] **Sofya Kovachi, file 49.** Waits for the profile her player is writing. Everything the user has said about her is in the facts sheet (Barovia and Mordent section). Then: entry, profile section, voice for approval.
- [ ] **The Wild Cards, files 56 to 60** (Amanya, Ireena, Ismark, Dae, Hyalma). Wait for five profiles from the user. They also close item 25 of the Chapter 5 draft.
- [ ] **Chapter text for 4, 5 and 6,** only when the user asks. In Chapter 6, build Soth's fight around his honor through `boss-design`, and give the party a real chance to ask him why he serves Vecna.
- [ ] **Open items in the drafts:** section 13 of each. Chapter 6 still has 6 (the eleventh knight), 10 (Siphon Fed), 11 (Soth's mace and mail), 13, 14 (tower routes against the map), 15 and 19.
- [ ] **Possible hook, not written:** Tiamat is the Dragon Queen, so in Chapter 8 the party may know something about her death knight that she doesn't. Raised with the user, no answer yet.
- [ ] **`sources/SOURCE_GUIDE.md`** still has no entry for the Black Rose module.

---

## Warnings and Caveats

- **The last edits to the Chapter 6 entries came after the consistency check** (Soth's honor and capturing, how Eleos met Lorry and Leedara, the second polish). They were read by hand and not rechecked by the agent.
- **Details I invented are in the entries.** The user approved the ones marked (new) in the plans. Added later, shown to the user and not objected to: Soth broke his rule once, with Isolde; his knights do the capturing and use the cells on the Seventh Level; Lorry is most dangerous to Eleos.
- **The Mordent page still gives Heather House a laboratory** that the user ruled out. The page was left alone on purpose.
- **DM 03's content note says a husband murders his wife,** while Caradoc killed Korinne on Soth's order.
- **Handoffs before this one use the old NPC numbers.**
- **The helper scripts used this session** (PR and merge, profile rebuild, voice insertion) were in a temporary folder and are gone.

---

## Where to Start Next Session

Read this handoff, `CLAUDE.md` and every page of `campaign/guides/dm-guide/`. Then read the session 9 rulings in `.claude/skills/vecna-voice/references/vecna-facts.md` for whichever chapter comes up. If the user brings Sofya's or the Wild Cards' profiles, follow `docs/plans/npc-master-plan.md`, with `campaign/setting/npcs/61-lord-soth.md` and `voices/ch06-the-sorrow-of-dargaard-keep.md` as models. Otherwise ask what is next. Do not start chapter text unprompted.
