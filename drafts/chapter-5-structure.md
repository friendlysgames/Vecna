# Chapter 5 Structuring Document: The House on Gryphon Hill

Working document for the DM. It is a blueprint, not chapter text: no read-aloud, no stat blocks, no check numbers, no encounter numbers. It specifies every future file of the Chapter 5 chapter journal and its four location journals, then lists everyone who speaks and records who gets an NPC entry (item 43, decided). Nothing here is written to a campaign page.

---

## 0. Header and Status

**Status.** Third structuring pass, ready for your review. It follows the Ember page model in `adventure-reloaded` and `foundry-journal`. The spine is your draft "Old Shadows Surface" (four parts, sandbox, fixed outcomes). The classic module the draft descends from supplies lore, cast and the area numbering and names. It is never named or quoted here beyond a few words.

This pass applies your rulings on Daelilah's Kas moment (seed in Chapter 9, full in Chapter 10), Morana's departure from Escher and the Sending, module locations, the iron doors and the duplicate headings, the arcane batteries, the three restored draft mechanics, the diary dates, and a new set of secrets. S2 and S3 stand. S1 and S4 are now secrets about the people of the story, and your pick between the candidates in section 4 is open. Section 13 lists what is decided, by its old item number, and what is still open.

### Tags used in this document

| Tag | Meaning |
|---|---|
| (assumed) | One of the assumptions below. It stands unless you veto it. |
| (proposed) | My fixed result, name, area assignment or beat that closes a gap. Veto freely. |
| (invented) | New lore or a new beat with no backing in a file or in your draft. Strike it if you dislike it. |
| ask | A fact no file writes. It needs your answer. |
| (draft) | Taken from your draft as it stands. |
| (module) | Published canon the draft descends from. Private reference, never pasted. |
| (user ruling) | Your instruction in this session. |

Checks are written as who does what to learn what. The numbers are left to drafting.

### Decisions already made (yours)

| Topic | Decision |
|---|---|
| Source draft | "Old Shadows Surface" plus the outline |
| Spine | Four parts, sandbox hubs with no clock, fixed outcomes. The approach to the mausoleum carries the draft's one-hour budget as a countable rule (section 9). The module supplies lore, cast and area numbering. No hypnosis scene, card-draw conversions or random guises |
| Plan and ending | The Creature wants to erase Vasili and wear his life. Vasili sacrifices himself in the Apparatus and the Soul-Echo is destroyed. The Rod is destroyed with the machine |
| Party and focus (user ruling) | Morana leads the chapter and Daelilah supports. Morana stays secretless and gets no new secret. Her thread is one thing: her father Escher Belasco's service to Strahd (DM 18 calls it "her father's service to Strahd"). She left Escher in Chapter 1. Daelilah carries the Sunsword as a party tool and has no personal scene, no taunts aimed at her and no reserved emotional beat. Her Kas moment is in both chapters that hold Kas: the seed in Chapter 9, the full beat in Chapter 10. Her Survivor's Debt is untouched. Anya and Rudolph keep short hooks. The draft's fifth party member is dropped |
| Locations (user ruling) | Use the module's locations. Create a new one only where the module has none that would serve. Every keyed area here uses the module's number and name (section 5) |
| Lieutenant | Lord Godefroy's haunt fills the gap left by Azalin, who is not in Mordent in Chapter 5 |
| Wild Cards | The Barovia reunion stays. You will supply their profiles later |
| Secrets (user ruling) | The Creature's Plan (S2) and Released on Terms (S3, candidate 3A) stand. S1 and S4 are replaced by secrets about the people of the story, with the pick open (section 4) |
| Roster | Decided (item 43): the facts-sheet six plus Lord Godefroy. One-scene speakers are written inside the chapter text |

### Assumptions

| # | Assumption |
|---|---|
| A1 | **Dates (user ruling).** The diary keeps your draft's Barovian year numbers: the defeat entry is dated 736 and the split entry 756, with entries between. Barovian years are not mapped to the Realms calendar, and time moves differently in the Shadowfell, so the twenty years between the entries need not equal anything on the Material plane. The Material-plane count is separate: Strahd's rule ended 26 years ago (1491 DR, campaign year 1517 DR). Azalin's test and escape came after Strahd's, off the page. |
| A2 | **Sofya's Darklord line** names Lord Wilfred Godefroy and the Dark Powers' other prisoners (a creature on the moors, a scholar who knows too much). It does not say "fractured, broken", and it does not name Strahd. |
| A3 | **Godefroy** wants his wife and daughter Penelope laid to rest. The Creature keeps them bound in the House and holds them over him (invented). The party can turn him by freeing Penelope and appeasing Lady Godefroy. He speaks. |
| A4 | **Arlie Esterbridge** stays as a deceptive-spawn scene (your own creation). Whether he gets an entry is your call. |
| A5 | **Vasili's rooms.** He rented the room above the smithy before the split and moved to Heather House after. |
| A6 | **Link texts** for Chapter 5 are empty slots (section 10), not written. Vecna's Chapter 5 text is Daelilah's unbidden text, already written in the Vecna entry (section 10). |

### Target files and Foundry page order

- Chapter journal: `campaign/chapters/05-the-house-on-gryphon-hill/` with `overview.md`, `ev-01` to `ev-13`, `flowchart.md` and `design-notes.md`.
- Foundry page order: overview, events 01 to 13 in sequence, flowchart. `design-notes.md` is dropped at conversion.
- Location journals (each a separate Foundry entry, never inside the chapter folder): `campaign/locations/mordentshire/`, `heather-house/`, `house-on-gryphon-hill/`, `weathermay-mausoleum/`, each with `area-overview.md` and one keyed-room file per keyed area. File names carry the module's own area number (section 5).
- No location journals for Sigil (the Chapter 2 sanctum journal serves Events 1 and 13), the Academy or the Mists. Those scenes live inside their event pages (proposed).
- All file names, area assignments and outcome names below are (proposed) until you approve them. The module's numbers themselves are fixed.

---

## 1. `overview.md` spec

Title: `# Chapter 5: The House on Gryphon Hill`. One `[!gamemaster]` block, then backstory, Involved Characters and Dangers & Enemies. No player-safe Overview.

### The `[!gamemaster]` block, filled in

- **Requirements.** The party has finished Chapter 4. Chapter 4's closing event ends with a Link beat that points at Mordent and sends the party back to the Sigil sanctum (assumed, because Chapter 4 is being rewritten).
- **Level.** Chapter 5 is played at Level 14. The party reaches Level 15 at the chapter's close.
- **General or Threat.** The Creature Strahd, the Soul Harvester: the evil half of Strahd von Zarovich, split off by the Apparatus. He swaps the souls of Mordent's people with monsters and feeds the agony to Vecna's ritual. Ally: the Alchemist Strahd, who lives as Vasili von Holtz.
- **Chapter focus (user ruling).** Morana Belasco. Her tie to the campaign is her father Escher's service to Strahd, and every Morana beat in this chapter runs through it. She left Escher in Chapter 1. Daelilah supports; her Kas moment is seeded in Chapter 9 and played in full in Chapter 10, and Chapter 5 plants nothing of it.
- **Vecna's Link.** Narrated as a sensation, never as a rule. It shows the coast in a vision (Event 1), holds the heading through the Mists, wrongs the party near the Converted fisher, and peaks at the mausoleum. It also guides the party on to Dargaard Keep at the close. Link texts are slots (section 10).
- **Power of Secrets.** Four secrets (section 4): She Has Not Asked (S1, recommended, pick open), The Creature's Plan, Released on Terms, The Night on the Hill (S4, recommended, pick open). Two are about people of the story and none is tied to a player character. Spend and keep rules live in the DM Guide and are not restated. Morana holds no secret and gets none in this chapter (user ruling); she can still learn and hold the four chapter secrets like any other character. Daelilah's Survivor's Debt is untouched in Chapter 5.

### Backstory outline (DM prose)

