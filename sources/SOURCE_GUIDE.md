# Source Guide

Master map of the source material for the *Vecna: Eve of Ruin* remix. **Read this before writing or changing any chapter, encounter, NPC or location.** The notes below are our own summaries and pointers. They are not the book's text.

> **Private use only.** `sources/adventure-veor.json` is the user's personal reference copy of a published adventure. This repository is private and must stay private while that file is in it. Do not quote the source at length in campaign files, and do not copy it into anything that gets published, including the Pages viewer.

---

## The file

| | |
|---|---|
| Path | `sources/adventure-veor.json` |
| Adventure id | `VEoR` (*Vecna: Eve of Ruin*) |
| Size | 41,300 lines, pretty-printed, so `grep -n` gives usable line numbers |
| Shape | `adventureData[0].data` is a list of 16 top-level sections: the introduction, chapters 1 to 11, appendices A to C, and credits |
| Text | Entries contain plain strings plus 5etools tags such as `{@creature Name\|VEoR}`, `{@area area W12\|130\|x}`, `{@item Name\|VEoR}` and `{@dc 15}` |

**Reading it.** Use `python3 scripts/source_section.py` instead of loading the whole file:

```
python3 scripts/source_section.py --outline 2          # heading outline
python3 scripts/source_section.py "Web's Edge"         # one section as plain text
python3 scripts/source_section.py "Kas" --all --max 3000
```

For searching, `grep -n -i "<term>" sources/adventure-veor.json` returns line numbers that can be cited.

**Stat blocks are not in this file.** The Bestiary (Appendix A) and many creature entries are references (`"type": "statblock"`, `"name": "Spiderdragon"`, `"source": "VEoR"`), not stat blocks. This file gives the text of the adventure but not creature numbers. For stat blocks, use the `rules-lookup` agent or the user's own references, and never invent numbers.

---

## Index of top-level sections

| `data[i]` | Line | Section | Approx. size |
|---|---|---|---|
| 0 | 9 | Introduction: Danger to the Multiverse | 36k chars |
| 1 | 926 | Chapter 1: Return from Neverdeath Graveyard | 83k |
| 2 | 3826 | Chapter 2: The Wizards Three | 79k |
| 3 | 8152 | Chapter 3: The Lambent Zenith's Last Voyage | 69k |
| 4 | 11999 | Chapter 4: The Ruined Colossus | 86k |
| 5 | 16777 | Chapter 5: Death House | 74k |
| 6 | 20015 | Chapter 6: Night of Blue Fire | 103k |
| 7 | 29350 | Chapter 7: Tomb of Wayward Souls | 76k |
| 8 | 32129 | Chapter 8: The Dragon Queen's Pride | 75k |
| 9 | 34230 | Chapter 9: The Betrayer Revealed | 23k |
| 10 | 34617 | Chapter 10: The War of Pandesmos | 62k |
| 11 | 36684 | Chapter 11: Eve of Ruin | 54k |
| 12 | 39514 | Appendix A: Bestiary (40 entries, mostly references) | 15k |
| 13 | 40569 | Appendix B: Character Dossier | 21k |
| 14 | 40938 | Appendix C: Secrets Tracker | 3k |
| 15 | 41031 | Credits | 5k |

Introduction sub-sections: Existence in Peril (30), Vecna's History (51), **Kas's Plan** (86), Adventure Summary (227), Running the Adventure (367), Character Creation (426), The Power of Secrets (536), Challenge Ratings (596).

---

## The big structural difference

**The original is a Rod of Seven Parts hunt.** Each chapter ends with the party recovering one piece of the Rod of Seven Parts. Each piece points to the next. Kas, posing as Mordenkainen, wants the assembled rod so he can free Miska the Wolf-Spider and usurp Vecna's ritual. The phrase appears about 130 times.

