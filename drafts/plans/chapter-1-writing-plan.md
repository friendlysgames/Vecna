# Plan: Write the Rest of Chapter 1, and Chapter 1.5

## Context

You approved the plan for Chapter 1, and its first half is done: the rulings are recorded, the blueprint is written and checked against the printed maps, the fights are balanced, and you've approved the style of both samples ("it's perfect. carry on"). This plan covers what's left: the other 45 pages of Chapter 1, then your Chapter 1.5.

Apart from Kevetta's fight, no new story decisions are made here. Everything else comes from `drafts/chapter-1-structure.md`, which holds your rulings, and `drafts/plans/chapter-1-plan.md`.

## What gets written

| Batch | Pages | Folder |
|---|---|---|
| **1. The way in** | Overview; Events 1 to 3 (the Summons, Four Empty Houses, Neverdeath) | `campaign/chapters/01-return-from-neverdeath-graveyard/` |
| **2. The east catacombs** | Area overview; C1 to C13 | `campaign/locations/neverdeath-catacombs/` |
| **3. The west catacombs** | C14 to C26 | same |
| **4. The ritual** | Events 4 to 6 (the Waterclock Halls, the Sacrifice Gallery, What the Eye Saw) | chapter folder |
| **5. The tomb** | Area overview; B1 to B6 | `campaign/locations/dolindar-tomb/` |
| **6. The way home** | Events 7, 9 and 10 (the Grave Pit, the Tomb of the Exiles, Home Again) | chapter folder |
| **7. The frame** | Flowchart and design notes | chapter folder |
| **8. Chapter 1.5** | Overview, Ritsi's Burial, Downtime, design notes, and Brother Corvel's entry (126) | `campaign/interludes/01-the-light-we-carried/` |

The Corpse Market and Sarcelle's Cell move into their final folders word for word, and leave the viewer's Planning section.

## How the pages are written

- **The two samples are the model** for voice, length and layout. A room with a character in it runs about as long as Sarcelle's Cell. A room without one runs 150 to 500 words.
- **Every room gets a read-aloud description,** including the ones that never had one.
- **Nothing is said twice.** A room page holds its layout, creatures, tactics, checks and treasure. The event page holds what happens and points to the room. For the ritual, Event 5 holds the fight and C26 holds the hall.
- **Fights** use the counts in the blueprint, except Kevetta's, which is new (below). Creatures are named by their 2024 stat block. Jerot's page lists which of the Mage's spells he swaps for necromancy.
- **Player characters:** no page says what one does, thinks or feels. Every "if" has a result for doing nothing.
- **Approved lines** from the NPC entries stay word for word.
- **Ritsi's death** (Event 5) gets the same care as the violin scene: a note to settle it with her player first, then only what the nothics and the rift do.

## Kevetta Dolindar, a two-phase boss (B6)

Simple and brutal, and close to the original: harpoon arms, a bladed floor, a sorrowsworn. No puzzle and no special rules to track. Your rulings are the two phases, the feel, the way to spare her, and that she says only a few broken words. The rest is **(new)**.

| | Phase 1: On the Platform | Phase 2: Off the Chain |
|---|---|---|
| **What she does** | She stays by her coffin and harpoons people across the room, dragging them through the blades to her | The coffin cracks and light from the crevice spills out. She leaves the platform and comes for them, straight over the blades |
| **How it feels** | A monster fishing | A monster loose in the room |
| **Her attacks** | Two harpoon arms, and a crushing embrace for anyone she reels in | Four arms instead of two, faster and hitting harder, with a charge that throws people onto the blades |
| **What the players can use** | She always hooks whoever is farthest away. The lever behind her coffin drops the blades for everyone | She no longer defends herself, so she's easier to hit. The blades still work, and she can be thrown onto them too |

- **Sparing her (phase 2):** if a character offers her the necklace from the vault, inscribed "My breath is yours, Kevetta, take it", she stops. She takes it, climbs into her coffin and goes home, and the fight is over. No check. A party that didn't go through the vault, or doesn't think of it, has to destroy her.
- **Her words:** "Stay", "Cold", and the names Nolan and Evisha. She gets a short profile, an NPC entry (127) and a voice for your approval.
- **Difficulty:** Bloody for four level 10 characters who have rested in the hall. `boss-design` builds both stat blocks, and `encounter-builder` checks the numbers.
- **You approve the finished design** before the tomb's pages are written.

## Chapter 1.5

Your text is rewritten in the campaign's voice (your ruling), Brother Corvel's words included. Your scenes, their order and what each one says all stay: the grave and its sun-disc, the prisoners standing apart, a sermon on Ritsi's warmth and Lathander's dawn, the mist that stops at her grave, and the quiet days after. Four things are added, as you approved: Morana's place at the graveside, a version for each prisoner who died, a line for a party that says nothing, and four short downtime scenes nobody has to play. Eldon left the flower, and only the DM is told.

**Brother Corvel's voice needs your approval.** I'll send you his voice profile and his rewritten sermon early, while batches 1 to 7 are being written, so that it doesn't hold anything up.

## Steps

1. Build Kevetta's fight and send it to you with her voice.
2. Move the two samples into place. Create the folders, and check that the viewer lists chapters, locations and interludes in a sensible order. Send you Brother Corvel's voice and sermon.
3. For each batch, in the order above:
   - `prose-drafter` writes it. Batches 2 and 3 can run side by side. Batch 5 waits for your approval of Kevetta, and the others don't.
   - I read every page against the blueprint and fix what's wrong.
   - `prose-polisher` runs its full process.
   - **Each agent's work is merged and in the viewer as soon as it finishes,** in its own pull request.
4. `consistency-checker` reads the whole chapter once batches 1 to 7 are done, and the findings are fixed.
5. Write Chapter 1.5 once you've approved Corvel's voice, then polish and check it the same way.
6. Tell you it's done, with a list of anything I had to invent along the way. **Then stop,** before Chapter 2.

I'll only interrupt you for Kevetta, for Corvel's voice and sermon, or if a page needs a decision that the blueprint doesn't answer.

## Files changed outside the new folders

- `scripts/build-viewer.py` and `.github/workflows/deploy-pages.yml`: remove the two samples.
- `.claude/skills/character-voices/voices/`: Brother Corvel's and Kevetta's voices, after your approval.
- `campaign/setting/npcs/127-kevetta-dolindar.md` and the blueprint: her entry and her new fight.
- `CLAUDE.md` and the facts sheet: new folders, and that Chapter 1 is written.
- Chapter 1's NPC entries: only if a page shows that one is wrong.

## Verification

- **Doors:** every exit on every room page matches its neighbor and `ch1-layout.md`, which was read from the printed maps.
- **Three playthroughs on paper:** everyone freed, nobody freed, and Jerot never met. Each has to reach Level 11 with nothing undecided.
- **Kevetta:** her numbers are checked against the boss rules, and both phases are played through on paper: one party that spares her, one that destroys her.
- **Copying:** compare every page with `sources/adventure-veor.json` for runs of eight or more shared words. Any line already fixed in an approved entry is listed for you.
- **Your Chapter 1.5:** compare the finished pages with your file, beat by beat, and confirm that no scene, image or idea was lost in the rewrite.
- **Searches:** assumed player actions, "GM", "XP", em-dashes, Valeria, image paths, "up to you" and "the DM decides".
- **Tools:** `voicecheck.py` on every page, `python3 scripts/build-viewer.py`, and a look at each page in the browser to confirm that its blocks render.