1. **Strahd's fall.** The Wild Cards ended Strahd's rule in Barovia 26 years ago (the Material-plane count). The Dark Powers moved what remained of him into Mordent as a prisoner in Godefroy's domain. Barovia was his domain; it has since rejoined Faerûn.
2. **The work.** With the lich Azalin he spent years building the Apparatus at the House on Gryphon Hill. The diary dates the work in Barovian years, 736 to 756 (your draft; not mapped to the Realms calendar). It was meant to counterfeit a soul the Mists would not recognize, so that both prisoners could leave Mordent (the escape is in the draft's diary; the counterfeit reading is proposed).
3. **The split.** The diary's last entries (January 756) record the test. Strahd tested it first. It tore him into the Alchemist and the Creature. Azalin's own test and escape came after, off the page, and both of his halves got out of Mordent. Azalin is gone from Mordent and never appears.
4. **The Alchemist.** He woke in Docteur d'Honaire's care with his memories "behind glass", found his diary in the room he once rented above the smithy, and was taken in at Heather House. He is engaged to Virginia Weathermay.
5. **The Creature.** He took the Apparatus, moved it to the Weathermay Mausoleum and serves Vecna as the Soul Harvester. His private plan is to erase Vasili and wear his life, Virginia included.
6. **Godefroy.** The Darklord's haunt serves the Creature because the Creature keeps Lady Godefroy and Penelope bound in the House (invented mechanism, item 23).
7. **The missing pieces.** The diary's last page is torn out and hidden in the House. The Rod of Rastinon sits in a doctor's display case. The Ring of Reversion sits in Byron's safe.
8. **Escher Belasco.** In Barovia the Strahd who ruled turned the village bard Escher Belasco and kept him in the castle as consort and cupbearer; Escher confessed his fascination, and lived in dread of the catacombs where Strahd locked his castoff consorts (Escher's entry). Both halves of Strahd carry that memory: the draft gives the Creature Vasili's memories, and Vasili's are intact behind glass. Escher is Morana's father. He is in Evernight and is not in Mordent. Morana left him in Chapter 1 (user ruling). She was born after Strahd's rule ended, so neither half knew of her (Escher's entry says she was born in the years that followed; the structure draws the inference, proposed).

### Involved Characters (list shape: bold name, faction in parentheses, one-line role)

- **Vasili von Holtz** (Heather House): the Alchemist Strahd, the party's ally, who sacrifices himself.
- **The Creature Strahd** (Vecna's generals): the Soul Harvester.
- **Lord Byron Weathermay** and **Lady Virginia Weathermay** (House Weathermay): quest-giver and the Creature's target.
- **Docteur Germain d'Honaire** (Mordentshire): keeper of the Rod.
- **Sofya Kovachi** (Vistani): guide through the Mists, who traveled with the Wild Cards as a guide, and returns for the party.
- **Lord Wilfred Godefroy**, **Lady Godefroy** and **Penelope Godefroy** (the House's dead): lieutenant, banshee, child ghost.
- **Arlie Esterbridge** (the House): vampire spawn posing as a castaway.
- **Elwin Hobson**, **Father Joshua**, **Tobais**, **Dominic** (Mordentshire): clue givers.
- **The Wild Cards** (Van Richten's Academy): Amanya, Ireena, Ismark, Dae and Hyalma, the party's parents.
- **Alustriel**, **Tasha** and **"Mordenkainen"** (the Wizards Three): briefing and debrief.
- **Escher Belasco** (Evernight): Morana's father. Remembered and spoken of, never present.

### Dangers & Enemies

The Creature Strahd and his Soul-Echo form. Godefroy's haunt if the party fails to turn him. The Converted (villagers with swapped souls). The House's haunts and guardians: ghosts, ghasts, wraiths, a behir, vrocks, a bound deva, a mummy lord's court, lurkers and slimes. Two vampire spawn. The Mists themselves. These creatures follow your draft; the module's own occupants of each area are not carried unless section 5 says so (item 41, decided).

---

## 2. Event list

Thirteen events (proposed final list). The first six are linear. Events 7 and 8 are sandbox hubs with no clock and no required order. Events 9 to 13 resume the line, and the approach from Event 10 to Event 11 carries the one-hour budget. The Location journal column gives the keyed module areas each event uses.

| # | File | Type | Trigger | Location journal (keyed areas) | Level |
|---|---|---|---|---|---|
| 1 | `ev-01-the-vision-and-the-briefing.md` | Social | Chapter 4 closes; the Link stirs in the Sigil sanctum | none (Chapter 2 sanctum) | 14 |
| 2 | `ev-02-homecoming.md` | Social | The party steps through the portal | none | 14 |
| 3 | `ev-03-sofya-and-the-mists.md` | Social | Sunset at the western gate | none | 14 |
| 4 | `ev-04-the-summons.md` | Social | The wagon leaves the Mists | mordentshire (29, 2, 1, 2B, 2C) | 14 |
| 5 | `ev-05-heather-house.md` | Social | The party reaches the manor | heather-house (M1, M2, M3, M6) | 14 |
| 6 | `ev-06-the-alchemists-confession.md` | Social | A servant leads the party to Vasili | heather-house (M29) | 14 |
| 7 | `ev-07-mordentshire-investigation.md` | Exploration | Event 6 ends | mordentshire (24, 16, 26, 12, 22) | 14 |
| 8 | `ev-08-the-house-on-gryphon-hill.md` | Exploration | The party goes to the hill | mordentshire (39), house-on-gryphon-hill (42 to 47) | 14 |
| 9 | `ev-09-the-gathering.md` | Social | The party brings the Missing Page to Vasili | heather-house (M8), mordentshire (24) | 14 |
| 10 | `ev-10-the-serpents-triumph.md` | Social | After Ring Secured, the first of: the fisher test at the Wharf resolved, the party's first return to the Blackard Inn, or the first Short or Long Rest or first nightfall (fallback, proposed) | heather-house (M3) | 14 |
| 11 | `ev-11-the-weathermay-mausoleum.md` | Combat | The party reaches the mausoleum | weathermay-mausoleum (T1, T3, T4, T6) | 14 |
| 12 | `ev-12-the-soul-echo.md` | Combat | The Creature reaches 0 Hit Points | weathermay-mausoleum (T5) | 14 |
| 13 | `ev-13-the-price-of-redemption.md` | Social | The Apparatus is destroyed | mordentshire (38, 29), heather-house (M3) | 14 to 15 |

Every event page ends with `## Overview` and `## Summary`. The placeholder lines are given per event. Scene headings are in-fiction names, never "Combat" or "Rewards".

### Event 1: The Vision and the Briefing

- **Scenes (H3):** The Vision; The Briefing.
- **Readaloud beats:** the sanctum going still and the vision arriving (your vision paragraphs are raw material); the street, the tolling bell and the manor on the hill; the whispered line; the return to the sanctum; Alustriel's opening; "Mordenkainen" on why the Mists reject the Wizards Three's magic; Alustriel's portal offer and her remark about returning to the party's parents.
- **Social and qna:** Alustriel, Tasha, "Mordenkainen" (DM Notes name him Kas). Topics: What is a Domain of Dread? Why can't you open a portal there? Why the Academy? What do the Mists do? Who is the Soul Harvester? (The vision supplied the title and nobody in the sanctum can say more.) The briefing covers Domains of Dread only; transpossession is explained by Vasili in Event 6 (item 12, decided). Answers stick to the place and the vision.
- **Exploration:** any character who had the vision and works from architecture or history recognises a coastal Domain of Dread. A miss costs nothing, because Alustriel names Mordent anyway (proposed).
- **Hazards:** none.
- **Outcomes:** none.
- **Next Steps:** Event 2.
- **Link:** slot L1 (the vision itself). The vision's voice stays unnamed (item 24, decided).
- **Spoiler note:** the page may state Kas plainly in DM text. Nothing a player hears marks "Mordenkainen" as Kas.
- **Overview / Summary:** "The party sees a fogbound coast in a vision and learns where the next general hides." / "We saw a manor on a hill above a gray sea. Alustriel says it is Mordent, and the way in is through Barovia."

### Event 2: Homecoming

- **Scenes:** The Courtyard; Family Reunions; Hyalma's Word.
- **Readaloud beats:** arrival in the Academy courtyard with the restored silver dragon statue; Amanya's voice calling from the steps (item 25, decided); one reunion beat per family (Daelilah with Amanya and Ireena, Rudolph with Ismark and Dae, Anya with Hyalma; equal weight, none a spotlight); Morana's welcome as a guest, because she is not an Academy graduate (user ruling, item 42); Ireena's word to Morana (below); Hyalma sending word to Sofya.
- **Social and qna:** one `[!social]` per Wild Card (profiles pending). Topics: What happened to Strahd? What do you know of the Soul Harvester? Can you come? (No: the Dark Powers would not let them leave once they entered.) What can the Academy give us? Sofya traveled with the Wild Cards as a guide, not as a sixth member, and they say so (item 4, decided).
- **Fixed results (proposed):** each family scene gives exactly one thing. Amanya tells the party how the Sunsword ended Strahd's rule, as a tool for the road, not a personal beat for its bearer. Ismark gives Rudolph the lesson that a plan needs a second exit. Hyalma gives Anya the Academy's records on the Domains of Dread. The Academy gives a full Long Rest and no goods. Morana is offered a bed and a seat at the table.
- **Morana beat (proposed, invented):** if Morana gives her name, Ireena tells her the Wild Cards freed her father from Strahd's castle months after Strahd turned him, and could not cure him (Escher's entry). It is the party's first plain statement that her father's service to Strahd was something done to him. Morana decides what to say back. Nothing mechanical follows.
- **Secrets:** none learned here.
- **Hazards, Outcomes:** none.
- **Next Steps:** Event 3 at sunset.
- **Overview / Summary:** "The party returns to Van Richten's Academy and its families before the road to Mordent." / "We came home to Barovia. Our parents are proud and afraid, and they cannot follow us."

### Event 3: Sofya and the Mists

- **Scenes:** The Western Gate; Three Nights on the Road; The Border; Through the Mists.
- **Readaloud beats:** the Vistani wagon and Sofya's greeting; one campfire beat per night (Sofya's tales, the Mists and the Vistani pact, the border at dawn); the fog taking the world; the thinning fog and "Welcome to Mordent."
- **Social and qna:** Sofya. Topics: About Mordent? About the Mists? About the Domains? About Strahd? About the Wild Cards? Her Darklord line follows A2. The Mists connect Barovia and Mordent and the Vistani pact carries the party; nothing here calls the two domains adjacent (item 2, decided).
- **Exploration:** none. The Mists are narration plus the Link beat. They carry no check and no test (the draft's test belonged to the dropped party member).
- **Morana thread (proposed, invented):** on the second night Sofya, who knew Barovia, recognises the name Belasco and says a bard of that name was Strahd's cupbearer and heard what the castle's guests said after the second cup (Escher's entry gives the cupbearer and the listening; Sofya knowing him is invented). Sofya speaks to Morana, not about her. Morana decides what to say back. Nothing mechanical follows.
- **Secrets:** none learned here.
- **Hazards, Outcomes:** none.
- **Next Steps:** Event 4.
- **Link:** slot L2.
- **Overview / Summary:** "Sofya Kovachi guides the party through the Mists to Mordent." / "We rode three days with Sofya Kovachi and crossed the Mists. She told us the Dark Powers keep more than one prisoner in Mordent."

### Event 4: The Summons

- **Scenes:** The Road In; The Blackard; Two Men in Dark Blue.
- **Readaloud beats:** the village arriving out of the fog from the road (29; the place page's arrival text is a model); Sofya making camp on the road; the Greatroom (2C) and Dominic at the innkeeper's counter (2B); the guards' request.
- **Social and qna:** Dominic. Topics: Rooms and board (the party's rooms are the Cold Rooms, area 1, on the inn's second floor); What is wrong in the village? Lord Weathermay? He is one of the Fearfully Silent (module and draft): he answers the first two freely and whispers the third to any character who is kind to him or offers pay and succeeds on a check; a miss leaves the guards to say it. The guards deliver the summons.
- **Fixed results (proposed):** the guards escort but never force. If the party declines, they leave a standing invitation, and Sofya arrives at the inn that evening with the same advice. The party goes the next morning. No outcome is marked either way.
- **Hazards, Outcomes:** none.
- **Next Steps:** Event 5.
- **Overview / Summary:** "The party arrives in Mordentshire and is summoned to Heather House." / "We reached Mordentshire. The village is frightened, and Lord Weathermay's guards came to the Blackard for us."

### Event 5: Heather House

- **Scenes:** The Parlor; An Awkward Introduction.
- **Readaloud beats:** the manor on its cliff and the gatehouse (M1); Mistress Ardent greeting the party in the courtyard (M2; module cast, proposed); the anteroom (M3); the parlor (M6), Byron by the fire and Virginia at the window; Byron's request (the changed townsfolk, the missing, the reward); Vasili freezing in the doorway at the Sunsword; Byron's introduction; Vasili's excuse and exit.
- **Social and qna:** Byron, Virginia, Vasili. Byron topics: What is happening? What do you want? Who is Vasili? The reward. Byron says he likes Vasili and does not trust him (item 13, decided). Virginia topics: About Vasili? She pleads that he is a victim. What do you make of him? (the S1 gate, below).
- **Exploration:** none.
- **Secrets:** S1 (She Has Not Asked, recommended). Any character who is gentle with Virginia once Byron has made his request and asks what she makes of Vasili learns it. No check. Fallback in Event 6.
- **Hazards, Outcomes:** none.
- **Next Steps:** a servant arrives with Vasili's request; Event 6.
- **Overview / Summary:** "Lord Byron Weathermay asks the party to learn what is changing his village." / "We met Lord Byron Weathermay, his daughter Virginia and her fiance Vasili, who went white at the sight of the Sunsword."

### Event 6: The Alchemist's Confession

- **Scenes:** In Vasili's Room; The Confession; Morana's Moment; Trust and Verification.
- **Where:** the Alchemist's Room (M29), upstairs on the upper level (proposed).
- **Readaloud beats:** the servant (Mistress Ardent, proposed) leading the party upstairs; Vasili pacing and his eyes on the Sunsword; "I am Strahd. Or what's left of him."; his account in short beats, including what transpossession is; the turn to Morana (below); his plea; one conditional beat for each outcome below.
- **The turn to Morana (fixed beats, all (invented) unless a file is cited):**
  1. Vasili asks the party's names. At "Belasco" he stops.
  2. He says the man he was turned the village bard Escher Belasco and kept him in the castle as consort and cupbearer (Escher's entry).
  3. He remembers what Escher feared: being locked in the catacombs with the castoff consorts when he was no longer wanted (Escher's entry).
  4. He remembers that Escher confessed his fascination (Escher's entry), and that the man he was took the confession as his due (invented).
  5. He remembers that the cupbearer listened to the castle's guests, and that the man he was used what Escher heard to read them (invented).
  6. He knows nothing of a daughter. The Wild Cards ended Strahd's rule before Morana was born (Escher's entry). He says nothing of her mother, of how she came to be what she is, or of any kinship with Strahd (item 40, decided).
  7. He does not ask Morana to forgive him. He says only that what was done to her father was done, and that it is hers to carry or put down.
- **Social and qna:** Vasili. Topics: The monster the Wild Cards fought; The Apparatus (Azalin built it with him, and Azalin is gone); What transpossession is; The Creature; Why us; The diary; What he cannot remember (the Rod and the Ring); Escher.
- **Fixed results:** Morana's reply decides the branch. If she is silent, the first character who speaks to Vasili afterwards decides. If no character speaks, the scene ends in silence and marks Hostility (proposed fallback). Compassion marks **Vasili Met With Compassion**. Hostility marks **Vasili Met With Hostility**. In both cases he gives the same help; only his later lines change.
- **Exploration (verification, never a fail state):** *Detect Thoughts* shows guilt, fear and fragmentary memories of being Strahd. *Zone of Truth* makes him speak honestly. Sofya confirms soul-splitting is possible. His books on psychology and science and the page on hypnotic procedure in M29 corroborate him with no magic (the module's room contents; item 11, decided: no separate laboratory).
- **Secrets:** fallback for S1. Any character who asks Vasili whether Virginia knows what he is hears that she has never asked, and that he has let her not ask. No check (invented). Vasili's account itself is not a secret.
- **Outcomes:** Vasili Met With Compassion or Vasili Met With Hostility.
- **Next Steps:** Events 7 and 8 in either order (the party sets out); Event 9 once the Missing Page is read.
- **Link:** slot L3 (the Link splits in two near Vasili).
- **Overview / Summary:** "Vasili von Holtz reveals that he is the good half of Strahd von Zarovich, owns what he did to Morana's father, and asks the party to stop the other half." / "We learned that Vasili is a piece of the monster our parents fought. He remembers Morana's father, and he is begging us to help him end the rest."

### Event 7: Mordentshire Investigation (hub)

- **Scenes (any order):** The Wharf (24); The Smith's Order and The Room Above the Forge (16); The Alienist's House (26); The Burned Church (12); The Bookshop (22).
- **Readaloud beats:** one arrival beat per site; the Converted fisher's unblinking smile; the diary's discovery; the Rod in its case; Joshua's whispered account.
- **Social and qna:** Elwin Hobson (the ironwork, delivered by night); d'Honaire (patient notes, the Rod, mesmerism); Father Joshua (the Creature and cargo at the mausoleum); Tobais (the plans, and the Godefroy story). Each `[!social]` is followed by its qna run.
- **Exploration (who does what to learn what):** a character who asks the fishers kindly hears of strange lights near the Weathermay estate. A character who asks Elwin about unusual work and succeeds on a Persuasion check learns the order came two weeks ago, carried Byron's seal and went to the mausoleum at night. A character who searches the room above the forge finds the diary and a smithy receipt. A character who asks d'Honaire about his patients and succeeds on a Persuasion check hears of grinding stone from the mausoleum. A character who calms Father Joshua and succeeds on a Persuasion or Intimidation check hears what he saw carried into the crypt. A character who studies Tobais's plans and succeeds on an Investigation check sees the walls and lower level are too extensive for a family crypt. Section 9 gives the fixed results. Each clue source is one of seven: the Wharf rumor, Elwin, d'Honaire's notes, Joshua, Tobais, the House's tracks (46L) and the fisher's testimony (Event 9). **Any two** mark **Mausoleum Located**.
- **Hazards:** the Converted fisher (optional, 24). He flees into the water if confronted. If cornered he fights, but at 0 Hit Points he falls Unconscious and stable, never dead (proposed).
- **Outcomes:** Diary Recovered; Rod Recovered (or collected at the Gathering, Event 9); Mausoleum Located.
- **Next Steps:** Event 8, then Event 9 once the Missing Page is read (only Event 8 marks it). Event 7's sites remain open until Event 10 begins. No clock before then.
- **Link:** slot L4 (all four feel the fisher's wrongness, item 5, decided).
- **Overview / Summary:** "The party investigates the village's clues." / "We found Vasili's diary, a crystal rod and a pile of signs pointing at the Weathermay crypt."

### Event 8: The House on Gryphon Hill (hub)

- **Scenes:** The Hill (39, 42); The Main Floor (42A to 42N); The Second Floor (43A to 43J); The Roof and the Chapel (44, 45); The Cellar (46 to 46L); The Long Way Out (47). Each scene points to its keyed rooms.
- **Readaloud beats:** the approach up Gryphon Road under lightning; one beat per zone's first echo (section 9); each keyed room's own beat lives in its file.
- **Social and qna:** Godefroy through his portrait (42F), Lady Godefroy (43E), Penelope (43H), Arlie (43J), the Deva (45).
- **Godefroy qna (42F):** Who are you? What does the Creature hold over you? Where is he now? How is a prisoner of the Mists ever freed? He answers the second and fourth only if the party has met Lady Godefroy or Penelope; otherwise he only orders them out.
- **Exploration (who does what to learn what):** a character who searches the desk in 46F finds the Missing Page. A character who studies the blueprints in 46F and succeeds on an Intelligence (Arcana) check sees that the machine was moved out whole by wagon, which supports the tracks clue and adds no clue source of its own. A character who follows the gouged tracks in 46G or 46L with Survival learns they run toward the Weathermay estate (a clue source). A character who examines the portrait in 42F notices a peephole, and one who works the flue in the fireplace finds the secret passage (42L).
- **Secrets:** S3 (Released on Terms). Any character who asks Godefroy how a prisoner of the Mists is ever freed, once the party has met Lady Godefroy or Penelope, learns it with no check. Fallback in Event 13.
- **Hazards:** the House is a dungeon crawl. All encounters are in section 8. The Mummy Lord never pursues beyond the cells (46J) (fixed). Long Rests inside the House always fail to restore anything because of the nightmares. The party can retreat at will.
- **Outcomes:** Missing Page Found; Penelope Freed; Lady Godefroy Appeased; Mausoleum Located (only if the tracks clue completes the second clue, per the registry in section 3).
- **Next Steps:** Event 9 once the Missing Page is read; Event 7 sites remain open.
- **Overview / Summary:** "The party explores the haunted manor where the Apparatus was built." / "We fought through the House on Gryphon Hill and found the torn page and a trail leading to the Weathermay estate."

### Event 9: The Gathering

- **Scenes:** The Missing Page; What Vasili Remembers; The Ring; A Glimmer of Hope.
- **Where:** the Study (M8) at Heather House for the Gathering, including the Rod handover if the Rod is still to be collected; the Wharf (24) for the fisher. The Sanitarium (26) is only Event 7's route to the Rod.
- **Readaloud beats:** Vasili reading the page ("To wear my happiness like a crown"); his tears and recovered memories; Byron handing over the Ring; the soul torn from the fisher; the fisher waking and speaking.
- **Social and qna:** Vasili, Byron, the fisher, and d'Honaire if the Rod is still to be collected (see the Rod result below). Byron topics: Why the Ring, what does it do, who ordered the ironwork (he did not).
- **Fixed results (proposed):** presenting the Missing Page needs no check and Byron hands over the Ring (item 32, decided). If the party withholds it, Byron refuses until Virginia, told everything by the party, asks him to. The Ring always changes hands, and the branch decides only whether **Byron Read the Page**. The Ring is never stolen. Vasili does not go to the wharf: he stays at the manor.
- **The Rod (proposed):** if **Rod Recovered** is not marked when the Gathering begins, Vasili asks d'Honaire for the Rod in person at the Gathering, d'Honaire attends at Byron's request as the village's physician, and he hands it over there. No check. Event 7's Persuasion route is a shortcut, never a gate.
- **Exploration:** none beyond the diary comparison if the diary is held.
- **Secrets:** S2 (The Creature's Plan), with a fallback in Event 11.
- **Reads (proposed):** Missing Page Found (the Gathering opens on it). Diary Recovered: if marked, the party can lay the diary beside the page, and the comparison confirms the page is in Vasili's hand; nothing else follows. Rod Recovered (the Rod result above). Vasili Met With Compassion or Vasili Met With Hostility: only Vasili's tone changes, warm and leaning on the party if Compassion, formal and guarded if Hostility; the information he gives is the same.
- **Outcomes:** Ring Secured; Fisher Saved; Byron Read the Page; Mausoleum Located (if the fisher's testimony completes the second clue) and Rod Recovered (each if not already marked).
- **Fisher test (proposed):** the fisher test at the Wharf (24) is a fixed scene: the party carries the Ring from the Study to the Wharf, and the Ring frees the fisher, which marks Fisher Saved. Its result is read by Event 10.
- **Next Steps (proposed fixed rule):** Event 10 triggers on the first of three things after Ring Secured: the fisher test at the Wharf is resolved, the party first returns to the Blackard Inn, or (fallback) the party first takes a Short or Long Rest or night first falls, wherever the party is. If the fallback fires first, Fisher Saved stays unmarked unless already marked. Fisher Saved is therefore always decided before Event 10 reads it, and the chapter never stalls if the party stays at Heather House.
- **Link:** none planned.
- **Overview / Summary:** "The missing page reveals the Creature's plan, and the party gets the Ring of Reversion." / "The torn page shows the Creature means to take Vasili's life. We have the Ring, and it worked."

### Event 10: The Serpent's Triumph

- **Scenes:** The Hall in Ruins; The Note; What Byron Saw.
- **Trigger (proposed):** after Ring Secured, whichever comes first: the fisher test at the Wharf is resolved; the party first returns to the Blackard Inn; or, as the fixed fallback, the party first takes a Short or Long Rest or night first falls. If the fallback fires first, Fisher Saved stays unmarked unless already marked. Fisher Saved is decided before this event reads it, so the event always fires.
- **Where:** the Anteroom (M3), smoking and empty of foes (the module's room is intact; the attack is the chapter's).
- **Readaloud beats:** servants fleeing and smoke from a wing; Byron wounded on the floor; the note pinned by a spectral dagger; Byron's account.
- **Social and qna:** Byron (and the servant who tends him). Topics: What did he look like? Where did they go? The note.
- **Exploration (Byron's stabilization, restored from the draft as a fixed rule, proposed):** a servant tends Byron, but only the party can stabilize him. Any character who tends Byron and succeeds on a Wisdom (Medicine) check, or casts a healing spell on him, stabilizes him. Each character may try once. If someone stabilizes him, **Byron Stabilized** is marked and he tells everything at once. If no one succeeds, or no one has healing magic, **Byron Left to Rest** is marked: he sleeps, tells everything after one hour of rest, and that hour spends the party's budget (see the clock below). If the party leaves without waiting, the Link carries them to the knoll (L5) and Mausoleum Located is marked, and Byron's account is lost. Either way the party never lacks the information it needs.
- **The one-hour budget (restored from the draft as a countable rule, proposed):** the hour starts when the party leaves the Anteroom after finding Byron. It is **held** if the party goes from the Anteroom to the knoll (T1) without doing any of four things: taking a Short or Long Rest; waiting for Byron (Byron Left to Rest); visiting any site in Mordentshire; or entering any area of the House on Gryphon Hill. Casting preparatory spells, tending the wounded and planning in the Anteroom take nothing from the hour. Any one of the four marks **Hour Spent**. The consequence is in Events 11 and 12 and is never worse than one fewer round of preparation.
- **Fixed results (proposed):** Virginia is not in the hall (item 14, decided), because she and Vasili have been taken. If Mausoleum Located is not marked, Byron names the family crypt when he speaks. The Creature does not start the machine until the party arrives, so Short and Long Rests at Heather House are allowed (in the guest rooms, M26), but each one marks Hour Spent.- **Reads (proposed):** Ring Secured (always marked by now). Mausoleum Located (the crypt line above). Byron Read the Page: if marked, Byron opens by saying he read the page and believed it too late; if not, he says he did not look and should have listened to Virginia; he names the crypt either way. Fisher Saved: if marked, the freed fisher is among the servants and confirms that the Creature's wagon went up the hill; he adds nothing else. If not marked, he is not there.
- **Hazards:** none.
- **Outcomes:** Byron Stabilized or Byron Left to Rest; Hour Spent (if triggered, here or in Event 11).
- **Next Steps:** Event 11 whenever the party walks up the hill.
- **Overview / Summary:** "The Creature takes Vasili and Virginia and invites the party to watch." / "We came back to a wounded Lord Weathermay and a note signed 'S.' The Creature wants an audience."

### Event 11: The Weathermay Mausoleum

- **Scenes:** The Knoll of the Dead; The Open Doors; The Stage; The Creature's Welcome; Phase One.
- **Where:** the wagon path and Entrance (T1), the Narthex (T3, the stage), the Nave (T4), with Godefroy's haunt rising from the Paupered Dead (T6). The Apparatus waits in T5, behind its shield.
- **Readaloud beats:** the knoll, the green light and the brass plaque on the east door, naming Virginia's mother, seen as the party rounds the mausoleum to the south face (T1, proposed); the open doors (T1); the Narthex platform and the Creature's greeting and speech (T3); the Nave with Virginia chained to the upright bronze coffin (T4), and the glow of the Apparatus and Vasili in the pod below it, seen from the stair (T5, proposed; the pod is open if the hour is held and sealed and glowing if Hour Spent is marked); Morana's reply branch; Godefroy's choice; one phase-ending beat.
- **Social and qna:** the Creature (brief qna runs only if the party talks before the fight). Virginia, chained in T4, answers any character who is kind to her (the S4 gate). Godefroy's haunt appears (encounter in section 8, turn condition in section 9): he turns if **Penelope Freed** and **Lady Godefroy Appeased** are both marked, and otherwise fights as the Creature's lieutenant.
- **Morana beat (proposed, invented):** the Creature smells Escher's blood in her and speaks of the consort who loved him: the cupbearer who poured for him, who confessed his fascination (Escher's entry), and who never asked what became of the others. That Escher loved him, and that the Creature recognises her by it, is invented. The beat points at the dread of the catacombs (Escher's entry) and never at her mother or her birth (item 40, decided). Fixed reply per answer: defiance (he names her father's fear and moves on), silence (he remarks that her father went quiet too), immediate action (he answers the strike with one remark and nothing more). Her answer decides nothing mechanical.
- **Exploration:** the four arcane batteries in the Nave (T4); Virginia's chains (T4). Destroying any battery before Phase Two marks **Batteries Destroyed**. Destroying three or more also marks **Shield Weakened**. Freeing Virginia marks **Virginia Freed**.
- **Hazards:** Phase One (boss-design build), fought in T3 and T4. The Apparatus's shield, in T5, is impenetrable in this phase. The Creature's taunts in Phase One follow the same rule as Phase Two (Event 12): aimed at the party at large, never at Daelilah or the Sunsword.
- **Secrets:** S4 (The Night on the Hill, recommended) is learned in the Nave (T4): any character who frees Virginia, or speaks to her while she is chained, and asks about the vault learns it with no check (invented). Fallback in Event 13. The fallback gate for S2 is the Creature's speech (T3): any character who listens and succeeds on a Wisdom (Insight) check.
- **Reads:** Penelope Freed and Lady Godefroy Appeased (together they decide Godefroy Turned); Hour Spent (the pod).
- **Outcomes:** Godefroy Turned; Batteries Destroyed; Shield Weakened; Virginia Freed; Hour Spent (if it has not been marked already).
- **Next Steps:** Event 12 when the Creature reaches 0 Hit Points.
- **Link:** slot L5 (the pull peaks).
- **Overview / Summary:** "The party faces the Creature Strahd in the Weathermay Mausoleum." / "We found the Apparatus under the Weathermay crypt. The Creature talked about Morana's father, and then we fought."

### Event 12: The Soul-Echo

- **Scenes:** The Creature's Last Form; The Rod in the Machine; The Golden Light; What the Machine Left.
- **Where:** the Hall of the Glorious Dead (T5): the party descends the 20-foot stair to the Apparatus, and the aftermath stays in the same room. Virginia is chained in T4 (Event 11). If Virginia Freed is marked she is with the party in T5. If not, she stays in T4 until the golden surge snaps her chains, and she comes down the stair to T5 at the end of the scene (proposed).
- **Readaloud beats:** the vortex of shadow; the Soul-Echo's voice; the Rod going in; the Apparatus turning gold; Vasili stepping out and meeting his other half; "It ends now."; his farewell (one variant per outcome); the explosion; the crater and the blade.
- **Social and qna:** Vasili's farewell only.
- **Exploration (who does what; the draft's contested-check structure, with fixed modifiers):** a character holding the Rod stands at the control panel and contests the Soul-Echo's will; allies guard that character and give the Help action. The party needs three successes (the draft's count).
  - **Batteries Destroyed:** the Soul-Echo has disadvantage on its contested checks (item 33, decided).
  - **Shield Weakened:** the Apparatus's shield is weakened in Phase Two. The draft gives no effect, so the plan fixes one (proposed): the Soul-Echo loses its first lair action. Otherwise the shield falls only to the overload.
  - **Godefroy Turned:** the Rod-bearer has advantage on the contested checks (proposed).
  - **Adjusting Difficulty (restored from the draft, fixed triggers, proposed):** if the Rod-bearer fails two contested checks in a row, the successes needed drop to two, and successes already scored count. If the Rod-bearer succeeds on the first two checks in a row, the Soul-Echo uses its push effect once after the second success: the Rod-bearer must succeed on a Strength saving throw or be pushed away from the Apparatus and spend movement to return before the third check. The push is used once and never again. The two triggers cannot both occur.
  - **Hour Spent:** Phase Two normally opens with one round in which the Soul-Echo takes no action while the Creature's form dissolves into the vortex, and the party may move, take positions and prepare. If Hour Spent is marked, that round does not occur and the Soul-Echo acts on the first round (the draft's "less time to save him", fixed as one fewer round of preparation, proposed).
- **Hazards:** Phase Two, the Soul-Echo (boss-design build), with its lair actions ordered, not rolled.
- **Phase Two taunts (proposed):** the Soul-Echo's taunts are aimed at the party at large and at the Rod-bearer by role, never at Daelilah by name and never at the Sunsword, and none is her personal beat. One fixed line each, spoken in order at the first, second and third contested check made: first, "Every voice in this house is mine, and soon yours will be too." Second, "Hold the shaft as long as you like, bearer. The glass remembers every hand that tried." Third, "You push a key into a lock that was cut for me." The words are placeholders for drafting, since the Creature has no approved voice.
- **Secrets:** none learned here.
- **Reads (proposed):** Rod Recovered (always marked by now, so a character always holds the Rod). Batteries Destroyed, Shield Weakened and Godefroy Turned (the modifiers above). Hour Spent (the opening round). Vasili Met With Compassion or Vasili Met With Hostility (his farewell is warm or formal, and says the same thing). Virginia Freed: if marked, she is with the party in T5 and he speaks his last words to her within reach; if not, he speaks them up the stair to T4, where she is still chained, and the golden surge snaps her chains as he goes. She comes down the stair to T5 at the end of the scene.
- **Vasili's last words to Morana for Escher (proposed, invented):** he turns to Morana after Virginia and gives her a message for Escher: the man who kept him is gone, and what is left of him is sorry. He asks nothing. The message is short enough for a Sending. It is recorded as a message the party carries. There is no delivery scene in Chapter 5. Morana decides whether she will carry it. The words are spoken whether or not she answers.
- **What the Machine Left (item 45, decided):** beside the control panel in T5 lies Vecna's generic order for Chapters 5 and 6, found automatically in the aftermath. Its text is the Vecna entry's (`campaign/setting/npcs/73-vecna.md:57` and `:103`) and is not written here.
- **Outcomes:** none. The ending is fixed: Vasili dies, the Soul-Echo is destroyed, the Apparatus is destroyed, the Rod is destroyed with it (item 8, decided).
- **Next Steps:** Event 13.
- **Overview / Summary:** "The party must use the Rod of Rastinon to overload the Apparatus." / "We drove the Rod into the machine. Vasili chose to take the Creature into the light with him."

### Event 13: The Price of Redemption

- **Scenes:** The Cliffs of Heather House; The Road Back; The Sanctum; Level Up.
- **Where:** the estate cliffs (38) for the funeral; the Anteroom (M3) for Byron's thanks; Roads Out of Town (29) for Sofya's return and the party's departure; the Sigil sanctum for the debrief.
- **Readaloud beats:** the funeral on the cliff and Virginia's rose; Byron's thanks and the reward; Virginia's words (variant per outcome); Morana's moment with Virginia (below); Sofya's return and the Mists (the Dark Powers let the party go, item 3, decided); the Academy courtyard and the Wild Cards (always occurs, because the portal is there); the sanctum and the debrief; Tasha's Sending (below).
- **Morana's moment (proposed, invented):** Virginia asks Morana what Vasili said to her at the end. Morana gives it or keeps it. One conditional beat per outcome: if Compassion, Virginia hears that he was gentle with her; if Hostility, she hears that he was formal and exact, and that he did not flinch. Nothing else follows.
- **The Sending for Escher (proposed, invented):** at the debrief Tasha offers a Sending to anyone the party wants to reach, and Morana may use it to carry Vasili's message to Escher in Evernight. If she sends it, **Message Sent** is marked. If she declines, it is not. Nothing mechanical follows either way, and Escher's reply, if any, belongs to a later chapter. Escher stays offstage in Chapter 5 (item 39, decided).
- **Social and qna:** Byron, Virginia, Sofya, the Wild Cards, Alustriel, Tasha, "Mordenkainen". Topics at the debrief: How did you do it? What was the Apparatus? What do we do next? Byron answers about his wife, Lady Elise, at the cliffs (S4 fallback). Sofya answers how the party is allowed to leave Mordent (S3 fallback).
- **Exploration:** any character who watches "Mordenkainen" at the debrief and succeeds on an Insight check notices his questions are only about killing generals efficiently. It has no mechanical effect (item 18, decided).
- **Fixed results:** Alustriel says "another general has fallen" and does not number the generals (item 7, decided).
- **Secrets:** fallbacks only: S3 from Sofya, S4 from Byron. Any character who asks gets them with no check.
- **Outcomes:** Message Sent (if Morana sends it). Reads Penelope Freed, Virginia Freed, Byron Read the Page, Vasili Met With Compassion, Vasili Met With Hostility, Godefroy Turned, Ring Secured.
- **Next Steps:** `#### Level Up`: the party reaches Level 15, and Vecna's Link now points toward Krynn and Dargaard Keep, narrated as a sensation (slot L6). Then Chapter 6.
- **Overview / Summary:** "The party buries Vasili, returns to Sigil and reports to the Wizards Three." / "We buried Vasili above the sea. The Soul Harvester is gone, and Alustriel has our next target."

---

## 3. Event Outcomes registry

Names are written once and reused verbatim. An outcome appears only where a later event reads it, with one exception: Message Sent is kept for a later Escher scene.

| Outcome | Marked in | Marked when | Read by |
|---|---|---|---|
| Vasili Met With Compassion | 6 | Morana (or, if she is silent, the first character who speaks to Vasili) answers with compassion | 9, 12, 13 |
| Vasili Met With Hostility | 6 | Morana (or the first speaker) answers with hostility, or nobody answers (proposed fallback) | 9, 12, 13 |
| Diary Recovered | 7 | The party takes the diary from the room above the forge (16) | 9 |
| Rod Recovered | 7 or 9 | d'Honaire hands over the Rod, in Event 7 or, if it is not in hand by then, at the Gathering in Event 9 when Vasili asks him (proposed) | 9, 12 |
| Mausoleum Located | 7, 8 or 9 | Any two of the seven clue sources listed in Event 7. It is marked in whichever of Events 7, 8 or 9 completes the second clue: the House's tracks (46G or 46L) come in Event 8, the fisher's testimony in Event 9. It is also marked in Event 10 if the party leaves without waiting for Byron and the Link carries it to the knoll (proposed) | 10 |
| Missing Page Found | 8 | The party opens the concealed drawer in 46F | 9 |
| Penelope Freed | 8 | The party escorts Penelope off the grounds | 11, 13 |
| Lady Godefroy Appeased | 8 | The party shows the banshee compassion | 11 |
| Ring Secured | 9 | Byron hands over the Ring | 10 (a precondition of its trigger), 13 |
| Byron Read the Page | 9 | The party shows Byron the Missing Page. Not marked if the party withholds it and Virginia asks him instead | 10, 13 |
| Fisher Saved | 9 | The Ring frees the fisher at the Wharf (24). Always decided before Event 10, because Event 10 triggers on the first of: the fisher test resolved, the party's first return to the Blackard Inn after Ring Secured, or the fallback (first Short or Long Rest or first nightfall after Ring Secured). If the party reaches the inn or the fallback first, it stays unmarked unless already marked (proposed) | 10 |
| Byron Stabilized | 10 | A character succeeds on a Wisdom (Medicine) check on Byron or casts a healing spell on him (restored from the draft, proposed) | 10 |
| Byron Left to Rest | 10 | No one stabilizes Byron, so he sleeps and tells everything after one hour. The hour is spent (proposed) | 10 (spends the hour) |
| Hour Spent | 10 or 11 | After Event 10's account and before the party enters T1, it takes a Short or Long Rest, waits for Byron (Byron Left to Rest), visits any Mordentshire site, or enters any area of the House on Gryphon Hill. Restored from the draft's "more than an hour" (proposed) | 11 (the pod), 12 (the opening round) |
| Godefroy Turned | 11 | Penelope Freed and Lady Godefroy Appeased are both marked | 12, 13 |
| Batteries Destroyed | 11 | Any one arcane battery is destroyed before Phase Two (the draft's wording, restored; item 33) | 12 (the Soul-Echo has disadvantage on its contested checks) |
| Shield Weakened | 11 | Three or more arcane batteries are destroyed before Phase Two (the draft's wording, restored; item 33) | 12 (the Soul-Echo loses its first lair action, proposed) |
| Virginia Freed | 11 | The party breaks Virginia's chains | 12, 13 |
| Message Sent | 13 | Morana uses Tasha's Sending to carry Vasili's message to Escher (proposed) | none in Chapter 5; kept for a later Escher scene |

Notes:

- **Lady Godefroy** is only released if Penelope Freed is also marked (the two pass on together at the gate). Appeased alone stops her attack and gets the clue.
- **No outcome** is made for the Deva, Arlie, the Wharf fight, Morana's replies other than the Event 6 branch, or the debrief, because no later event reads them. The Adjusting Difficulty triggers in Event 12 are in-combat rules, not outcomes.
- The draft's optional "Saving Vasili" branch would need a Vasili Spared outcome and is dropped (item 9, decided).

---

## 4. Secrets registry

Rule source: DM 14 (secrets are learned through social interaction, investigation or showing empathy; the DM says "You have learned a powerful secret" and names it). User rulings: The Creature's Plan (S2) stands, and so does Released on Terms (S3, candidate 3A). S1 and S4 are replaced by secrets about the people of the story: what a person did, hid, was, wanted or owed. A secret here is not a recap of this chapter's plot, and none is tied to a player character's own story or character secret.

Other chapters write their secrets the same way, and the new candidates follow them. A person holds the secret and tells it in their own words: Gertrude's silence about the attack (`campaign/setting/npcs/16-gertrude.md:47`), Figaro's warnings he did not press (`24-figaro.md:98`), Marian Xavere's admiration of Acererak (`36-marian-xavere.md:44`), Rerak's wish never to serve (`34-rerak.md:48`), Naxa's cloak (`62-naxa.md:42`) and Ikasa's sight of Palenna Tindertoe (`31-ikasa.md:40`). Kindness or a plain question opens each one, and most carry no check. In Chapter 11 a secret counts once in the Keeping Secrets table (DM 14), so a person's secret weighs the same as a world secret. The theme is the Vecna entry's: he holds that whoever learns a creature's one fatal secret owns the creature (`73-vecna.md:17`), and a secret the party keeps out of kindness is the opposite of how he uses them.

Every candidate in 4.2 cites the file that backs its facts and tags the human angle (invented) where no file gives it. None names or points at Kas: the Kas entry keeps "Mordenkainen" unmarked until Chapter 9, and Kas's tell has no Chapter 5 outcome (item 18). Morana gets no secret of her own (user ruling); she can learn all four.

### 4.1 The registry (recommended set, proposed)

| Secret | Flat statement (DM text) | Gate | Event | Fallback | Moment of Clarity answer |
|---|---|---|---|---|---|
| S1 She Has Not Asked | Virginia Weathermay has known for months that the man she will marry is hiding something. She has chosen not to ask what. | Any character who is gentle with Virginia once Byron has made his request and asks what she makes of Vasili. No check | 5 (M6) | Vasili, Event 6 (M29): any character who asks whether Virginia knows what he is. No check | Virginia would rather hear the truth from the party than be shielded from it. If she is told everything, she stands with Vasili and asks her father to give up the Ring. |
| S2 The Creature's Plan | The Creature means to erase Vasili and live his life, with Virginia. | Any character who reads the Missing Page itself and succeeds on an Investigation check | 9 | The Creature's speech (Event 11, T3): any character who listens and succeeds on an Insight check | The Creature will not start the machine until the party arrives. He wants an audience. |
| S3 Released on Terms | The Dark Powers let a prisoner out only on terms, and the Mists take back the one who fails them. | Any character who asks Godefroy how a prisoner of the Mists is ever freed, once the party has met Lady Godefroy or Penelope. No check | 8 | Sofya, Event 13 (Roads Out of Town, 29): any character who asks how the party is allowed to leave Mordent. No check | Godefroy serves the Creature only because the Creature holds his wife and daughter. Freeing Penelope and appeasing Lady Godefroy turns him. |
| S4 The Night on the Hill | Lady Elise Weathermay died on Gryphon Hill the night Lord Byron lost the use of his legs. The village was told it was a fever, and Virginia has never let her father know she saw him carried home. | Any character who frees Virginia, or speaks to her while she is chained, and asks about the vault. No check | 11 (T4) | Byron, Event 13 (the estate cliffs, 38): any character who asks him about his wife. No check | The Creature will not harm Virginia while Vasili lives. She is chained in her mother's tomb because he means her to watch. |

Notes:

- **Spending** follows DM 14: one spend per chapter, with no timing gate. S1 is available from Event 5, S3 from Event 8, S2 from Event 9 and S4 from Event 11, so every secret can be spent inside the chapter. S2 and S3 are unchanged. The S1 and S4 rows show the recommended pair (1A and 4A) and change if you pick another candidate.
- **Chapter 11 pool.** Four learnable secrets raise the Keeping Secrets count (item 21: four stay; the S1 and S4 picks are open).

### 4.2 Candidates by slot (nine, all proposed)

S1 (Events 2 to 6) and S4 (Events 11 to 13) hold six new candidates about the people of the story, each tagged proposed. S3 is unchanged: 3A stands (user ruling), and 3B and 3C stay as the unchosen alternatives. Recommended picks are marked in bold. Backing cites the file that holds the fact, and the human angle is tagged (invented) where no file gives it. Retired candidates: The Mists Held Him, No Home to Be Sent To, The Spire Refused Him Once (old S1); A God Set Aside, The Hand and the Eye Are Not Relics, The Power Comes Back to Him (old S4).

**Slot S1 (Events 2 to 6)**

| ID | Name and exact wording | Gate and where learned | Fallback | Moment of Clarity answer | Why it matters later |
|---|---|---|---|---|---|
| **1A (recommended)** | **She Has Not Asked.** "Virginia Weathermay has known for months that the man she will marry is hiding something. She has chosen not to ask what." Whose story: Virginia's. Backing: `campaign/setting/places/05-mordent-and-gryphon-hill.md:36` (Virginia is frightened by the dread from Gryphon Hill and finds her strength in her love); Event 5 and Event 9 of this document (she pleads that he is a victim, and she asks her father once she is told everything). That she suspects and has chosen silence is (invented). | Event 5, the Parlor (M6). Any character who is gentle with Virginia once Byron has made his request and asks what she makes of Vasili learns it. No check (kindness opens it, as with Gertrude and Ikasa) | Event 6, the Alchemist's Room (M29). Vasili tells any character who asks whether Virginia knows what he is that she has never asked him, and that he has let her not ask. No check (invented) | Virginia would rather hear the truth from the party than be shielded from it. If she is told everything, she stands with Vasili and asks her father to give up the Ring | It pays inside the chapter: Virginia's request to Byron in Event 9 and her question to Morana in Event 13 both turn on it. In Chapter 11 it counts once. It is the opposite of Vecna's doctrine that a fatal secret owns its creature (`73-vecna.md:17`), because it is known, left unspoken out of love, and binds nobody. It names no general and nobody from Chapter 9, so it is safe |
| 1B | **Byron Has Already Signed.** "Lord Byron Weathermay signed the marriage settlement a month ago and locked it in his safe. He cannot bring himself to send it, and he cannot bring himself to burn it." Whose story: Byron's. Backing: `05-mordent-and-gryphon-hill.md:34` (he is suspicious of the fiance and wants the truth before he allows the marriage); item 13 (he says he likes Vasili and does not trust him); section 5b (the safe in M8 holds the module's deeds). The signing is (invented). | Event 5, the Parlor (M6). Any character who is kind to Byron when he speaks of Virginia and asks whether he has made up his mind learns it. No check (invented: he tells it to kindness and to nothing else) | Event 5, the courtyard (M2). Mistress Ardent, asked whether her lord will give his blessing, says he has signed and not sent. No check (invented; she is module cast placed at M2) | Byron will not forbid the match whatever the party finds. He wants proof that his fear is wrong, and he gives up the Ring to the first proof he believes | It pays at the Gathering (Event 9): the settlement lies in the safe beside the Ring, and Byron's handing over the Ring reads as the same wish. At the funeral (Event 13) he burns it on the cliff (proposed, no outcome). In Chapter 11 it counts once. Weaker than 1A, because Byron already says half of it aloud in the parlor |
| 1C | **The Hand That Woke Him.** "Escher Belasco opened Strahd's coffin himself, out of fascination with the dark. The massacre in the crypt was his doing." Whose story: Escher's, offstage. Backing: `campaign/setting/npcs/09-escher-belasco.md:17` and `:19`; Event 6 of this document, beats 2 to 5 (Vasili remembers Escher's confession). That Vasili tells it to the party is (invented). | Event 6, the Alchemist's Room (M29). Any character who asks Vasili what Escher confessed to learns it. No check (invented: Vasili owns what he did) | Event 3. Sofya, on the second night, says the Vistani in Barovia told of a bard seen at the crypt the night the Count woke. No check (invented) | Vasili means everything he says. He does not know the Creature's plan, and the torn page is in the House on Gryphon Hill | It sits on Morana's thread (section 10), who gets no secret (user ruling), so the table would hear it as hers in all but name. It also spends what the Sending is for, which is Escher's own reply in a later chapter. In Chapter 11 it counts once, and Vecna's "I have nothing of yours" (`73-vecna.md:63`) is untouched. Not recommended |

**Slot S3 (Events 8 to 10)**

| ID | Name and exact wording | Gate and where learned | Fallback | Moment of Clarity answer | Why it matters later |
|---|---|---|---|---|---|
| **3A (recommended)** | **Released on Terms.** "The Dark Powers let a prisoner out only on terms, and the Mists take back the one who fails them." Backing: `campaign/setting/npcs/13-kas.md:27`; `campaign/setting/multiverse/14-domains-of-dread.md:8, 22, 30` (Darklords are prisoners). | Event 8. Any character who asks Godefroy through his portrait (42F) how a prisoner of the Mists is ever freed, once the party has met Lady Godefroy or Penelope. No check (invented: Godefroy tells it) | Event 13. Sofya, at Roads Out of Town (29), tells any character who asks how the party is allowed to leave Mordent. No check | Godefroy serves the Creature only because the Creature holds his wife and daughter. Freeing Penelope and appeasing Lady Godefroy turns him | It names nobody and fits the party's own exit from Mordent, so it is safe before Chapter 9. DM-only: when Kas's release on terms is explained in Chapter 9, the table already knows what such terms are, and his clock in Chapter 10 reads at once. In Chapter 11 the same rule is why the Mists reclaim Vecna |
| 3B | **The Cage Opened Once.** "The Apparatus was built to counterfeit a soul the Mists would not recognize. It carried both halves of Azalin out of Mordent." Backing: facts sheet line 117; DM 08 line 22. The counterfeit reading is proposed. | Event 8. Any character who studies the blueprints in 46F and succeeds on an Intelligence (Arcana) check | Event 9. Vasili, in "What Vasili Remembers", tells any character who asks how he and Azalin meant to leave. No check | The Apparatus is not in the House. The tracks lead to the Weathermay estate | Thin. It explains one way out of a domain besides release on terms, and nothing in Chapters 9 to 11 reads it. Not recommended |
| 3C | **Vecna Spends His Own.** "Vecna keeps no loyalty to his generals. He will spend any of them, the Creature included, the moment the Ritual needs it." Backing: `73-vecna.md:47`; DM 09. | Event 8. Any character who questions Arlie (43J) about the Creature's master and succeeds on a Wisdom (Insight) check hears him say it, bitterly, before he drops the act (invented) | Event 13. Tasha, asked about Vecna's generals. No check | Arlie is a vampire spawn and attacks the first time he is alone with a character | Low. Chapter 10 has Vecna call Kas his final vessel, and nothing earlier needs this. Not recommended |

**Slot S4 (Events 11 to 13)**

| ID | Name and exact wording | Gate and where learned | Fallback | Moment of Clarity answer | Why it matters later |
|---|---|---|---|---|---|
| **4A (recommended)** | **The Night on the Hill.** "Lady Elise Weathermay died on Gryphon Hill the night Lord Byron lost the use of his legs. The village was told it was a fever, and Virginia has never let her father know she saw him carried home." Whose story: Byron's and Virginia's. Backing: `05-mordent-and-gryphon-hill.md:34` (his disability, and his wish to know the truth about the evil at Gryphon Hill) and `:40` (the house on the hill); section 5d of this document (a plaque on the east door names Lady Elise, proposed). The night, the lie and Virginia's silence are (invented). | Event 11, the Nave (T4). Any character who frees Virginia, or speaks to her while she is chained, and asks about the vault learns it. No check (invented: she is in her mother's tomb and tells kindness) | Event 13, the estate cliffs (38). Byron, thanking the party, tells any character who asks about his wife. No check (invented) | The Creature will not harm Virginia while Vasili lives. She is chained in her mother's tomb because he means her to watch | It pays in Event 13: Byron's thanks and Virginia's words at the funeral read differently once the table knows that neither has told the other. In Chapter 11 it counts once. It carries the same theme as 1A, a secret kept for another's sake that owns nobody, set against Vecna's doctrine (`73-vecna.md:17`). It names no general and nobody from Chapter 9, so it is safe |
| 4B | **The Cellar Was His to Give.** "Lord Wilfred Godefroy opened his cellar to Strahd and Azalin because he hoped the Apparatus would carry him out of Mordent too." Whose story: Godefroy's. Backing: facts sheet lines 116 and 117 (the prisoners, and who got out); `campaign/setting/multiverse/14-domains-of-dread.md:30` (no Darklord can leave); section 1, backstory 2 and 6 of this document (the Apparatus was built in his house, and he serves the Creature). That he let them in, and why, is (invented). | Event 11, the Nave (T4) or the Paupered Dead (T6). Any character who speaks to Godefroy's haunt as it turns or as it falls and asks why the Apparatus was built in his house learns it. No check (invented) | Event 13. Sofya, at Roads Out of Town (29), tells any character who asks about the Darklord. No check (invented: her Darklord line, A2) | Godefroy wants the Apparatus destroyed, because it never could have carried him out | It echoes Vecna, who left his own domain by a means he has never described (`73-vecna.md:23`), and it sits beside S3, since a Darklord is a prisoner who leaves only on terms. In Chapter 11 it counts once. Not recommended: Godefroy would then carry both S3 and S4 |
| 4C | **A Door Never Meant to Open.** "Vecna promised the Creature the way out of Mordent that the Apparatus never gave him. That promise is the whole of the Creature's reason for serving." Whose story: the Creature's. Backing: facts sheet lines 116 and 117 (Strahd did not get out); DM 08 line 31 (Vecna recruited him); `73-vecna.md:47` (Vecna has no loyalty to a general and promised Tiamat a place he does not mean to keep). The promise itself is (invented). | Event 11, the Narthex (T3). Any character who answers the Creature's welcome by asking what Vecna is paying him learns it. No check (invented: he boasts) | Event 12, the Hall of the Glorious Dead (T5). Vasili, in the lull before the Rod goes in, tells any character who asks what his other half wants that it is the door the two of them built and only one of them walked through. No check (invented) | The Creature will not leave the Apparatus before it runs its course. He needs it to finish for his own door, and he does not retreat from T5 | It is the same pattern as Vecna's promise to Tiamat (`73-vecna.md:47`), shown early. In Chapter 11 it counts once. Not recommended: the Creature already carries S2, and a second secret about the same man reads as a recap of the chapter's villain |

### 4.3 Why these two

**1A, She Has Not Asked.** It is the quietest secret in the chapter and the one that changes the most scenes, because Event 9's fixed rule about Virginia and Event 13's funeral beat both turn on it. It needs no check and no plot, so a table that learns it learns a person.

**4A, The Night on the Hill.** It gives the Weathermays' scenes in Events 11 and 13 a second meaning without adding a mechanic, and it lands in the room where the party stands beside Virginia. It costs nothing to learn, since Virginia and then Byron both tell it to kindness, and it names nobody outside the chapter.

The two sit with S2 and S3 as one set: a villain's plan, a Darklord's terms, and two secrets kept out of love.

---

## 5. Location journals

Flag key: R readaloud needed, N NPC present, K check, H hazard or combat, S secret, I item.

### R2 area numbering

The module's own numbers are the canonical keys, and the module's own headings are the area names. Village areas use plain numbers (2, 16, 24, with lettered sub-areas such as 2B). The House on Gryphon Hill uses 42 to 47 with letters (42A, 43E, 46G). Heather House uses M1 to M41. The Weathermay Mausoleum uses T1 to T7.

File names are the module number in lowercase, zero-padded to two digits where it has one or two digits, then the module's heading in kebab case: `02b-innkeeper.md`, `42f-dining-hall.md`, `m06-parlor.md`, `t05-hall-of-the-glorious-dead.md`. Where this plan keys an area it keeps the module's own heading as the area name, and a short note says what the chapter does there. Occupants, monsters and beats follow your draft, not the module, unless a row says otherwise (item 41, decided). Each journal also carries an "unkeyed (module areas, flavor only, no outcome)" line, so no area of the module's map is lost.

**Location audit (user ruling).** Every scene location in Events 1 to 13 and every area in this section was checked against the module's area list. Result:

- Every Mordent location is a module area. The only places outside the module are other campaign locations, not Mordent sites: the Sigil sanctum (Events 1 and 13) and Van Richten's Academy with the road through Barovia and the Mists (Events 2 and 3).
- **One change.** Event 13's "The Road Back" now uses 29 Roads Out of Town for Sofya's return and the party's departure. It was unplaced before. Area 29 now serves Event 4's arrival and Event 13's departure.
- The room above the forge stays a feature of 16 Smithy and is not a new area. The module's boarding house (13) and Traveler's Inn (8) could also hold a lodger, but your draft puts Vasili's old room above the forge where the diary and the receipt are, so no second location is needed.
- Spec areas the module lacks were reassigned to the module's closest real area: the crossroads camp is 29; the room above the forge folds into 16; the ruined great hall is the Anteroom (M3); Vasili's laboratory folds into the Alchemist's Room (M29, item 11); the cliff garden is the estate (38); the party's guest rooms are M26; the hill and cemetery with the grave marker, and the open doors, fold into T1; the crypt chamber is the Nave (T4) with the stage on the Narthex (T3); the soul forge and the crater are both the Hall of the Glorious Dead (T5).
- **No new area is kept (invented).** None was needed. If one is ever added, its code goes outside the module's range (X1 onward) and it carries (invented) (item 37, decided).

### 5a. `mordentshire` (village sites and the road to the hill)

**Area Overview fields.**

- **Levels & Elevation:** the village sits at the foot of the sea cliffs on Ardent Bay (28), with the Arden River crossing it at Mill Bridge (10). The wharf (24) lies below. The Burned Church (12) stands on a rise. The sanitarium (26) stands between the estate cliffs and the town. Gryphon Road (39) climbs from the village toward the hill. Heather House sits on the estate's highest hill, with the Weathermay Mausoleum on a knoll behind it, and the estate's cliffs drop 150 feet to the water (38).
- **Illumination:** overcast daylight. Fog at night, with lamps only at the inn and the forge.
- **Terrain:** damp cobbles and steep lanes. The Bog (40) and the cemetery (41) lie beside the road to the hill and are not part of the route.
- **Inhabitants:** frightened villagers (the Fearfully Silent), fishers, the named NPCs below. During Event 7, Converted townsfolk walk unmarked among them.
- **Enemies:** none by default. During Event 7 the Converted fisher.
- **Named mechanics:** **The Converted** (swapped souls show wrong eyes; Link beat L4) and **Clue Tally** (any two of seven sources mark Mausoleum Located).

| Code | File | Area (module heading) and use | Flags |
|---|---|---|---|
| 29 | `29-roads-out-of-town.md` | Roads Out of Town: the party's arrival from the Mists, where Sofya makes camp (Event 4, proposed); Sofya's return and the party's departure (Event 13, proposed) | R, N |
| 2 | `02-blackard-inn.md` | Blackard Inn: the building | R |
| 1 | `01-cold-rooms.md` | Cold Rooms: the party's rooms on the inn's second floor | R |
| 2B | `02b-innkeeper.md` | Innkeeper: Dominic | R, N, K |
| 2C | `02c-the-greatroom.md` | The Greatroom: the common room; the guards deliver the summons | R, N |
| 12 | `12-burned-church.md` | Burned Church: Father Joshua | R, N, K |
| 16 | `16-smithy.md` | Smithy: Elwin Hobson; the room above the forge, the diary and the receipt (the room is a feature of this area, proposed) | R, N, K, I, S |
| 22 | `22-old-books.md` | Old Books: Tobais, the plans, Godefroy's story | R, N, K, I |
| 24 | `24-wharf.md` | Wharf: the Converted fisher | R, N, K, H |
| 26 | `26-sanitarium.md` | Sanitarium: d'Honaire; the Rod in a display case in the ground-floor private study (the module's ground floor holds a private study; it places no Rod there; proposed) | R, N, K, I |
| 38 | `38-heather-house-and-weathermay-mausoleum.md` | Heather House and Weathermay Mausoleum (the estate): the funeral on the cliff edge. The module names Heather House Point (a promontory) without a number, so the funeral uses this estate label (proposed); Byron's answer about his wife (S4 fallback, recommended) | R, N, S |
| 39 | `39-gryphon-road.md` | Gryphon Road: Event 8's approach, the muddy track up to the house | R |

**Unkeyed (module areas, flavor only, no outcome):** 2A Upper Guest Rooms (the room that causes delirium; not used); 3 Mordentshire Streets; 4 Livery; 5 Garrison; 6 Shipping House; 7 The Seventh Sea; 8 Traveler's Inn; 9 Warehouse; 10 Mill Bridge; 11 Old Mill; 13 Old Salt House; 14 Salty Dog Tavern; 15 Butcher; 17 Bakery; 18 Market (18A, 18B, 18C); 19 Mayor's Home; 20 Groundskeeper; 21 Private Homes; 23 Kervil Shop; 25 Fisherman's Alley; 27 Farms (27A to 27D); 28 Ardent Bay; 30 North Road; 31 The North Moors; 32 Cliffs; 33 South Road; 34 Dark Woods; 35 Heather House Estate (woods); 36 (map only, no text); 37 Heather Road; 40 The Bog; 41 Cemetery; 48 The Guardians; 49 The Heath; the town cemetery mausoleum inside 12. Area 47 (Hidden Track) is keyed in the house journal and area 42 (Gryphon Hill) is its first entry.

### 5b. `heather-house`

**Area Overview fields.**

- **Levels & Elevation:** a manor with three levels: ground (M1 to M19), upper (M20 to M31) and basement (M32 to M41). Wide stairs rise left and right from the anteroom (M3) to the second floor. Stairs descend from the gatehouse (M1) to a cellar door, and the porch's back door (M4) also leads to the cellar. The stables and hayloft are on the ground level (M10). Estate grounds and the mausoleum hill lie beyond the fence (see 38 in the mordentshire journal).
- **Illumination:** firelit parlor, dim halls with unlit chandeliers, grounds under overcast skies.
- **Terrain:** cobbled courtyard, mahogany halls, unkeyed spaces on the maps are hallways (module). A fenced estate on a sea cliff.
- **Inhabitants:** the Weathermays, House Weathermay guards, servants (Mistress Ardent greets the party, module cast, proposed). Vasili from Event 5. The module's Fielding guests are not present (proposed, item 41, decided).
- **Enemies:** none. In Event 10 the manor has just been attacked, and the Anteroom is smoking and empty of foes.
- **Named mechanic:** **House Weathermay's guests**: Long and Short Rests are allowed here, always (in the guest rooms, M26). After Event 10 begins, each rest marks Hour Spent (Event 10).

| Code | File | Area (module heading) and use | Flags |
|---|---|---|---|
| M1 | `m01-gatehouse.md` | Gatehouse: gate and guards; the gates hang open | R, N |
| M2 | `m02-courtyard.md` | Courtyard: the party arrives; Mistress Ardent greets them at the manor doors | R, N |
| M3 | `m03-anteroom.md` | Anteroom: the entrance (Event 5); the ruined hall and Byron's stabilization (Event 10); Byron's thanks (Event 13) | R, N, K |
| M6 | `m06-parlor.md` | Parlor: Byron and Virginia meet the party; Virginia's answer about Vasili (S1 gate, recommended) | R, N, S |
| M8 | `m08-study.md` | Study: Byron's safe and the Ring (the module's safe holds gems and deeds; the Ring is added, proposed); the Gathering | R, N, K, I |
| M26 | `m26-guest-room.md` | Guest Room (four rooms): the party's lodging, Short and Long Rests | R |
| M29 | `m29-alchemists-room.md` | Alchemist's Room: Vasili's room; the Event 6 confession; corroborating books and the hypnosis page; Vasili's answer about Virginia (S1 fallback, recommended) | R, N, K, S |

**Unkeyed (module areas, flavor only, no outcome):** M4 Porch; M5 Sunroom; M7 Library; M9 Boarded-Up Room; M10 Stables; M11 Groundskeepers' Quarters; M12 Tack and Gear Rooms; M13 Servants' Anteroom; M14 Servants' Quarters; M15 Kitchen; M16 Pantry; M17 Dining Room; M18 Office; M19 Ballroom; M20 Hall; M21 Sitting Room; M22 Lord Weathermay's Dressing Room; M23 Master Bedroom; M24 Lady Weathermay's Room; M25 Lady Weathermay's Dressing Room; M27 Old Lady Weathermay's Chamber; M28 Linen Closets; M30 Trophy Room; M31 Balconies; M32 Implement Storage; M33 Weapons Room; M34 Empty Room; M35 Cistern; M36 Guardroom; M37 Cell; M38 Wine Cellar; M39 Hidden Room; M40 The Creature's Lair; M41 Treasure Room. The module treats M19, M27 and M40 as sites for the Apparatus; here the Apparatus is in the mausoleum (T5), so those three stay empty (item 36, decided).

### 5c. `house-on-gryphon-hill`

38 keyed areas, using the module's headings and numbers: 42 and 42A to 42N on the main floor (there is no 42I), 43A to 43J on the second floor (no 43I), 44 on the roof, 45 the Tower Chapel, 46 and 46A to 46L in the cellar (no 46I), and 47 the Hidden Track, which the module prints with the house. The Hidden Track is also marked on the village map.

**Duplicate headings (item 35, decided).** The module prints two areas headed "44" and two headed "44F". The maps are at low resolution, so each conclusion is probable. "44. Slick Slate" is **44A**. The cellar's "44F. Private Study" is **46F**. The rooftop stays **44**. The roof's smokestack stays **44F**. 42N Iron Doors and the lab's two-story iron doors in 46G are two separate doors (probable): 42N is on the main floor and is the only one locked, barred from inside and trapped, while the lab's doors have no lock or trap and are reached from outside by wagon tracks.

**Area Overview fields.**

- **Levels & Elevation:** the main floor (42), a second floor (43), a rooftop with four corner towers and a central dome (44), the Tower Chapel (45) thirty feet above the roofline, and a cellar (46). The abandoned lab (46G) is a metal dome that runs from the cellar floor to the roof, with a great crack from apex to ground and a fissure in the dome (44C) that a rope can drop through; its back wall holds two-story iron doors, separate from 42N. Stairs and links: the grand stair (42C) joins the main floor to the second floor; the west tower stair (43G); the north tower stair (43H) up to the chapel (45); the main tower stairs (44B) on the roof; the west stair (44D) up to a minaret. A ladder runs from the hidden passage (42K) 30 feet down and 20 feet up to the trapdoor in the master's walk (43F); the shaft (46H) is a metal ladder.
- **Secret doors and passages (module):** 42F (flue catch opens the fireplace door), 42J (trim opens the bookcase to 42K), 42L (a passage behind the dining-hall fireplace, with eye-holes in the portrait), 43C (flue chain opens a fireplace door to a concealed walk), 43E (two concealed doors and a strongbox stud), 46B (the first tun is an entrance to 46C), 46F (a stud opens a concealed drawer), 45 (the altar chest's symbol of expulsion).
- **Illumination:** dark. Dim light by day through grimy windows, Darkness at night and in windowless rooms.
- **Terrain:** swollen oak doors, the white marble grand stair, rotten stairs, an unstable rooftop (wood planking under lead and slate), a slick tower stair, a flooded stair, a weak floor at the chapel. The front door (42A) has steps and a gryphon mask over the arch, and stone gryphon statues flank it.
- **Inhabitants:** ghosts of the Godefroy household, Arlie, the Deva, and the guardians listed in section 8.
- **Enemies:** per section 8.
- **Named mechanics:** **Nightmares** (Long Rests restore nothing), **Psychic Echoes** (one per zone on first entry, fixed: the main floor 42, the second floor 43, the roof and chapel 44 and 45, the cellar 46), **Gryphon Guardians** (the statues animate if a character leaves by the front door, 42A, carrying the ruby brooch from the master's quarters, 43E), **The Lightning Dome** (hazard in 46G and 46H).

| Code | File | Area (module heading) and use | Flags |
|---|---|---|---|
| 42 | `42-gryphon-hill.md` | Gryphon Hill: hill, fog, lightning | R |
| 42A | `42a-front-door.md` | Front Door: knocker trap, statues | R, K, H |
| 42B | `42b-foyer.md` | Foyer: footprints | R, K |
| 42C | `42c-grand-stair.md` | Grand Stair: unstable stair | R, H |
| 42D | `42d-long-hall.md` | Long Hall: portraits, three ghosts | R, N, H |
| 42E | `42e-reception.md` | Reception: ghasts | R, H |
| 42F | `42f-dining-hall.md` | Dining Hall: Godefroy's portrait, peephole; Godefroy's answers (S3) | R, N, K, H, S |
| 42G | `42g-kitchen.md` | Kitchen: no encounter | R |
| 42H | `42h-study.md` | Study: Vasili's note | R, I |
| 42J | `42j-library.md` | Library: secret door | R, K |
| 42K | `42k-hidden-passage.md` | Hidden Passage: crack to the lab, ladder | R, K |
| 42L | `42l-fireplace-passage.md` | Fireplace Passage: peephole route | R |
| 42M | `42m-servants-entrance.md` | Servants' Entrance: falling portcullis | R, H |
| 42N | `42n-iron-doors.md` | Iron Doors: glyph (separate from the lab's doors, item 35) | R, H |
| 43A | `43a-top-of-the-stairs.md` | Top of the Stairs: behir | R, H |
| 43B | `43b-guest-quarters.md` | Guest Quarters: wraiths | R, H |
| 43C | `43c-servants-quarters.md` | Servants' Quarters: secret door | R, K |
| 43D | `43d-closet.md` | Closet: illusion | R, K |
| 43E | `43e-masters-quarters.md` | Master's Quarters: Lady Godefroy, strongbox, brooch | R, N, K, H, I |
| 43F | `43f-masters-walk.md` | Master's Walk: trapdoor | R, K, H |
| 43G | `43g-west-tower-stair.md` | West Tower Stair: slick stair | R, H |
| 43H | `43h-north-tower-stair.md` | North Tower Stair: Penelope | R, N |
| 43J | `43j-upper-study.md` | Upper Study: Arlie | R, N, K, H |
| 44 | `44-rooftop.md` | Rooftop: vrocks, unstable roof | R, H |
| 45 | `45-tower-chapel.md` | The Tower Chapel: bound Deva, altar chest | R, N, K, H, I |
| 46 | `46-basement.md` | Basement: landing | R |
| 46A | `46a-pantry.md` | Pantry: rust monster | R, H |
| 46B | `46b-wine-cellar.md` | Wine Cellar: secret compartment | R, K |
| 46C | `46c-secret-entry.md` | Secret Entry: mummy | R, K, H |
| 46D | `46d-private-room.md` | Private Room: coffins | R, K |
| 46E | `46e-secure-door.md` | Secure Door: locks, trap | R, K, H |
| 46F | `46f-private-study.md` | Private Study (printed 44F in the module): blueprints, lurker, Missing Page | R, K, H, I, S |
| 46G | `46g-abandoned-lab.md` | Abandoned Lab: tracks, lightning | R, K, H |
| 46H | `46h-shaft.md` | Shaft: electrified ladder | R, H |
| 46J | `46j-lost-cells.md` | Lost Cells: mummy lord's court (Godefroy's old prisoners) | R, H, I |
| 46K | `46k-long-passage.md` | Long Passage: green slime | R, K, H |
| 46L | `46l-true-way.md` | True Way: tracks | R, K |
| 47 | `47-hidden-track.md` | Hidden Track (Hidden Path on the map): vampiric mist | R, K, H |

**Unkeyed (module areas, flavor only, no outcome):** 44A Slick Slate (printed "44" in the module); 44B Main Tower Stairs; 44C Fissured Dome (used only as the rope route into 46G); 44D West Stair; 44E North Tower; 44F Smokestack; 44G East Tower; 44H South Tower. The module's 44E note about the Rod, and the 44D gargoyles, are not used.

### 5d. `weathermay-mausoleum`

**Apparatus site (accepted, item 36).** The Apparatus and the finale are in **T5, the Hall of the Glorious Dead**. Reasons: the module's own T5 entry sends the reader to the epilogue when the Apparatus is present; T5 is an oval hall whose staircase runs 20 feet down to a sunken floor, which fits a machine over two stories tall and gives the finale a stage the party descends into; its three crypts supply cover; and the module's other mausoleum candidates fit worse (T6 holds Godefroy's haunt and a 10-foot ledge over rubble, T7 drops 40 feet to a floor of wraith-filled drawers). The Heather House candidates (M19, M27, M40) are not used because your draft puts the finale in the mausoleum.

**Area assignments (proposed).**

- **The approach and the open doors:** T1 Entrance, with the wagon path (module: a wide worn path of heavy wagons) and the knoll. The Creature leaves the three-lock doors open. The module puts brass plaques on every door except the south entrance. Lady Elise's name is on the east door's plaque (proposed), which the party sees as it rounds the mausoleum to the south face.
- **The stage:** T3 Narthex, the platform five feet up with its three low risers and fire dish. The Creature waits there and speaks. The module's phantom portcullis trap is not used.
- **The crypt chamber:** T4 The Nave, the circular room under the dome. The module's bronze coffin stands upright facing the south door, empty because Azalin never appears (proposed). **Virginia's chains** run to it, and she stays chained here through Event 11. In Event 12 she is with the party in T5 if Virginia Freed is marked; if not, the golden surge snaps her chains in T4 and she comes down the stair to T5 at the end of the scene (proposed). The four **arcane batteries** (the count is proposed; the draft gives none) stand around the Nave with cables running through the floor toward T5.
- **The Apparatus, the pods and the control panel:** T5. Vasili is in the pod, which is open if the hour is held and sealed if Hour Spent is marked. The Rod's control panel is here. Virginia joins the party here in Event 12 (see T4). The **sarcophagi** are T5's three crypts, used as cover in Phase Two. The module's spectres, jeweled remains, Renier's Sun Blade and its -1 save penalty are not used (item 41, decided).
- **The crater and the Blade:** T5 again. The aftermath stays in the same room.
- **Godefroy's haunt:** T6 The Paupered Dead, where the module places him. He rises from it into the Nave when Phase One begins.

**Area Overview fields.**

- **Levels & Elevation:** a cross-shaped mausoleum on a knoll behind Heather House. T1 is the south face. T2 is the four fountains at the corners. T3 is the narthex. T4 is the nave under the dome. T5 is the north hall, reached by a staircase that runs down 20 feet to a sunken floor. T6 is the west chamber, 30 feet below, with a 10-foot unrailed ledge. T7 is the east chamber, 40 feet deep. The dome is weak: 150 pounds or more on a 10-foot area drops anyone on it 50 feet to the nave floor. The interior is much larger than the exterior (draft).
- **Illumination:** red firelight in the narthex, green light from the Apparatus in T5, otherwise Darkness.
- **Terrain:** broken stone and debris, pillars as cover in the nave, crypts as cover in T5, wires and cables across the floor from T5 into T4. Doors other than the south entrance carry brass plaques (north, west and east).
- **Inhabitants:** the Creature, Virginia (chained in T4 until Event 12, when she is in T5 with the party or comes down to T5 at the end of the scene), Vasili (in the pod in T5). Godefroy's haunt (T6; section 8; turn condition in section 9).
- **Enemies:** the Creature (Phase One, in T3 and T4), the Soul-Echo (Phase Two, in T5), Godefroy's haunt if not turned.
- **Named mechanics:** **The Apparatus Shield** (impenetrable in Phase One; weakened in Phase Two if three or more batteries are destroyed, which costs the Soul-Echo its first lair action; otherwise it falls only to the overload), **Arcane Batteries** (T4: destroying any one before Phase Two gives the Soul-Echo disadvantage on its contested checks; item 33), **Virginia's Chains** (T4), **Crypt Cover** (the nave's pillars in Phase One, T5's crypts in Phase Two), **The Hour** (Event 10: Hour Spent changes the pod and removes the opening round of Phase Two).

| Code | File | Area (module heading) and use | Flags |
|---|---|---|---|
| T1 | `t01-entrance.md` | Entrance: wagon path, the open doors (the south entrance carries no plaque). A brass plaque on the east door, "The Weathermay Family Vault" in the module, is where Virginia's mother, Lady Elise, is named (the plaque is the draft's grave marker moved to a plaque door; proposed) | R |
| T3 | `t03-narthex.md` | Narthex (Entryway): the stage; the Creature's welcome and speech; S2's fallback gate | R, N, K, H, S |
| T4 | `t04-the-nave.md` | The Nave: the crypt chamber; Phase One; Virginia's chains (the golden surge snaps them in Event 12 if she is not freed); the four batteries; Virginia's answer about the vault (S4 gate, recommended) | R, N, K, H, S |
| T5 | `t05-hall-of-the-glorious-dead.md` | Hall of the Glorious Dead: the Apparatus, the pod, the panel, Phase Two, the crater and the Blade; Virginia arrives here in Event 12 | R, N, K, H, I |
| T6 | `t06-the-paupered-dead.md` | The Paupered Dead: Godefroy's haunt rises | R, N, H |

**Unkeyed (module areas, flavor only, no outcome):** T2 Abandoned Fountains (four); T7 The New Graves (the module's five wraiths are not used).

---

## 6. Items table

| Item | Function | Holder | Location | How the party gets it | What it teaches or does |
|---|---|---|---|---|---|
| The Alchemist's Diary | Strahd's record of the work and the split | Nobody | Under the mattress in the room above the forge, 16 Smithy | Search the room; automatic | The Apparatus's history and the split; entries dated in Barovian years, 736 to 756 (your draft; not mapped to the Realms calendar) |
| The Missing Page | The Creature's last entry before the split | The Creature | Concealed drawer in 46F | Search the drawer in 46F after the lurker; any character who searches | The Creature's plan (S2) |
| Rod of Rastinon | Crystal key to the Apparatus's control panel | d'Honaire | Display case in his ground-floor private study, 26 Sanitarium | He hands it over on the fixed rules in section 9; if it is not in hand by Event 9, Vasili asks for it in person at the Gathering and d'Honaire hands it over there (proposed). It is Vasili's key and is not a Rod of Seven Parts piece, and it is not related to that artifact | Overloads the machine in Event 12; destroyed with it |
| Ring of Reversion | Restores a transpossessed soul | Byron | His safe in M8 Study | Byron hands it over on the Missing Page (section 9) | Frees the Converted fisher; proof of the Apparatus |
| The Apparatus | Swaps souls and harvests agony | The Creature | Weathermay Mausoleum, T5 | Not obtained | Destroyed in Event 12 |
| Ruby brooch | A Godefroy relic that alerts the Creature | None | Master's wardrobe, 43E | Taking it | The Creature greets that character first in Event 11; the statues animate if it leaves by 42A (proposed) |
| Blade of the Redeemed | Strahd's mortal sword, cleansed | Nobody | The crater in T5 | Found automatically after Event 12 | Legendary, numbers per the draft; reviewed by the item designer |
| Vecna's generic order | A written order to the one who holds this place (Chapters 5 and 6) | The Creature | Beside the control panel in T5 | Found automatically in the aftermath of Event 12 (item 45, decided) | The text is the Vecna entry's generic order and is not written here |
| House loot | The draft's treasure, unchanged | Various | 46J, 45, 43E | Per area | Draft values stand. Byron's reward is 5,000 gp (item 29) |

- **Soul Searcher** (module): not in your draft and not placed (item 20, decided).
- **Favor of House Weathermay** (draft): dropped, because the party never returns to Mordent (item 19, decided).

---

## 7. Speaking-roles ledger

The roster is decided (item 43): the facts-sheet six plus Lord Godefroy get entries, and every other speaker is written inside the chapter text. Status values: **roster** (the facts-sheet six plus Godefroy), **candidate** (written inside the chapter text, no entry), **non-speaking**, **awaiting your profile** (Wild Cards), **existing entry** (already written). Origin values: draft, module, new. Header = `Name (Alignment, Ancestry, pronouns)` only where a file writes the fields; "ask" otherwise. Alignment follows the stat block the chapter picks (session 5 ruling), so the Noble and Vampire blocks supply it later.

Party members (Morana, Daelilah, Anya, Rudolph) are player characters, not NPCs, and are not listed. Morana is the chapter's focus: the NPCs who speak to her are row 6 (Event 2, Ireena), 10 (Event 3), 24 (Events 6 and 12), 23 (Event 13), 2 (Event 13, the Sending) and 37 (Event 11), and row 44 is her father, who never appears.

### 7a. Sigil, the Academy and the road

| # | Character | Event: scene | Says or does | Origin | On roster | Header | Status |
|---|---|---|---|---|---|---|---|
| 1 | Alustriel Silverhand | 1, 13: briefing, debrief | Briefs on Domains of Dread and the portal; congratulates; says "another general has fallen" | draft | no (Ch 2) | Alustriel Silverhand (Chaotic good, Human, she/her) | existing entry (11) |
| 2 | Tasha | 1, 13 | Asks technical questions; offers the Sending for Escher (Event 13, invented) | draft | no (Ch 2) | Tasha (Chaotic neutral, ask, she/her) | existing entry (12) |
| 3 | "Mordenkainen" (Kas) | 1, 13 | Routes the party; asks only tactical questions | draft | no (Ch 2, 9) | Kas (Neutral evil, Human, he/him) | existing entry (13) |
| 4 | The vision's voice | 1: the vision | One whispered line | draft | no | none | unnamed (item 24, decided) |
| 5 | Amanya | 2, 13: reunion, return | Calls out from the steps; welcomes the party; tells how the Sunsword ended Strahd | draft | no | ask | awaiting your profile |
| 6 | Ireena Kolyana | 2, 13 | History professor, Daelilah's mother. Speaks the word to Morana about freeing her father (item 25, decided) | draft, new | no | ask | awaiting your profile |
| 7 | Ismark Kolyanovich | 2, 13 | Gruff Master-at-Arms, Rudolph's father | draft | no | ask | awaiting your profile |
| 8 | Dae Goltorah | 2, 13 | Headmistress, Rudolph's mother | draft | no | ask | awaiting your profile |
| 9 | Hyalma Stonepond | 2: Hyalma's Word | Gives Anya the Academy's records on the Domains of Dread; sends word to Sofya | draft | no | ask | awaiting your profile |
| 10 | Sofya Kovachi | 3, 4, 6, 13 | Guide, lore, return to Barovia; names the Dark Powers' other prisoners on the road (A2); explains how the party is allowed to leave (S3 fallback). Speaks to Morana of the cupbearer Belasco (Event 3, invented). Traveled with the Wild Cards as a guide | draft, new | **yes** | ask | roster; no profile, no voice |
| 11 | Academy students, scholars | 2: courtyard | Background | draft | no | none | non-speaking |

### 7b. Mordentshire

| # | Character | Event: scene | Says or does | Origin | On roster | Header | Status |
|---|---|---|---|---|---|---|---|
| 12 | Dominic | 4, 7: the Blackard (2B, 2C) | Innkeeper; whispers that Byron asks about newcomers | draft, module | no | ask | candidate |
| 13 | House Weathermay guards (two) | 4: the summons (2C) | The taller delivers the request | draft | no | none | unnamed speaker |
| 14 | The Converted fisher | 7, 9: the wharf (24) | Smiles with wrong eyes; wakes and tells what he heard | draft | no | none | unnamed speaker |
| 15 | Elwin Hobson | 7: the smithy (16) | Smith; the ironwork order that carried Byron's seal | draft, module | no | ask | candidate |
| 16 | Docteur Germain d'Honaire | 7: the sanitarium (26); 9: the Gathering (if the Rod is still to be collected) | Skeptic; patient notes; the Rod | draft, module | **yes** | ask | roster; the profile in the planning file is stale |
| 17 | Father Joshua | 7: the church (12) | Terrified witness | draft, module (Joshua Talbot) | no | ask | candidate |
| 18 | Tobais | 7: the bookshop (22) | Plans; Godefroy's story | draft, module (Tobais Kenkiny) | no | ask | candidate |
| 19 | Gwydion, town balladier | none (module area 2C, not used) | Rumor source; not used by the draft | module | no | ask | candidate (not placed) |
| 20 | Luker, Marston, Ellie (sanitarium patients) | none (module area 26, not used) | Ravings; not used by the draft | module | no | ask | candidate (not placed) |
| 21 | Other module townsfolk (Kirk Terrinton, Malvin Heatherby, Vogler Kervil, Solita Maravan, Sir Tabb Finhallen, the Archers and others) | none | Not placed | module | no | ask | non-speaking |

### 7c. Heather House

| # | Character | Event: scene | Says or does | Origin | On roster | Header | Status |
|---|---|---|---|---|---|---|---|
| 22 | Lord Byron Weathermay | 5, 9, 10, 13 | Quest-giver; hands over the Ring; wounded, stabilized or left to rest, then tells what he saw; funeral; tells of his wife, Lady Elise, if asked (S4 fallback, invented) | draft, module | **yes** | Byron Weathermay (ask, ask, he/him) | roster |
| 23 | Lady Virginia Weathermay | 5, 11, 12, 13 | Pleads for Vasili; tells a kind character what she makes of him (S1, invented); chained in the Nave, tells a kind character about the vault and her mother (S4, invented); mourns; asks Morana what Vasili said (Event 13, invented) | draft, module, new | **yes** | Virginia Weathermay (ask, ask, she/her) | roster |
| 24 | Vasili von Holtz (the Alchemist Strahd) | 5, 6, 9, 12 | Confesses to the party and turns to Morana about Escher (invented); reads the page; answers whether Virginia knows what he is (S1 fallback, invented); sacrifices himself; gives Morana a message for Escher (invented) | draft, module, new | **yes** | Vasili von Holtz (ask, ask, he/him implied by DM 10) | roster |
| 25 | Heather House servant | 6: summons; 10: tending Byron | One line | draft | no | none | unnamed speaker |
| 26 | Mistress Ardent | 5, 6, 10: greets the party at M2; could be the servant | Virginia's retainer and childhood friend | module | no | ask | candidate (placed at M2, proposed) |
| 27 | Other module household (the Fielders, Winifred Kleinen, Bridget Dumas, the Heatherbys) | none | Not placed | module | no | ask | non-speaking |

### 7d. The House on Gryphon Hill

| # | Character | Event: scene | Says or does | Origin | On roster | Header | Status |
|---|---|---|---|---|---|---|---|
| 28 | Lord Wilfred Godefroy (haunt) | 8: 42F portrait; 11: T6 and T4 | Warns the party off; says the Creature holds his family; explains how the Mists release a prisoner (S3, invented); turns or fights | new (module haunt; the draft says only "a Darklord" and "former Godefroy servants") | **yes** | Wilfred Godefroy (ask, ask, he/him) | roster (item 43, decided) |
| 29 | Lady Godefroy | 8: 43E | Banshee; grief; the clue "one half wept" | draft, module | no | ask | candidate |
| 30 | Penelope Godefroy | 8: 43H | Wants to leave; the machine below | draft, module | no | ask | candidate |
| 31 | Three servant ghosts | 8: 42D | "Join us in eternal service" | draft | no | none | non-speaking beyond one chant |
| 32 | Arlie Esterbridge | 8: 43J | Posing as a shipwrecked sailor | draft, module | no | ask | candidate (assumed A4) |
| 33 | The bound Deva | 8: 45 | One command | draft | no | none | unnamed speaker |
| 34 | The dining-hall vampire spawn | 8: 42F, 42L | Stalks silently | draft | no | none | non-speaking |
| 35 | Module named undead (Tandle Coreystal, Gaston Imrad, Sheckle Duskman, Carl Ramm, Ellen Stinworthy, Karen Edgerton) | 8: optional names | Not placed | module | no | none | non-speaking |
| 36 | Creatures with no lines | 8 | Ghasts, wraiths, behir, vrocks, rust monster, lurker, mummy lord's court, mist | draft | no | none | non-speaking |

### 7e. The Mausoleum and the close

| # | Character | Event: scene | Says or does | Origin | On roster | Header | Status |
|---|---|---|---|---|---|---|---|
| 37 | The Creature Strahd | 10, 11, 12 | The note signed "S."; the speech that carries the S2 fallback; speaks to Morana of the consort who loved him (invented); three fixed Phase Two taunts aimed at the party at large and the Rod-bearer by role, never at Daelilah or the Sunsword (Event 12, proposed) | draft, module, new | **yes** | Creature Strahd (ask, ask, he/him implied by DM 10) | roster |
| 38 | The Soul-Echo | 12 | The Creature's second form; same voice | draft | no | none | form of row 37 |
| 39 | Converted villagers (the Creature's minions) | 11 | Background | draft | no | none | non-speaking |
| 40 | Azalin | none | Absent; backstory in the diary and Vasili's account only | draft | no | none | no appearance |
| 41 | Lady Elise Weathermay | 11: the plaque on the east door (T1 approach) | Virginia's mother, dead | draft | no | none | non-speaking |
| 42 | Vecna | none | No scene; Link slots only; his written text for Daelilah and the generic order (section 10) | n/a | no | none | non-speaking |
| 43 | The dropped party member | none | The draft's Mists and Vasili visions are removed | draft | no | none | removed |

### 7f. Referenced, not appearing

| # | Character | Event: scene | Says or does | Origin | On roster | Header | Status |
|---|---|---|---|---|---|---|---|
| 44 | Escher Belasco | none; named in 2, 3, 6, 11, 12, 13 | Morana's father: Strahd's turned consort and cupbearer, now a vampire spawn in Evernight. Morana left him in Chapter 1. Remembered by Vasili and the Creature, spoken of by a Wild Card and Sofya, sent Vasili's message by Sending if Morana chooses. Never present and never speaks in Chapter 5 | Chapter 1 NPC | no (Ch 1) | Escher Belasco (Neutral evil, Human, he/him) | existing entry (09); no new entry needed |

**Roster check.** The six facts-sheet names appear in rows 10, 16, 22, 23, 24 and 37, and Lord Godefroy (row 28) is added (item 43, decided). The Wild Cards are rows 5 to 9. Row count: 44.

---

## 8. Encounter register

Numbers deferred. The Hard, Medium and Deadly labels are the draft's and are re-derived by the builder. Route: **boss-design** for named bosses and lieutenants, **cr2-encounter-builder** for every other fight (tier 3). The draft's "Vampire stat block with modifications" for the Creature is replaced by a boss-design build. Creature names are the draft's; confirm each against 2024 sources through rules-lookup before use. The Sunsword is a party item that Daelilah wields in these fights; it adds no scene and no rule here.

| Event | Area | Creatures | Role | Route |
|---|---|---|---|---|
| 7 | 24 | Converted fisher (Sahuagin Warrior stat block, reduced) | Optional fight, flees first | standard |
| 8 | 42A | Will-o'-Wisp (cursed knocker), Stone Golems (statues, fixed trigger) | Trap and guardian | standard |
| 8 | 42D | Three Ghosts | Hard | standard |
| 8 | 42E | Two Ghasts | Medium | standard |
| 8 | 42F, 43J | Vampire spawn pair (the second is Arlie) | Stalkers | standard |
| 8 | 43A | Behir | Hard | standard |
| 8 | 43B | Two Wraiths | Hard | standard |
| 8 | 43E | Banshee (Lady Godefroy) | Deadly unless appeased | standard |
| 8 | 44 | Four Vrocks | Deadly | standard |
| 8 | 45 | Bound Deva | Deadly unless freed | standard |
| 8 | 46A, 46C, 46F | Rust Monster, Mummy, Lurker Above | Single monsters | standard |
| 8 | 46G | Lightning Elemental after three strikes in a row | Hazard escalation | standard |
| 8 | 46J | Mummy Lord (one of Godefroy's old prisoners), Wight, Mummy | Deadly | standard |
| 8 | 46K, 47 | Green slime hazard, Vampiric Mist | Hazard, Medium | standard |
| 11 | T3, T4 | **The Creature Strahd** (Phase One). The four arcane batteries in T4 are objectives: any one destroyed gives the Soul-Echo disadvantage on its contested checks in Phase Two, and three or more also weaken the shield (the Soul-Echo loses its first lair action) | Boss | boss-design |
| 11 | T4 | **Godefroy's haunt** (if not turned; rises from T6). Turned, he gives the Rod-bearer advantage in Phase Two | Lieutenant | boss-design |
| 12 | T5 | **The Soul-Echo** (Phase Two): contested checks against the Rod-bearer, three successes needed, with the Adjusting Difficulty triggers and the Hour Spent opening round of Event 12 | Boss | boss-design |

---

## 9. Zero-prep fixes

Every place the draft leaves an outcome to the DM, with the fixed result. All fixes are (proposed).

| Draft gap | Fixed result |
|---|---|
| Vision recognition check | A success names the style; a miss costs nothing because Alustriel states Mordent anyway |
| Reunion "as brief or lengthy as you like" | One scene per family and one fixed gift each (Event 2) |
| Academy resources "within reason" | A full Long Rest and information. No goods or gold |
| Guards "will not take no" yet "have Sofya intervene" | Guards never force. A refusal brings Sofya to the inn that evening, and the party goes in the morning |
| Dominic's check-gated whisper | He gives rooms and rumors freely. The whisper about Byron needs kindness or pay plus a check; a miss means the guards say it |
| Elwin, Joshua, Tobais, d'Honaire gates | Each source is redundant: any two of seven mark Mausoleum Located. A miss never blocks the chapter |
| Elwin's order "from Lord Weathermay" | The order carried Byron's seal and was brought by a servant with wrong eyes (invented, item 27). Byron denies ordering anything in Event 9 |
| d'Honaire and the Rod | He hands over the Rod if any character names it as Vasili's and succeeds on a Persuasion check, or if Vasili asks in person. If the Rod is not in hand by Event 9, Vasili asks him in person at the Gathering, he attends at Byron's request, and he hands it over there. A miss never blocks the chapter. He never offers to join |
| Psychic echoes "at the DM's discretion" | One echo on first entry to each of four zones (the main floor 42, the second floor 43, the roof and chapel 44 and 45, the cellar 46). No echo anywhere else |
| Gryphon statues "stolen property determined by the DM" | They animate if a character leaves by 42A carrying the ruby brooch (43E) |
| Vampire spawn stalking at "an opportune moment" | The dining-hall spawn attacks the first time one character is alone, or at the party's first Short Rest in the House. Arlie attacks the first time he is alone with a character or when the party sees through him |
| Banshee "may cease hostilities" | Compassion ends her attack and gets the clue. Release needs Penelope Freed too |
| Godefroy's turn (the draft has no lieutenant here) | He turns if **Penelope Freed** and **Lady Godefroy Appeased** are both marked. Otherwise he fights as the Creature's lieutenant. No roll decides it (proposed) |
| Penelope's departure | If a character she possesses carries her off the grounds, she passes on, and the character gains Heroic Inspiration. Refusing or attacking her makes her flee at half Hit Points |
| Deva's alternatives | A character who identifies the binding as a curse and casts *Remove Curse* or *Dispel Evil and Good* frees it. The Deva restores every character's Hit Dice and leaves. Otherwise it fights |
| Mummy Lord "if the party is struggling" | He never leaves the cells (46J). Retreat is always possible |
| Ring refused by Byron | The page needs no check and the Ring changes hands. Withholding it brings Virginia's request. The Ring is never stolen (item 32, decided) |
| Byron's stabilization (Event 10) | Restored from the draft as fixed outcomes. Any character who tends Byron and succeeds on a Wisdom (Medicine) check, or casts a healing spell on him, marks **Byron Stabilized**, and he tells everything at once. Each character may try once. If no one succeeds or no one has healing magic, **Byron Left to Rest** is marked: he tells everything after one hour of rest, and that hour is spent. If the party does not wait, the Link carries it to the knoll and Mausoleum Located is marked. Nothing blocks the chapter |
| "Combat (Optional)" for the fisher | He flees from a confrontation and fights only if cornered. At 0 Hit Points he falls Unconscious and stable, never dead |
| Event 10 trigger and the fisher test | Event 10 triggers on the first of: the fisher test at the Wharf resolved, the party's first return to the Blackard Inn after Ring Secured, or the fallback (the first Short or Long Rest or first nightfall after Ring Secured, wherever the party is, with Fisher Saved unmarked unless already marked), so Fisher Saved is always decided before Event 10 reads it and the chapter never stalls |
| "More than an hour" clock | Restored from the draft as a countable rule. After the party leaves the Anteroom, the hour is spent by any of four things: a Short or Long Rest, waiting for Byron, visiting any Mordentshire site, or entering any area of the House on Gryphon Hill. Otherwise it is held. If **Hour Spent** is marked, the pod in T5 is already sealed when the party arrives, and Phase Two has no opening round of preparation (one fewer round than normal). If the hour is held, the pod is open and Phase Two opens with one round of preparation. No other consequence follows |
| "Softened up" Phase One | Phase Two begins when the Creature reaches 0 Hit Points. Nothing else triggers it |
| Arcane batteries | Four stand in T4 (the count is proposed; the draft gives none). Destroying any one before Phase Two marks **Batteries Destroyed**: the Soul-Echo has disadvantage on its contested checks. Destroying three or more also marks **Shield Weakened**. The draft says only that the shield is "weakened" in Phase Two, so the effect is fixed here: the Soul-Echo loses its first lair action. Otherwise the shield falls only to the overload. Godefroy Turned gives the Rod-bearer advantage on the contested checks |
| Contested-check count and "Adjusting Difficulty" | The party needs three successes (the draft's count). If the Rod-bearer fails two contested checks in a row, the successes needed drop to two, and successes already scored count. If the Rod-bearer succeeds on the first two checks in a row, the Soul-Echo uses its push effect once on the Rod-bearer after the second success and never again. The two triggers cannot both occur. No DM judgment is needed |
| "Saving Vasili" optional branch | Dropped. Vasili steps past any grasping hand, because the choice is his, and the golden surge keeps everyone back a round |
| Morana's compassion choice (Event 6) | Morana's reply decides the branch. If she is silent, the first character who speaks to Vasili afterwards decides. If no one speaks, the scene marks Vasili Met With Hostility |
| Morana's replies elsewhere (Events 2, 3, 11, 12, 13) | Every Morana moment is fixed text that finishes whether or not her player speaks, and none marks an outcome except Message Sent. Her answer to the Creature has one fixed response per answer (defiance, silence, immediate action). Vasili's last words to her are spoken either way |
| Vasili's message for Escher | Recorded as a message the party carries. No delivery scene in Chapter 5. At the Event 13 debrief Tasha offers a Sending and Morana may send it. If she sends it, Message Sent is marked. If not, it is not. No mechanical effect either way |
| "Allow her player a moment" (Virginia) | Morana's moment with Virginia always occurs at the funeral, one conditional beat per outcome. Nobody gets a second personal moment in the chapter |
| "If the party chooses to visit the Academy" | Always occurs, because the portal is in the courtyard |
| Ruby brooch curse "aware of their presence" | The Creature greets that character by name and targets them first in Event 11. Nothing else |
| Kas's tell "might plant seeds" | The Insight success notices; it has no mechanical effect in Chapter 5 (item 18, decided) |

---

## 10. Party threads and Link beats

### Party threads

- **Morana (focus, user ruling).** One thread: her father Escher's service to Strahd, which DM 18 names as her tie to Strahd's world. She left Escher in Chapter 1. She holds no secret and gets none, but she can learn and hold the four chapter secrets, and none of the four is about her or her father in the recommended set. She is an exception to the Academy-graduate premise (item 42). (a) Event 2: she is a guest at the Academy, and Ireena tells her the Wild Cards freed her father from the castle (proposed, invented). (b) Event 3: Sofya recognises the name Belasco and speaks of the cupbearer (invented). (c) Event 6: Vasili turns to her, owns what Strahd did to Escher, and her reply makes the compassion choice that marks the branch (invented, except the Escher facts from his entry). (d) Event 11: the Creature smells her father's blood in her and speaks of the consort who loved him; one fixed response per answer (invented). (e) Event 12: Vasili's last words to her are a message for Escher, recorded as a message the party carries (invented). (f) Event 13: her moment with Virginia, and Tasha's Sending, which Morana may use to send the message (invented). Escher is never present. Chapter 11 later sets her aside with "I have nothing of yours", which this chapter does not pre-empt. No beat touches her mother, how she became a dhampir, or any kinship with Strahd (item 40, decided).
- **Daelilah (supporting).** She carries the Sunsword and uses it in the fights; Vasili freezes at the sight of the Sunsword in Event 5, and Amanya tells the party how it ended Strahd's rule in Event 2. Those are tools, not personal beats. She has no personal scene, no taunts aimed at her and no emotional beat reserved for her in this chapter. **The Survivor's Debt is not touched** (DM 18: the stranger stays unnamed until Chapter 9). Her Kas moment is in both chapters that hold Kas: the seed in Chapter 9 (Kas's line to her at the betrayal, `campaign/setting/npcs/13-kas.md:101`) and the full beat in Chapter 10 (the fight with Kas as final gatekeeper). Chapter 5 plants nothing of it (user ruling, item 17). The draft's cloaked figure belonged to the dropped party member and is not reused.
- **Anya (short hook).** Her Forbidden Text, the theory of the Ritual of Remaking. DM 18 suggests she be the one who recognizes a general's role in the ritual. No secret is tied to it, because no chapter secret is tied to a player character. Event 2: Hyalma gives her the Academy's records on the Domains of Dread, as information only.
- **Rudolph (short hook).** DM 18: give him chances to plan and lead. Event 2: Ismark's lesson. Event 10: Byron and the guards turn to him when the party plans the assault. The contract is not touched.
- **Kas.** Event 13: his tell (section 2). No outcome, because Chapter 9 does not read one (item 18).

### Link slots (empty; no text written)

| Slot | Event | What it must carry |
|---|---|---|
| L1 | 1 | The vision of the coast; your vision paragraphs are the raw material |
| L2 | 3 | The pull stays steady while the Mists hide everything else |
| L3 | 6 | The pull splits in two near Vasili, echoing "two voices" |
| L4 | 7 | All four characters feel a wrongness near the fisher (replaces "the strongest Link") |
| L5 | 11 | The pull peaks at the mausoleum. Narration only: the shield falls to the overload, not to the Link |
| L6 | 13 | Level Up: the pull turns toward Krynn and Dargaard Keep |

### Vecna's writing register

**The Chapter 5 Vecna text is Daelilah's unbidden text** from the Vecna entry (`campaign/setting/npcs/73-vecna.md:57` and `:107`): a message in her journal, beside "I was lucky to walk away", not a personal scene and seen only by her player. Placement (proposed): it appears the first time Daelilah opens her journal after a Long Rest in the Guest Room (M26) following Event 6. It is the Vecna entry's text and is not written here. **The Morana slot stays empty.** Morana holds no secret and gets none, and Vecna says "I have nothing of yours" to her in Chapter 11. The Vecna entry also sets a generic order for Chapters 5 and 6; it sits beside the control panel in T5, found in the aftermath of Event 12 (item 45, decided). The Link gains no rules (guidance and bypassing protections only).

---

## 11. `design-notes.md` plan

Each note answers: what was wrong, what replaced it, what it accomplishes. Written without naming any old module.

1. **From a random haunted house to a sandbox with a human enemy.** The source adventure's Chapter 5 was a linear dungeon. Replaced by two hubs and fixed outcomes. Accomplishes: player freedom, a clue structure that never blocks.
2. **The split-soul premise.** One villain in two bodies. Accomplishes: the Creature's plan to erase Vasili has a mirror ally. Payoff: the Rod and the sacrifice.
3. **Vasili's sacrifice.** Replaces the draft's optional rescue. Accomplishes: a clean ending and a fixed emotional beat.
4. **The Soul-Echo.** Replaces the "cannot be killed" boss with an objective. Accomplishes: the Rod becomes a puzzle, not a damage race, with fixed modifiers (batteries, the weakened shield, Godefroy) and fixed Adjusting Difficulty triggers.
5. **Azalin absent, Godefroy promoted.** Replaces the lich lieutenant with a Darklord's haunt. Accomplishes: a lieutenant the party can turn through the House's dead.
6. **The dropped party member.** The draft's fifth PC and her Mists visions are removed. Accomplishes: the four-PC party is the chapter's whole.
7. **A countable hour.** The draft's one-hour timer is kept, but as a fixed count (four things spend it) and a small cost (one fewer round of preparation). Accomplishes: preparation never gets the party punished, and the DM never judges it.
8. **Rod of Rastinon is not a Rod of Seven Parts piece.** It is Vasili's key and is not related to that artifact. Accomplishes: it can be destroyed without touching the General Hunt's structure.
9. **Four secrets, two about people.** S2 stands, and S3 (how the Mists release a prisoner) stands. S1 and S4 are secrets about the people of the story, in the manner of the other chapters' confessions: what Virginia has chosen not to ask, and what Byron and Virginia each kept from the other. Accomplishes: each secret counts in Chapter 11 and none recaps the chapter, and the two human ones set a secret kept out of kindness against Vecna's habit of harvesting them.
10. **Morana leads.** Replaces a Daelilah-centered chapter. The chapter's emotional spine is Escher's service to Strahd, carried by Morana, who has no secret to tie her to the campaign and who left Escher in Chapter 1. Accomplishes: a secretless character gets a chapter of her own, and Daelilah's Kas moment is kept for Chapters 9 and 10.
11. **The module's own places.** Every keyed area uses the module's number and name. Accomplishes: a DM with the module open finds every room by its printed number.
12. **Planted payoffs.** Kas's tell at the debrief (Chapter 9), the Link's turn to Krynn (Chapter 6), Morana's Escher thread (Chapter 1 payoff, Message Sent for a later Escher scene, and the "I have nothing of yours" beat in Chapter 11), Released on Terms (Chapters 9 and 10), and the two secrets kept out of kindness (She Has Not Asked and The Night on the Hill) against Vecna's doctrine in Chapter 11.

---

## 12. `flowchart.md` plan

Text diagram first, Mermaid later.

```
Start -> Event 01 The Vision and the Briefing
      -> Event 02 Homecoming
      -> Event 03 Sofya and the Mists
      -> Event 04 The Summons  (29, 2, 1, 2B, 2C)
      -> Event 05 Heather House  (M1, M2, M3, M6; S1 from Virginia)
      -> Event 06 The Alchemist's Confession  (M29; S1 fallback from Vasili)
            branches: Vasili Met With Compassion | Vasili Met With Hostility (Morana chooses; rejoin at 07)
      -> HUB (Events 7 and 8 in either order, no clock; Event 9 opens only once Event 8 has marked the Missing Page)
            Event 07 Mordentshire Investigation  (24, 16, 26, 12, 22; marks Diary Recovered, Rod Recovered, Mausoleum Located if it completes the second clue)
            Event 08 The House on Gryphon Hill    (39, 42 to 47; marks Missing Page Found, Penelope Freed, Lady Godefroy Appeased, and Mausoleum Located if the tracks complete the second clue; S3 from Godefroy)
      -> Event 09 The Gathering  (M8, and the Wharf 24 for the fisher; requires Missing Page Found; S2; marks Ring Secured, Fisher Saved, Byron Read the Page, and Rod Recovered and Mausoleum Located if not already marked)
      -> Event 10 The Serpent's Triumph  (M3; triggers on the first of: the fisher test at the Wharf resolved, the party's first return to the Blackard Inn after Ring Secured, or the fallback of the first Short or Long Rest or first nightfall after Ring Secured, so Fisher Saved is always decided first and the chapter never stalls; marks Byron Stabilized or Byron Left to Rest; the one-hour budget starts here)
      -> Event 11 The Weathermay Mausoleum  (T1, T3, T4, T6; Godefroy Turned or fights; Batteries Destroyed, Shield Weakened; Virginia Freed; Hour Spent if marked; S4 from Virginia in T4, and the S2 fallback in the speech)
      -> Event 12 The Soul-Echo  (T5; fixed ending; Adjusting Difficulty triggers; the opening round only if the hour is held)
      -> Event 13 The Price of Redemption  (38, 29, M3; Message Sent if Morana uses the Sending; Level Up; S3 fallback from Sofya, S4 fallback from Byron)
      -> Chapter 6
```

Notes: Events 7 and 8 can interleave with each other, and Event 7's sites stay open after Event 9 begins, until Event 10 begins. After that, visiting any of them spends the hour. Event 9 cannot start without the Missing Page, which only Event 8 marks. The Rod is the only item the finale needs, and it is always in hand by the end of Event 9 (Vasili collects it from d'Honaire at the Gathering if Event 7 did not). The Event 6 branch changes tone only. The hour changes Event 12's opening by one round and never blocks anything.

---

## 13. Open items

User rulings are applied. Items decided are listed by their old number in the Decided table and are removed from the open list, so numbering stays stable. **Decided:** 1 to 20, 22 to 24, 26 to 45, and the parts of 21 (S2 and S3) and 25 (Amanya calls out; Ireena speaks to Morana) the rulings cover. **Open:** the rest of 21 (the S1 and S4 picks) and the rest of 25.

### Decided

| # | Ruling |
|---|---|
| 1 | Keep the Rod of Rastinon as Vasili's key. It is not a Rod of Seven Parts piece and is not related to that artifact. State it in design notes |
| 2 | Drop "adjacent" for Barovia and Mordent. The Mists connect them, and Sofya's Vistani pact carries the party |
| 3 | The Dark Powers let the party leave Mordent once the Apparatus is destroyed |
| 4 | Sofya traveled with the Wild Cards as a guide, not as a sixth member |
| 5 | All four characters feel the Link beat (L4). No ranking |
| 6 | Facts-sheet line 116 is now split (done): Strahd's halves are prisoners in his domain; Azalin's halves were too, and both escaped |
| 7 | Alustriel says "another general has fallen". No numbering |
| 8 | The Rod is destroyed with the machine |
| 9 | No optional rescue of Vasili. He sacrifices himself |
| 10 | Use "Mordentshire" |
| 11 | No separate laboratory at Heather House. The corroborating notes fold into the Alchemist's Room (M29) |
| 12 | The vision supplies "Soul Harvester". The briefing covers Domains of Dread only. Vasili explains transpossession |
| 13 | Byron says he likes Vasili and does not trust him |
| 14 | A servant tends Byron. Virginia is gone |
| 15 | The Ring's holder is unlocked in Event 9. The Rod is findable earlier through d'Honaire's notes |
| 16 | Godefroy is Mordent's Darklord, present as a haunt in the House and rising from T6 in the mausoleum. He cannot leave Mordent |
| 17 | Daelilah's Kas moment is in both chapters: the seed in Chapter 9, the full beat in Chapter 10. The Chapter 5 Vecna text is Daelilah's unbidden text from the Vecna entry (a message in her journal, not a personal scene), and the Morana slot stays empty. DM 18 lines 29 and 51 and facts-sheet line 69 are edited (done) |
| 18 | No outcome for Kas's tell. Revisit in Chapter 9 |
| 19 | Drop the Favor of House Weathermay |
| 20 | Leave out the Soul Searcher |
| 21 (part) | S2 (The Creature's Plan) and S3 (Released on Terms, candidate 3A) stand. S1 and S4 are replaced by secrets about the people of the story, and the pick is open (below). Four secrets stay |
| 22 | Keep all six invented Escher lines |
| 23 | The Creature keeps Lady Godefroy and Penelope bound in the House and tells Godefroy that finishing his work will release them (invented). Freeing Penelope and appeasing Lady Godefroy turns him |
| 24 | The vision's voice stays unnamed |
| 25 (part) | Amanya calls out in the courtyard. Ireena speaks to Morana. The rest is open (below) |
| 26 | Use the draft's inspirations in the profiles |
| 27 | Elwin's ironwork order carried Byron's seal, brought by a Converted servant. Byron denies it |
| 28 | The Mummy Lord is one of Godefroy's old prisoners in the cells (46J) |
| 29 | Keep the draft's 5,000 gp reward |
| 30 | The diary keeps your draft's Barovian years (736 and 756). Barovian years are not mapped to the Realms calendar, and time moves differently in the Shadowfell. The 26 years and 1517 DR are the Material-plane count |
| 31 | Closed: Penelope is a girl (the draft). The earlier "son" was an error and is corrected |
| 32 | The Ring is a no-check handover on presenting the Missing Page, and is never stolen |
| 33 | Batteries restored to your wording: three or more destroyed weaken the Apparatus's shield in Phase Two, and any destroyed in Phase One gives the Soul-Echo disadvantage on its contested checks. Godefroy Turned gives the Rod-bearer advantage (proposed). The shield's effect is fixed as the Soul-Echo losing its first lair action (proposed) |
| 34 | All three draft mechanics restored as fixed rules (section 9): Byron's stabilization (Medicine or healing; otherwise he tells everything after one hour of rest), the one-hour clock (Hour Spent: one fewer round of preparation), and Adjusting Difficulty (two failures in a row drop the successes needed to two; two successes in a row bring one push) |
| 35 | 42N and the lab's doors in 46G are two separate doors. The maps are at low resolution, so the conclusion is probable. "44. Slick Slate" is 44A; the cellar's "44F. Private Study" is 46F; the rooftop stays 44; the smokestack stays 44F |
| 36 | The Apparatus is at T5 |
| 37 | Location audit applied (section 5): no new area is kept; Event 13's road uses 29; the room above the forge stays a feature of 16. A new area, if ever added, takes a code outside the module's range and (invented) |
| 38 | Morana left Escher in Chapter 1 |
| 39 | Escher stays offstage. Vasili's last words to him are a message the party carries, with no delivery scene in Chapter 5. At the Event 13 debrief Tasha offers a Sending and Morana may send it (Message Sent; no mechanical effect) |
| 40 | Write nothing about Morana's origin |
| 41 | Module occupants: follow the draft |
| 42 | Morana is an exception to the Academy-graduate premise (a guest in Events 2 and 13). The premise lines in `CLAUDE.md` and the facts sheet now carry the exception |
| 43 | NPC roster: the facts-sheet six (Byron, Virginia, d'Honaire, the Creature, Vasili, Sofya) plus Lord Godefroy. One-scene speakers (the village clue givers, Lady Godefroy, Penelope, Arlie) are written inside the chapter text |
| 44 | DM 08 now puts the Creature's recruitment under "Months Ago" (done and merged) |
| 45 | Vecna's generic order sits beside the control panel in T5, found in the aftermath of Event 12 |

### Open

| # | Item | What the files say | Recommendation |
|---|---|---|---|
| 25 (rest) | Wild Cards' alignment, ancestry and pronouns (Amanya, Ireena, Ismark, Dae, Hyalma), and any other Wild Card detail that needs your profiles | The draft gives some; no file gives all. The Wild Cards are not profiled (facts sheet) | Fill from your profiles. Until then the headers in section 7 say "ask" |
| 21 (rest) | The S1 and S4 picks | Section 4.2 gives three candidates per slot, each about a person of the story, with its backing, gate, fallback and Moment of Clarity answer. S2 and S3 are fixed | Take 1A (She Has Not Asked, Virginia) and 4A (The Night on the Hill, Byron and Virginia). Each costs no check, and 4A is learned in the room where Virginia is chained, so it can still be spent inside the chapter |