**The remix is a General Hunt.** The rod is gone. Each chapter instead removes one of Vecna's lieutenants, each tied to a part of the Ritual of Remaking, and Vecna's Link acts as the guide. When adapting a chapter, treat "the rod piece is here" in the source as "a general's operation is here". The rod-piece rules (tuning, pointing to the next piece, how Kas uses it in Chapter 9) do not carry over and have to be redesigned.

What is unchanged: the opening in Neverwinter and Evernight, the Wizards Three in Sigil, Kas's secret identity and betrayal, the Power of Secrets, the level-per-chapter progression, Pandemonium, and Vecna's Grasp (in the source, a cave network in Pandesmos, Pandemonium; user ruling: it survives in the remix as the dungeon that ends Chapter 10).

---

## Chapter by chapter

"Remix" is the intended replacement from `campaign/Chapter_by_chapter_remix_1.txt`. Names marked **(remix only)** do not appear in the source file, so nothing about them can be checked here.

### Introduction (`data[0]`, line 9)
Kas's motive and plot (**86**), the Ritual of Remaking and Vecna's history (30, 51), how to run the adventure, character creation hooks for Neverwinter (426), and the Power of Secrets with Vecna's Link (536).
- **Consult** for Kas's plan, the Crown of Lies, the Dark Powers bargain, the secrets mechanic, and Vecna's background.
- **Remix:** the Secrets rules in the remix introduction extend this; compare before changing either. Van Richten's Academy does not appear in the source (**remix only**).

### Chapter 1 (`data[1]`, line 926)
Neverwinter, the graveyard and catacomb (1104), Evernight and the Link to Vecna (2887), Dolindar Tomb (3102). Source NPCs: Lord Dagult Neverember, Indrina, Sarcelle, Umberto, Eldon Keyward, Sangora, Newmy, cult leader Jerot Galgin (~2798).
- **Consult** for room-level detail, the kidnap victims, the secrets each prisoner holds, and Evernight rules.
- **Remix:** same structure, so use the source closely. Note Neverember's secret (the illegitimate claim) is tied to Indrina (~974).

### Chapter 2 (`data[2]`, line 3826)
The Sigil sanctum (3985), the Wizards Three (4598), Kas manipulating the party (4645), the surprise development and new plan (4734), the trip to **Web's Edge** (4856, 4887), where the first rod piece is. The Underdark antagonist is Lolth's operation with **Ker-arach** the spiderdragon in the Sacred Web Hall (area W12). Gertrude is a cyclops prisoner in area W6a, and the secret about her and her friend Rockzanna is at ~3873.
- **Consult** for the sanctum layout, Alustriel's, Tasha's and "Mordenkainen"'s source write-ups, and Web's Edge areas.
- **Remix:** Ker-arach becomes the "Resonance Weaver" general. The source has it as a monster that eats prisoners, so the psychic-antenna role is new.

### Chapter 3 (`data[3]`, line 8152)
The Astral Sea (8260, 8311), the wreck of the *Lambent Zenith* (8360), and the heart of the dead god **Havock** (10945). Source NPCs: Captain Inda Malayuri, Figaro, and Ilren (a disguised death slaad).
- **Consult** for the wreck segments, arcane portals, the crew drama and Havock's interior.
- **Remix:** the creature in Havock's heart becomes the "Divine Corruptor". The Cosmic Horror has an Appendix A reference (39867). Stat numbers are not in this file.

