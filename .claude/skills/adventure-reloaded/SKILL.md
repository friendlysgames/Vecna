---
name: adventure-reloaded
description: >
  Governs the structure, voice, and design philosophy for writing the Vecna: Eve of Ruin remix
  (the General Hunt). Defines the Ember-style modular document format: chapter journals (one per
  chapter, levels 10 to 20) and location journals (one per location cluster), each containing
  discrete pages (overview, event files, keyed rooms, design notes). Documents Ember's six block
  types (readaloud, gamemaster, social, qna, exploration, hazard) and their shorthand markdown
  syntax, the chapter-to-level structure, where Vecna's Link and the Power of Secrets appear on a
  page, and the cross-document callout syntax. Load before drafting any chapter overview, event
  file, location journal, keyed room, NPC page, or design notes page.
---

# Adventure Reloaded: Campaign Writing Guide

This skill governs how the *Vecna: Eve of Ruin* remix is structured and written. The Ember export (`01 - Ember.zip`) is the structural reference. Campaign facts (chapter table, Secrets rules, NPC roster, open gaps) live in `.claude/skills/vecna-voice/references/vecna-facts.md`; never restate them from memory.

> **Confirmed conventions.** Three rules below came from the Waterdeep project and are confirmed for this campaign: the **zero-prep rule** (outcomes, positions and rewards are decided in the text, never left to a DM-side die roll), the **dense boxed-text rule** (a `[!readaloud]` for every beat the players experience), and the **superset rule** (everything in a Players' Guide page appears in its DM counterpart; secrets exist only in the DM version). The term is **DM**, never GM. The block type is still named `gamemaster` and its summary title is "DM's Summary", because the converter keys on the type name and the title is authored text.

---

## Document Architecture

The campaign is organized around **chapters**, one per level, 10 to 20.

```
campaign/
  chapters/
    01-return-from-neverdeath-graveyard/     (each chapter = one chapter journal folder)
      overview.md                (Chapter Overview page)
      flowchart.md               (event sequence page)
      ev-01-slug.md              (event pages, flat, no subfolder)
      ev-02-slug.md
      design-notes.md            (Design Notes page)
    02-the-wizards-three/
    ...
    11-the-spire-of-secrets/
  locations/                     (separate from chapter journals)
    slug/                        (each location = a location journal folder)
      area-overview.md
      a01-room-name.md ...
  guides/
    dm-guide/                    (Session 0, triggers, flaws, bonds, secrets, history, Vecna, adventure summary, the General Hunt, Link, Wizards Three, Power of Secrets, pacing, the party)
    players-guide/               (spoiler-free)
  setting/
    multiverse/                  (one per plane, world or realm)
    organizations/               (NN-faction.md, one per faction or alliance)
    npcs/                        (NN-name.md, one per NPC with a speaking role, in chapter order)
    places/                      (NN-place.md, one per place the party visits; created when written)
```

All folder and slug names are **illustrative until the content exists**. Folders are created only when content is written. Chapter slugs come from the chapter table in the facts sheet; use the remix titles from the Introduction (The Curator's Gambit, The House on Gryphon Hill, The Sorrow of Dargaard Keep and The Spire of Secrets for chapters 4, 5, 6 and 11). The outline's names for those chapters are the source adventure's own, so they are not slugs.

**Folder = one Foundry Journal Entry.** File = one Page within that journal. Chapter journals and location journals are separate entries: a location folder never lives inside a chapter folder.

**Chapters** are complete narrative units built around one general or threat, ending when the party has removed it and Vecna's Link points onward. Chapter 1 is the opening in Neverwinter, chapter 9 is Kas's betrayal, and chapter 11 is the finale.

**Events** are discrete moments within a chapter: a confrontation, a discovery, a choice.

**Scenes happen in events, and fights happen in locations** (user ruling, session 12). An event page holds everything about meeting people: who they are, what is said, what the party can do about it, and the outcomes. A room page holds the layout, the description, checks, treasure and the fight, with any words shouted during it. **Scenes in different locations that aren't immediately related go in different events.** A large location has one event for the place itself and one for each scene in it. Chapter 1's finished pages stay as they are.

**One moment with two outcomes is two events** (user ruling, session 12, from Ember's arrival at Helkas: *"When one event is the same event but two different outcomes, they are separated"*). When something that happened earlier means that the players live through a different scene, each version gets its own event. Ember's Chapter 1 does this twice. **Arrival at Helkas** records whether the party was on time and sends it to **Dusktide Revelry**, a festival, or **Dusktide Destruction**, a town on fire. **Alchemical Decisions** sends it, weeks later, to **Ooze Friends** or **Ooze Foes**. It works like this:

1. **The event before decides.** It marks the outcome, and its Next Steps names the event for each one. A table never reads the version that it didn't get.
2. **Each version is a whole event** with its own title, DM's Summary, boxes, Overview and Summary. What both need is written in both, fitted to the moment. Neither says "as in the other event".
3. **They meet again.** The next event says that it happens whichever one was played, and it handles what's left of the difference with a line or a box. In Ember that's **The Smoke Clears**.
4. **The test is the scene, not the wording.** If the place, the mood or what the party does there is different, separate them. If it's the same conversation with a few other lines, or the same fight with one person missing, keep it in one event and give each outcome its own box under its own heading. **A scene with its central person and the same scene without them are two scenes** (user, session 12, on Gertrude's homecoming). **So is a scene in which the people there already believe something else** (user, on the camp's meeting after it was warned, and again after the warning was shown to be a lie). When you split an arrival, look at the scene that follows it too.
5. **The flowchart shows the fork** and where it closes.

---

## Foundry Journal Model

Each markdown folder maps to one Foundry Journal Entry (one item in the sidebar). Each `.md` file within that folder becomes one Page within that journal.

- **Chapter journal** (`campaign/chapters/NN-slug/`): contains the overview, flowchart, all event pages, and design notes for one chapter. Files are flat siblings, with no events/ subfolder.
- **Location journal** (`campaign/locations/slug/`): contains the area overview and all keyed room pages for one location cluster. Separate from the chapter that primarily uses it.

Content in these pages is structured using Ember's six **block types**. Each block is a blockquote in markdown, rendered by the converter (`md2html.py`) as a coloured `<section class="block …">` element. See the **Block Types** and **Shorthand Syntax** sections below.

Permission gating in Foundry is at the **page level**. `[!gamemaster]` blocks are the visual marker for DM-only content within a page; page-level permissions in Foundry control what players actually see.

**Viewer scope.** The campaign viewer shows only finished `.md` files under `campaign/`. Planning documents stay `.txt` or outside `campaign/`.

---
## Block Types

Six block types cover all content in this campaign. No others are used — not `[!narrative]`, `[!npc-narrative]`, `[!dialogue]`, `[!profile]`, `[!design]`, `[!lore]`, `[!info]`, `[!warning]`, `[!combat]`, or `> **[GM]**` zones.

| Block | Colour | What it holds |
|---|---|---|
| `readaloud` | parchment | Narration spoken to the players. Second person ("you"), present tense, only what the characters perceive. NPC speech sits as nested `> >` blockquotes inside the block. A conditional readaloud is introduced in DM prose: "If X, read or paraphrase the following:". Length fits the moment — two sentences for a door, many paragraphs for a campfire legend. Never DM notes, summary, or backstory. |
| `gamemaster` | dark | Every DM-only note. At the top of each event: the **DM's Summary** ("This [Social/Exploration/Combat] Event occurs when… In this Event, the party can/must:" + bullets), with extra H4 subsections as needed (e.g. `#### Combat Phases`, `#### Matters of Punctuality`). Inline in scenes: Active Ally, Applying Pressure, hidden identity, Music, and so on. At the end: **Event Outcomes** (if any) and **Next Steps**. A chapter's closing event adds a `#### Level Up` H4 inside **Next Steps**. |
| `social` | blue | An NPC encounter. The title is an epithet: "The Charming Caravanner", "Conversation with Emelyn". Optional first body line: `Name (Alignment, Ancestry, pronouns) :: one-line summary` — renders as Ember's NPC header. Then: personality and behaviour; "Conversation topics X is willing to discuss include:" + a bulleted list; Insight and other checks and what they reveal. DM-facing. |
| `qna` | purple | One topic the players raise. The question is terse: "Your trade?", "About Helkas?". The answer is read to the players: an optional narration beat, then the NPC's quoted words in a nested `> >` blockquote. A run of `[!qna]` blocks follows a `[!social]` block. |
| `exploration` | green | Titled. Checks and what they reveal: "Any character who makes a successful DC N Skill check knows…". Complex-check list items use `- **Auto:**`, `- **Critical:**`, `- **Advantage:**`, `- **Disadvantage:**` markers. Found items; perceived text as a nested `> >` blockquote. |
| `hazard` | red | Combat and danger: creature organisation, per-creature Tactics ("At the start of combat… Over the course of combat… prioritize… The battle ends when…"), ally tactics, Dramatic Moments, traps, ambush rules, area effects. |

**Attunement blocks** are Ember's character progression mechanic. This campaign does not use them.

---

## Shorthand Syntax

The converter (`.claude/skills/foundry-journal/scripts/md2html.py`) renders this syntax as Ember's `<section class="block …">`. Each block is a blockquote whose first line is `> [!type]`, optionally followed by `**Title**`:

| Shorthand | Notes |
|---|---|
| `> [!readaloud]` | No title. |
| `> [!gamemaster]**Title**` | Further `#### Sub` lines inside become additional H4 subsections. |
| `> [!qna]**Your trade?**` | The terse question is the title. |
| `> [!social]**The Old Wolf**` | Epithet as title. Optional first body line `Name (Alignment, Ancestry, pronouns) :: one-line summary` renders as Ember's NPC header. |
| `> [!exploration]**Title**` | Block title. List items starting `- **Auto:**` / `- **Critical:**` / `- **Advantage:**` / `- **Disadvantage:**` render as complex-check lines. |
| `> [!hazard]**Title**` | Block title. |

Other rules:
- Nested NPC speech inside a block is `> >`.
- Blocks sit at top level, never nested inside another block.
- Leave a blank line between blocks and between a block and surrounding prose.
- There are no other block types. The old types still render as a fallback in the converter, but new and converted text never uses them.
- Design rationale goes on the chapter's `design-notes.md` page, not in an event.

---

## Eight Habits

Taken from a full reading of Ember's Chapter 1 (session 12). Every new event and room carries them. `python3 -I scripts/writing/structure.py <pages>` lists what a page is missing. It is a reminder and not a gate: when a habit doesn't fit, leave it out and say so in the report.

1. **Some characters already know.** Under each check, say who succeeds without rolling and who has Advantage. Ember does this about 150 times in one chapter. Use, in this order: something the party found or did earlier, by name; a language, a tool or a kind of spell; a proficiency; training the party is known to have. **DM Guide: The Party** has the facts. Write it for "a character who", never as if a named character were there or willing. Wording: `vecna-adventure-style` section 4.
   > - **Read the letters around the iron door:** The character automatically succeeds.
   > - **Can cast a Conjuration spell:** The character has Advantage on this check.
2. **A way on when the players are stuck.** Wherever they have to work something out, write one nudge that happens in the story: somebody says something, something moves, a room shows it again. Give the moment ("if nobody has remarked on it by the time they leave"). It repeats a clue and never gives the answer. **The DM never explains a rule of the story out of character** (user ruling).
3. **Point to the scene, not the page.** An event that uses a location lists its scenes with their rooms and what starts each. The room page names the scene's heading: "run **At the Table** in **The War Council**".
4. **The location's overview comes first.** Write it before the rooms. It gives the light, sound, ceilings, doors, who lives there and what changes everywhere. Each room then says only what is different.
5. **Rooms change with what has happened.** Each room ends with **What Changes Here**: one line for each outcome that alters it, alarm steps included. A room that nothing alters says nothing.
6. **Every fight has a way to end it.** Besides killing: something in the room that can be broken, shut, cut or used; a person who can be talked down; a door to get out by. Write what happens afterward for each. Give the fight one turn in the middle as well, at a fixed moment ("when the first of them falls", "at the start of round 3"), never rolled.
7. **A choice says what it closes.** Where a choice is made, tell the DM what it opens, what it rules out, and which page feels it.
8. **A short summary before each conversation.** One `[!social]` block per person, before their questions: what they want, what they know, what they won't say and what gets it out of them. Then the DM can run the talk in any order.

**Where Ember goes wrong, and we don't:** decisions left to the DM, moments rolled at random, the same tactics written twice, notes about the writing left on the page, and facts that disagree between two pages.

**Length of a box.** Ember's players hear about 100 words before they can act, and so do ours. Past 200, look for a place to stop: a question that needs an answer, a choice, something to look at.

---

## File Type Specifications

### 1. Chapter Overview (`overview.md`)

The landing page for the chapter journal. Opens with a `[!gamemaster]` block, followed by DM-facing backstory prose and sections. It has no player-safe `## Overview` (user ruling).

```markdown
# Chapter [N]: [Title]

> [!gamemaster]
>
> #### Requirements
> [Entry conditions: which chapter precedes this one and how Vecna's Link points here]
>
> #### Level
> *Chapter N is played at Level X. The party reaches Level X+1 at the chapter's close.* (Chapter 11 is the finale; no further level.)
>
> #### General or Threat
> [The general or threat, its role in the Ritual of Remaking, and any ally]
>
> #### Vecna's Link
> [Where the Link pulls the party in this chapter and how it is narrated. The DM Guide gives it two functions, guidance and bypassing protections. Its mechanics, the blessing (Advantage on Wisdom (Insight) checks and *See Invisibility* once per Long Rest), come from the Chapter 1 draft; use them as written and add no others.]
>
> #### Power of Secrets
> [The secrets this chapter highlights and where each is learned. Spend and keep rules live in the DM Guide; do not restate them.]

[DM backstory paragraphs. Present tense for ongoing situation; past tense for how it came to be.]

## Involved Characters
- **[NPC Name]** ([faction]) — [one-line role in this chapter]

## Dangers & Enemies
[Adversary roster summary: key factions and named opponents active in this chapter]
```

**Level line.** One level per chapter, 10 to 20, milestone advancement. Take levels from the facts sheet table. There are no Milestone Points and no XP.

**Chapter 9 and chapter 11.** Chapter 9 (Kas's betrayal) and chapter 11 (Sigil Penumbra) have little written mechanics. Where a heading would need a rule that does not exist, write "Not yet designed" and stop. Do not invent rules.

### 2. Event File (`ev-NN-event-name.md`)

One file per scene beat. File naming: zero-padded `ev-` prefix. Example: `ev-01-arrival-in-sigil.md` (illustrative).

```markdown
# [Event Name]

> [!gamemaster]**DM's Summary**
>
> This [Exploration/Combat/Social] Event occurs when [trigger condition]. In this Event, the party can:
>
> - [Bullet: what can happen, 3–6 items]
>
> #### Where It Happens
>
> - **[Scene heading]**, in **[Room]**: [what starts it]
>
> #### What This Event Reads
>
> - **[Outcome]**: [what it changes here]

### [Scene Name]

[1–3 sentences of DM framing: present tense, what is happening when the scene begins.]

> [!readaloud]
> [Opening narration. Second person, present tense, only what the characters perceive.
> NPC speech as nested > > blockquotes. Length fits the moment; end on something unresolved.]

[Follow-up DM prose, if needed. Keep it short; the content lives in the blocks.]

> [!social]**[Epithet]**
>
> [NPC Name] ([Alignment], [Ancestry], [pronouns]) :: [one-line summary]
>
> [How they behave, in a sentence.]
>
> - **Wants:** [from the party, now]
> - **Knows:** [what they'll tell]
> - **Won't say:** [what they hold back, and what gets it out of them]

> [!qna]**[Terse question]**
>
> [Optional narration beat.]
>
> > [NPC's answer in quoted speech.]

> [!exploration]**[Title]**
>
> Any character who makes a successful DC N [Skill] check knows [X].
>
> - **Critical:** [Additional detail on a critical success.]

> [!hazard]**[Title]**
>
> [Creature organisation. Then:]
>
> #### [Creature] Tactics
> At the start of combat, [creature] will [action].
>
> Over the course of combat, [creature] will prioritize:
> - [Action or ability]
>
> The battle ends when [condition].

### Concluding the Event

[1–3 sentences of DM prose wrapping up the scene.]

> [!gamemaster]**Event Outcomes**
>
> Mark each outcome that occurs. Later events read them.
>
> - **[Outcome Name]** — mark when [condition]. Read by **[Later Event]**.

> [!gamemaster]**Next Steps**
>
> [Named callout to the following event. If this event decides between two versions of the next moment, name the event for each outcome. Conditional: "If X occurred, proceed to the
> **[Event Name]** Event. If Y, proceed to **[Event Name]**."]
>
> #### Level Up
>
> *(Closing event of the chapter only.)* The party reaches Level [N]. Vecna's Link now points toward [the next chapter's destination, narrated as a sensation].

## Overview

[One sentence: the player-facing summary of what this event is about. "At a Glance" text.]

## Summary

[Journal entry. 1–4 sentences, first-person plural ("We traveled…", "We met…"). What the party remembers.]
```

**Secrets in events.** When the party can learn a secret, give the discovery its usual gate ("Any character who …") and add the DM line: tell the player, "You have learned a powerful secret." Name the secret flatly. Record it so the chapter's Power of Secrets heading lists it.

**Scene heading hierarchy:**
- `###` H3 = major narrative phase or branching condition (`### Opening Assault`, `### If the PCs Arrive at Night`)
- `####` H4 = named subsection inside a `[!gamemaster]` block (`#### Combat Phases`, `#### Active Ally`, `#### Applying Pressure`, `#### Level Up`)
- `> [!readaloud]` = narration block (every passage the DM reads aloud, including conditional variants introduced in DM prose)
- `> [!social]` + run of `> [!qna]` = NPC encounter and its topics
- `> [!exploration]` = check-based discovery
- `> [!hazard]` = combat, trap, or danger

**Event Outcomes** are named results the DM marks during play (for example, an ally surviving or a general escaping). Later events check them with: "If the party marked **[Outcome Name]**…". Keep exact names consistent across all files that reference the same outcome. *(Generic mechanic inherited from Ember; use it only where a later event actually reads the outcome.)*

**No `## Read Aloud` section.** The `[!readaloud]` blocks sit in the scene body at the moment they happen. The `## Overview` section's player-facing text is the "At a Glance" summary visible in the Codex. The `## Summary` section is the Journal Summary recorded on completion.

### 3. Area Overview (`area-overview.md`)

First page of every Location Journal. Covers all persistent location features. **Write it before any room.**

```markdown
# [Location Name] — Area Overview

> [!gamemaster]**Area Map Context**
>
> [Which events use this location. Where the party enters per event. Any map-layer notes.]

## Gameplay Details

The areas of [location] have the following features unless noted otherwise.

### Levels & Elevation
[Description]

### Illumination
[Description]

### Terrain
[Description]

### Inhabitants
[Base inhabitants.]

During the **[Event Name]** Event, the following also inhabit the area:
- [NPC or creature]

### Enemies
[Base state — "None" if the area is not always hostile.]

During the **[Event Name]** Event, the following enemies are present:
- [Creature]

### Rooms at a Glance

| Room | What is there | What it can change |
|---|---|---|
| **[A1: Name]** | [creatures, finds] | [outcome or alarm step that alters it] |

### [Named Location-Wide Mechanic]

[Prose description.]

> [!hazard]**[Mechanic Name]**
>
> [Rules for the mechanic — triggers, effects, resolution.]
```

### 4. Keyed Room (`[code]-[room-name].md`)

One file per keyed area entry. File naming: lowercase, zero-padded area code, hyphenated room name. Examples: `a01-entry-hall.md`, `a16-master-bedroom.md` (illustrative). **No conversations here:** they are in the event.

```markdown
# [Area Code]: [Room Name]

> [!gamemaster]**[The Room]**
>
> [Size, ways in and out, anything that differs from the area overview. Who is here.]

> [!readaloud]
> [What the characters perceive on entry. Leave out anybody who may not be here: the event has them.]

[Which scene happens here: "run **[Heading]** in the **[Event Name]** Event".]

> [!exploration]**[Title]**
>
> Any character who [does something here] and makes a successful DC N [Ability] ([Skill]) check [learns X].
>
> - **[Found or did something earlier]:** The character automatically succeeds.
> - **[Knows or can do something]:** The character has Advantage on this check.
>
> [What the players get if nobody succeeds and they are stuck.]

> [!hazard]**[The Fight]**
>
> **Creatures:** [who, with stat blocks, and how hard it is]
>
> - **[Who]:** [what they do first, then what they prefer]
> - **The turn:** [what changes at a fixed moment]
> - **Another way out:** [what in the room, or what said, ends it]
> - **Afterward:** [for each way it can end]

> [!gamemaster]**What Changes Here**
>
> - **[Outcome or alarm step]:** [what is different]

For the full sequence, refer to the **[Event Name]** Event.
```

### 5. Design Notes (`design-notes.md`)

Last page in every chapter journal. Contains all design rationale for the chapter, including what changed from the source adventure and why.

```markdown
# Design Notes: [Chapter Name]

## [Thematic Category]

***[Element Name].*** [Design note prose: what was wrong, what replaced it,
what it accomplishes, what future payoffs it plants.]
```

**Remix vs source.** Name the source element in plain words and cite where to find it in `sources/SOURCE_GUIDE.md`. Never paste source text (private-use rule). Rod-of-Seven-Parts mechanics do not carry over; say so where a source beat depended on the rod.

### 6. Flowchart (`flowchart.md`)

Second page in the chapter journal (after overview). Text diagram of the event sequence and its branches. Placeholder for now; becomes a Mermaid diagram in the HTML Artifact pass.

```markdown
# [Chapter Name] — Event Flowchart

Start → **Event 01 — [Name]** → branches:
  A: [condition] → **Event 02 — [Name]**
  B: [condition] → **Event 03 — [Name]**
         └── → **Event 04 — [Name]** (shared exit)
```

### 7. NPC Entry (`campaign/setting/npcs/NN-name.md`)

One file per NPC with a speaking role, numbered in chapter order (34 to 48 Chapter 4, 49 to 55 Chapter 5, 56 to 60 held for the Wild Cards, 61 to 65 Chapter 6, 66 onward Chapter 7 to Sigil). Source of truth is `campaign/Vecna__Eve_of_Ruin_Remix_-_NPC_Profiles.txt` (recalibrated in session 5) plus the approved voice doc in `.claude/skills/character-voices/voices/`. File naming: zero-padded `NN-` prefix, lowercase hyphenated name without quotes or apostrophes. The model is Ember's Notable Figures pages (Drevin Markus, Itakurius, Auria Fisher).

**Audience.** The whole entry is DM-only (user ruling: every document except the Players' Guide is DM-only). State a character's true identity and secrets plainly. Do not hide Kas or Devo'ssa behind a callout, do not write a cover-only persona, and do not end with a player-safe Overview.

**Voice of the article (user ruling, session 5, after the Kas pilot).** The lore sections (intro, Background, Personality, Connections) are written like an Ember Notable Figure: third person, an in-world scholar's encyclopedic voice, long flowing sentences (about 20 to 27 words), hedging only claim by claim ("is said to"), personality shown through deeds and reputation, connections about standing and tension, dry gentle wit allowed on minor NPCs, no bullets, no DM address, no play advice, no chapter-number narration. Everything that instructs the DM (how to play the NPC across chapters, the tells, Roleplaying, Voice) sits below the article in the DM zone.

```markdown
# [NPC Name]

> [!gamemaster]**DM's Summary**
>
> - **Role:** [general / ally / patron / quest-giver / other, with the chapter]
> - **Identity:** [alignment, ancestry, pronouns, exactly as the files write them; leave out any the files do not give]
> - **Affiliation:** [group; for a double identity give both, e.g. "Wizards Three (secretly Kas)"]
> - **Featured in:** [bold chapter and place names, comma-separated, chapters first in order]
> - **Stat block:** [bold stat block name, or "not yet written"]

[One paragraph, Ember voice: who they are, what they want, the truth about them stated plainly.]

## Background

[Their history before and up to the campaign, in time order, in the lorekeeper voice. Only what the files, the facts sheet or a user ruling give; the intro does not repeat it. A minor NPC with no recorded history gets one or two sentences, or the section is left out.]

## Personality

[One paragraph, two at most. Deeds and reputation, never keyword strings. Draws on Persona and Morale. Serious NPCs close on their want or their secret tension.]

## Connections

[One or two paragraphs on standing and tension, drawn from Relationships. Name people and groups in bold and point to their page; never restate a page.]

> [!gamemaster]**DM Notes**
>
> - **[Chapter or topic]:** [How the NPC plays there: behaviour, tells, hooks, what the party learns. Bold lead-ins, one bullet per chapter or topic.]

## Roleplaying

- **Resonance.** [What the players should feel.]
- **Emotions.** [...]
- **Motivations.** [...]
- **Inspirations.** [...]

## Voice

[The approved voice profile from `character-voices`, in its template. For a character who does not speak (Ker-arach, the Cosmic Horror) one line saying so. Omit the heading only while no voice is approved.]
```

**Lore only.** No encounters, tactics or stat blocks; the chapter that uses the NPC owns those. Give only what a file writes; never infer a fact, relationship or secret. When the entry and the voice doc disagree on a fact, the entry wins and the voice doc is fixed.

**Roster.** An NPC gets an entry only if they have a speaking role. A named character with no lines has none, and a character a player plays (Eleos) is not an NPC. Powers get an entry only when the party meets them (Tiamat, J'mon Sa Ord, whose true name is Devo'ssa). Characters without a profile wait for one; do not write an entry from nothing.

**Featured in:** Bold names, comma-separated, chapters first in order, then locations. If none, write "Background figure; no scripted appearance."

### 8. Faction Page (`campaign/setting/organizations/NN-faction.md`)

**Confirmed shape** (user, on the Wizards Three pilot). Faction pages in `campaign/setting/organizations/` follow this skeleton. An informal group (the Wizards Three are an alliance, not a faction) uses only the sections it has facts for. Never invent an emblem, rank, membership, founding date or tie to another faction.

```markdown
# [Group Name]

> [!gamemaster]**DM's Summary**
>
> - **Role:** [patron / ally / adversary, in one or two sentences]
> - **Key members:** [bold names]
> - **Featured in:** [bold chapter titles, with the chapter number]

[Identity sentence: what the group is. Say so plainly if it is an informal band and not an organization.]

## Aims and Methods
[What it wants and how it works, in the voice of `vecna-setting-style`. Point to the DM Guide pages that already cover the group by bold name; do not restate them.]

## [Base or Operations]
[Where it works from and what it does. Name the section for the thing, for example "The Sanctum".]

## Members
**Name** (alignment, ancestry, pronouns) [Two to four sentences from the NPC profile. Give only what a file writes; leave out alignment or ancestry when none is written. Never infer.]

> [!gamemaster]**DM Notes**
>
> - [DM-only truths and secrets, at the strength `vecna-setting-style` Section 6 calls for.]
```

No read-aloud on a faction page. Outside the two gamemaster callouts the page is player-safe: describe only the cover persona "Mordenkainen". Kas appears only inside those callouts.

### 9. Plane, World or Place Page (`campaign/setting/multiverse/NN-name.md` and `campaign/setting/places/NN-name.md`)

**Confirmed shape** (user, on the Astral Sea pilot). Lore only: names, places, history, institutions, cast and the rules of the place. No encounters, area keys or dice tables, because the chapter that uses the place owns those and may be rewritten. Write published canon in your own words and never paste it. Cross-refer by bold page name, not file path.

```markdown
# [Name]

> [!gamemaster]**DM's Summary**
>
> - **Role:** [what it is in the hunt]
> - **Featured in:** [bold chapter title (Chapter N, level L)]
> - **How reached:** [portal, ship, spell]
> - **Rule, [topic]:** [one short bullet per rule in play]

[Identity sentence: what it is and where it sits.]

**At a Glance**

- **Type:** [fragments only; include only the fields that apply]

## [H2s, general to specific]
[Prose.]

## Landmarks
**Name** (type). [One or two sentences.]

## Characters of Interest
**Name** (alignment, ancestry, pronouns). [One or two sentences from the NPC profile; only the fields a file writes.]

## In the Hunt
[Why the party goes; point to **The General Hunt** and **Vecna's Link**.]

> [!gamemaster]**DM Notes**
>
> - [DM-only truths; a Secret or Timeline only where earned.]

> [!readaloud]
> [Arrival, 80 to 100 words, second person, present tense, for a place the party enters. No names of NPCs or monsters.]
```

Aim for 700 to 1,100 words where files, the source or published canon back the page, and 300 to 500 where they do not. Anything unbacked goes on a "needs your input" list in the reply, never into the page.

---

## Cross-Document Callout Syntax

Events, rooms, and overviews call out to each other by **bold name**, never file paths. Foundry will eventually resolve these to journal page links. Names in brackets below are placeholders.

| Direction | Syntax |
|---|---|
| Event → next event | `If the party found the hidden entrance, proceed to the **[Event Name]** Event.` |
| Event → keyed room | `For the full area, see **A1 — [Room Name]** in the **[Location Name]** journal.` |
| Event → Area Overview | `Refer to the **[Location Name] Area Overview** for adversary rosters and map features.` |
| Keyed room → scene | `Run **[Scene Heading]** in the **[Event Name]** Event.` |
| Event → scene in a room | `**[Scene Heading]**, in **A1: [Room Name]**, when the party [does something].` |
| Chapter → chapter | `This outcome leads into **Chapter [N]**. See the **Chapter [N] Overview** for entry conditions.` |

---

## Chapter Progression

The campaign uses milestone advancement: **one level per chapter, 10 to 20**. No XP and no Milestone Points are tracked. There is no per-event award. The table lives in `.claude/skills/vecna-voice/references/vecna-facts.md` (Chapters). Each chapter overview states its level in `#### Level`, and the chapter's closing event states the level-up in `#### Level Up` inside **Next Steps**.

When a chapter is only partly run, the DM advances the party at the chapter's close; do not write partial-level rules. Level-up mechanics (what a level-up recovers) are not written for this campaign yet. Ask before adding any.

---

## Introduction, Guides and NPC Compendium

- **Introduction (split, finished).** The former single Introduction file is now four journals: `campaign/guides/dm-guide/` (Session 0, triggers, flaws, bonds and secrets, history, Vecna's roleplaying notes, adventure summary, the General Hunt, Vecna's Link, the Wizards Three, the Power of Secrets, pacing, non-deadly resolutions, the party), `campaign/guides/players-guide/` (spoiler-free), `campaign/setting/multiverse/` (one per plane or world) and `campaign/setting/organizations/` (one per faction or alliance). The Introduction's chapter titles are the remix titles. Pages carry their own names; the old 0.1 to 0.3 labels are retired.
- **NPC entries** (`campaign/setting/npcs/`): see File Type 7.
- **Guides** (`campaign/guides/`): the Players' Guide and DM Guide exist (see above). Do not add pages without an agreed outline.

---

## NPC Profiles in Event and Area Files

For a named NPC who appears within an event, their roleplaying profile goes in a `[!social]` block at the point where the party first encounters them. Use the epithet as the block title. The first line of the block body is the NPC header: `Name (Alignment, Ancestry, pronouns) :: one-line summary`.

```markdown
> [!social]**[Epithet]**
>
> [NPC Name] ([Alignment], [Ancestry], [pronouns]) :: [one-line summary]
>
> [How they behave, drawn from the NPC's Persona and Motivations, in a sentence or two.]
>
> - **Wants:** [from the party, now]
> - **Knows:** [what they'll tell anyone who asks]
> - **Won't say:** [what they hold back, and what gets it out of them]
>
> Any character who [does something] and makes a successful DC N Wisdom (Insight) check
> sees that [Name] is holding back [something specific, decided in the text].
```

**Resonance** is the most important dimension; it tells the DM what the players should feel toward the NPC (it is the first field in every Vecna profile). State it in the one-line summary or the opening sentence of the personality section. **Persona** in the Vecna profiles follows the pattern "To the world… To those they trust… Deep down…" (public face, trusted face, inner truth).

For standalone NPC pages, use File Type Spec 7 instead.

---

## Design Notes Philosophy

Design notes are a justification addressed to the DM of *why* a change was made and what it accomplishes. They appear in the `design-notes.md` page of each chapter journal.

### The Three Questions Every Design Note Answers

1. **What was wrong with the original?** Name the specific failure mode precisely.
2. **What did you replace it with, and why?** State the change and connect it to a design goal.
3. **What does this accomplish?** 2–4 distinct goals. If a change only accomplishes one thing, ask if it's pulling enough weight.

### Tone and Language

- Use **"has been intentionally [action]"** for deliberate omissions or restrictions.
- Name **player psychology directly**: "to ensure players don't resent X," "to prevent players from feeling deceived."
- **Anticipate community additions** you chose NOT to adopt, and explain why.
- **Foreshadow future payoffs** in the design note for the scene that plants the seed.

### What Not to Put in Design Notes

- Lore explanation — belongs in DM prose or a `[!gamemaster]` block in the relevant event
- Tactical DM advice — belongs in a `[!gamemaster]` block inline in the event
- Read-aloud text — never in design notes
- Summaries of what happens — the chapter overview does that

---

---

## Scene Writing Voice

Adventure text addresses the DM in second person. Present tense for static descriptions. Past tense only in backstory and chapter overview summaries.

Events describe what is happening when the PCs arrive — NPCs are mid-action. The world does not pause.

Every event file is written from scratch. No citations and no pasted source text: `sources/adventure-veor.json` is a private reference copy (see `sources/SOURCE_GUIDE.md`).

**Readaloud text** is written to be spoken to the players. Write only what the characters perceive — no DM knowledge, summary, or backstory. Present tense, second person ("you"). Length fits the moment: a door is two sentences, a set-piece can run many paragraphs. End in motion, on what someone does or says next, never on a punchline. **How the sentences sound is set by `vecna-voice`; load it before writing any prose.** NPC speech inside a readaloud block is written as nested `> >` blockquotes within the block. Every passage the DM reads aloud is a `> [!readaloud]` block; conditional variants are introduced in surrounding DM prose ("If X, read or paraphrase the following:") and are still `> [!readaloud]` blocks.

**NPC encounters** use `> [!social]` blocks, placed at the point of first contact or any time the party re-engages an NPC in a scene. The run of `> [!qna]` blocks that follows covers topics the players are likely to raise — write each answer as read-aloud: an optional narration beat, then the NPC's quoted words.

**Readaloud and dialogue density** (confirmed). Match Ember's density. The user's ruling: "a higher number of boxed text, verbatim dialogue and narrative sections."
- **Every beat the players experience gets a `[!readaloud]`:** arrivals, NPC entrances, reveals, the turn of a fight, discoveries, aftermath and departures. DM prose between blocks is one or two sentences of framing.
- **NPCs speak in their own words.** Wherever DM text would *describe* what an NPC says ("[Name] explains the faction"), write the speech verbatim inside a readaloud or qna answer.
- **Every `[!social]` block is followed by a run of `[!qna]` blocks**, one for each topic the NPC discusses and each question the players will obviously ask.
- **Every branch outcome gets its own conditional readaloud:** accept or decline, success or failure, capture or escape.
- **Findings are shown in voice.** An exploration check that reveals something ends with a nested `> >` quote of what the character perceives.

**Briefings.** Where a chapter opens with a briefing from the Wizards Three or another contact, write it as its own scene (`### The Briefing`):
- a line of DM framing
- a `[!readaloud]` of the meeting, with the brief as the contact's verbatim speech (what is known about the general, why the party, what is at stake)
- a `[!social]` block for the contact
- `[!qna]` blocks for the obvious questions (who, why us, what do you know, where do we start)
- a pointer into the next scene

Answers use only facts in the campaign files. Where a fact isn't stated, the contact deflects in character rather than inventing one. Before Chapter 9, no briefing leaks that "Mordenkainen" is Kas.

**Checks** go in `> [!exploration]` or `> [!hazard]` blocks. Never resolve a DM-side outcome with a die roll — zero-prep means the outcome is decided in the text.

---

## The Remix is a Whole

The remix is an integrated tapestry. A detail in Chapter 2 may be a load-bearing support for Chapter 9: Kas's manipulation of the party is staged early so that his betrayal lands later. Design notes must surface these connections. When designing any event or location, always ask: does this element appear again? When? Does removing it break anything downstream? If a future payoff exists, plant it in the design note for the event that introduces it. The same goes for secrets: a secret learned in one chapter may only matter when the party keeps it for Chapter 11.