### Chapter 4 (`data[4]`, line 11999)
**Eberron, not Exandria.** The Mournland, Mount Ironrot (12132), finding a docent (12776), and the colossal construct **Landro** (12881) with the Lord of Blades' strike squad.
- **Consult** for the structure of an exploration-heavy construct dungeon.
- **Remix:** relocated to Exandria (Marquet, Ank'harel) with the Cobalt Soul, J'mon Sa Ord, and the Curator of Whispers. **All of those are remix only.** Nothing in the source supports the Curator's infiltration plot, so it needs original design. Landro's layout may be reusable if it moves into the Cobalt Soul vaults.

### Chapter 5 (`data[5]`, line 16777)
**Barovia, not Mordent.** Death House with its haunting mechanics (17053, 19660), Sarusanda's company, the Ulmist Inquisition, and a final meeting with Strahd (19946).
- Sarusanda, an Ulmist inquisitor, is the main NPC (secret at ~16824: her father joined the priests of Osybus). **The Ulmist Inquisition was cut from the remix** (user ruling), so there is no faction bridge.
- **Consult** for the house layout, hauntings, and how Strahd's presence is handled.
- **Remix:** moved to Mordent and the House on Gryphon Hill, with the Alchemist and Creature Strahd, the Weathermays, Azalin and the Apparatus. **None of those names appear in the source** (**remix only**). Source Strahd is a single villain, so the split-soul premise is new.

### Chapter 6 (`data[6]`, line 20015)
Krynn: the Peylon Tree (20146), Bittergrass Fen (22930), the Blue Fire Wardens (22958), and **Three Moons Vault** (23144, the longest section in the adventure). Teremini Nightsedge is tied to the vault and talks to Lord Soth through a scrying sphere (~27888); her vault entry is at 22948. Soth is in the dossier (40730), and Dargaard Keep itself is mentioned only in passing.
- **Consult** for the Wardens, the vault layout, and Soth's background. **The Blue Fire Wardens were cut from the remix** (user ruling): use the source for facts only.
- **Remix:** the setpiece moves to Dargaard Keep itself with a Soul Siphon aimed at Tarsis and the Irda monk Eleos. **Eleos, Tarsis and the Soul Siphon are remix only.** The source's resistance leader and werewolf allies may be adapted for Eleos's role.

### Chapter 7 (`data[7]`, line 29350)
Oerth, the Isle of Serpents (29422), a kraken attack on the beach and a group of archaeologists including **Laysa Matulin** (meeting at ~29538), Talo Yieria, Vogren Starcloak and Marian Xavere (29466), and the tomb itself (29732). The guardian is the false lich **Rerak**. Marian Xavere is also named.
- **Consult** for the tomb's traps and rooms, the archaeology party, and Rerak's text.
- **Remix:** close to the source. The Tome of Lost Time is **remix only** and replaces the rod piece.

### Chapter 8 (`data[8]`, line 32129)
Avernus: descent and travel (32249), the **Red Belvedere** casino (32449), its five themed rooms (32779), and Dragon's Pride (33422). **Windfall** is in the source as Tiamat's champion, along with pit masters and casino security.
- **Consult** for casino mechanics, currency, and the rooms. This is the best-fitting source for the remix.
- **Remix:** the Soul Anchors and the Master Soul Anchor are **remix only**. The source ties the casino to the rod piece.

### Chapter 9 (`data[9]`, line 34230)
Returning from Avernus (34289), Kas revealing himself (34362), and an outlook on Pandemonium (34454). The shortest chapter. The source reveal depends on the assembled rod.
- **Consult** for how the betrayal is staged and the Alustriel and Tasha reactions.
- **Remix:** the reveal has to be rebuilt without the rod. Chapter 9 has **no NPC profiles yet**.

### Chapter 10 (`data[10]`, line 34617)
Pandesmos: Carapace Ridge with the sisters **Vaeve and Naxa** (34690), **Hurricane Tower** with Camlash (34873), the **Ruinous Citadel** where Miska is held (35358), the Cliffside Redoubt (35965), and the fight with Kas (36627).
- Naxa's secret (~34663) concerns a cloak her family is retrieving for a ritual, and the party can learn it in the Ruinous Citadel vault (area Y4).
- **Consult** for the war between Kas's forces and Lolth's, and the three sites.
- **Remix:** the remix describes this as Kas's Ambush Force vs Vecna's Last Guard. In the source the opponents are Kas's demons and **Lolth's** forces (Lolth is Vecna's ally). Decide whether Lolth stays involved.

### Chapter 11 (`data[11]`, line 36684)
Reunion in Sigil (36731), **Vecna's Grasp** with its unrealities (36762), three manifested-secret demiplanes (Torment of Kas, Neverwinter's New King, Dead Gods, lines 37737 to 38579), the Cave of Shattered Reflection (38579), and the conclusion (39491).
- **Consult** for every demiplane, the manifested secrets, and the final-fight setup.
- **Remix:** relocates the climax to the Spire in Sigil as the "Sigil Penumbra". In the source, Chapter 11 uses Sigil only for the reunion scene, and the Lady of Pain is barely mentioned in the whole file. Expect to redesign the setting. Vecna's stats are not here.

### Appendices
- **A: Bestiary** (39514). Reference list only. Includes Cosmic Horror, False Lich, Spiderdragon, Spyder-Fiends, Warforged Warrior, and the Hazvongel.
- **B: Character Dossier** (40569). Acererak, Alustriel, Kas, Lolth, Lord Soth, Miska, Mordenkainen, Strahd, Tasha, Tiamat, Vecna. Use for personalities and histories.
- **C: Secrets Tracker** (40938). The source's own secrets list.

---

## Quick lookup: remix element to source

| Remix element | In source? | Where |
|---|---|---|
| Vecna's Link | Yes | Chapter 1 (2887) and Introduction (536) |
| Power of Secrets | Yes | Introduction (536), each chapter's "Power of Secrets", Appendix C |
| Kas as "Mordenkainen", Crown of Lies | Yes | Introduction (86), Chapter 2 (4645), Appendix B |
| Ker-arach | Yes | Chapter 2 (Web's Edge, W12), Appendix A |
| Cosmic Horror | Yes | Chapter 3, Appendix A |
| Curator of Whispers, J'mon Sa Ord, Cobalt Soul, Ank'harel | **No** | Remix only |
| Creature Strahd, Alchemist Strahd, Weathermays, Azalin, Apparatus | **No** | Remix only (source has a single Strahd) |
| Lord Soth | Yes | Chapter 6, Appendix B (40730) |
| Eleos, Tarsis, Soul Siphon | **No** | Remix only |
| Rerak | Yes | Chapter 7, Appendix A |
| Tome of Lost Time | **No** | Remix only |
| Windfall | Yes | Chapter 8 |
| Soul Anchors | **No** | Remix only |
| Vaeve and Naxa, Camlash, Miska | Yes | Chapter 10 |
| Van Richten's Academy | **No** | Remix only |
| Sigil Penumbra | **No** | Remix only (source uses Vecna's Grasp). User ruling: Vecna's Grasp survives as a dungeon that ends Chapter 10; the Sigil Penumbra is Chapter 11's dungeon. Outline line 55 ("now the Sigil Penumbra") disagrees. |

---

## When to consult

- **Before writing any chapter or encounter:** read the chapter's section here, then pull the exact section with `scripts/source_section.py`. Never write from memory about locations, NPC motives or area contents.
- **Before touching a general:** read its source write-up and its Appendix B entry if it has one.
- **When two of our files disagree:** the source breaks ties only for facts the source states. For remix-only elements there is nothing to check, so the user decides.
- **Before quoting a rule or stat block:** look it up with `rules-lookup`. This file does not contain stat blocks.

---

## The whole-campaign reference (`sources/whole-campaign-reference.json`)

The user's earlier write-up of the whole remix as a Foundry JournalEntry export: 13 pages, about 209,000 words. Private, like the source JSON. Read it with `python3 -I`: `pages[i].name` and `pages[i].text.content` (HTML). Take names, places, history, institutions and cast from it. Do not take encounters, area keys or structure: Chapters 5, 6 and 10 are due for rewrites, and the user says the rest may change.

| `pages[i]` | Page | Status against the repo | Setting facts to mine |
|---|---|---|---|
| 0 | Chapter 1: Return from Neverdeath Graveyard | A longer, different version than `drafts/chapter-1-...md` (about 25,000 words against 11,000; same skeleton, adds Character Advancement and Power of Secrets sections) | Neverwinter, Dagult Neverember, the Neverdeath and Dolindar catacombs, the Neverwinter cell, Escher Belasco |
| 1 | Chapter 2: The Wizards Three | Same text as `drafts/chapter-2-the-wizards-three.md` (98% word-run overlap) | Sigil, the Wizards Three, Lolth, the Chime of Exile |
| 2 | Sigil Gazetteer: The City of Doors | Same text as `campaign/Sigil_Gazetteer__The_City_of_Doors.txt` (99%) | Six wards, locations, faction headquarters |
| 3 | Chapter 3: The Lambent Zenith's Last Voyage | Close to the draft (84%); the ending is revised, with more on Merrith Shadowblade ("Talking to Merrith Shadowblade", "Accessing the General", "Returning to Sigil") | The Astral Sea, the Lambent Zenith |
| 4 | Sigil Side Quests | A longer version of `drafts/sigil-side-quests.md` (about 10,800 words against 7,400; the same six quests, each split into more parts) | Sigil's districts and denizens |
| 5 | Chapter 4: The Curator's Gambit | Remixed, original to the remix | Ank'harel, J'mon Sa Ord, the Cobalt Soul, the Curator, a "Secret of Making" per general |
| 6 | Chapter 5: Old Shadows Surface | Remixed, due for a heavy rewrite | Domains of Dread, the Mists, the Dark Powers, Mordent, Heather House, the House on Gryphon Hill, the Weathermays, Azalin, the Alchemist, the Creature, the Apparatus, Van Richten's Academy at Argynvostholt, the Vistani |
| 7 | Chapter 6: Shadow of the Black Rose | Remixed, due for a heavy rewrite | Dargaard Keep in Nightlund, Soth's history, the Soul Siphon, Eleos. **Tarsis never appears.** |
| 8 | Chapter 7: Tomb of Wayward Souls | Remixed with small changes; a few leftover rod phrases | The Isle of Serpents, the Tomb of Wayward Souls, Rerak |
| 9 | Chapter 8: The Dragon Queen's Pride | Remixed | Avernus, the Red Belvedere, Soul Anchors, Windfall, "Secrets and Lore" |
| 10 | Chapter 9: The Betrayer Revealed | Remixed | The Howling Dark, Kas's betrayal |
| 11 | Chapter 10: The War of Pandesmos | Half remixed; due for a rewrite. No Lolth, Camlash, Miska, Carapace Ridge or Hurricane Tower | Pandemonium, the war, Vecna's Grasp (Part 3) |
| 12 | Chapter 11: Eve of Ruin | Remixed | The Penumbra, a parasitic demiplane overlaid on Sigil with three districts and three Secret Anchors; the Spire's apex |

**Chapter titles.** The reference names Chapter 5 "Old Shadows Surface", Chapter 6 "Shadow of the Black Rose" and Chapter 11 "Eve of Ruin". The Introduction's titles (The House on Gryphon Hill, The Sorrow of Dargaard Keep, The Spire of Secrets) are the remix titles in this repo. Setting pages cite the Introduction's titles.

**Generals' numbering.** Chapter 6 says five generals have been struck down, Chapter 7 calls Rerak the sixth, and Chapter 8 calls Windfall the seventh and final. The numbering is inconsistent; the user has not ruled.

## The Deities of Exandria file (`sources/deities-of-exandria.txt`)

Epithets and provinces only, no names or lore beyond that. Matching an epithet to a multiverse deity is our job, verified with `rules-lookup`. The gods are shared across worlds under local names (user ruling, recorded in `vecna-facts.md`). Never paste the file.
