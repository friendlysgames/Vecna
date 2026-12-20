# Chapter 5 Structuring Document: The House on Gryphon Hill

Working document for the DM. It is a blueprint, not chapter text: no read-aloud, no stat blocks, no check numbers, no encounter numbers. It specifies every future file of the Chapter 5 chapter journal and its four location journals, then lists everyone who speaks so you can decide who gets an NPC entry. Nothing here is written to a campaign page.

---

## 0. Header and Status

**Status.** First structuring pass, ready for your review. It follows the Ember page model in `adventure-reloaded` and `foundry-journal`. The spine is your draft "Old Shadows Surface" (four parts, sandbox, no clock, fixed outcomes). The classic module the draft descends from supplies lore and cast only, and it is never named or quoted here beyond a few words.

### Tags used in this document

| Tag | Meaning |
|---|---|
| (assumed) | One of the six assumptions in the approved plan. It stands unless you veto it. |
| (proposed) | My fixed result, name, area code or beat that closes a gap. Veto freely. |
| (invented) | New lore or a new beat with no backing in a file or in your draft. Strike it if you dislike it. |
| ask | A fact no file writes. It needs your answer. |
| (draft) | Taken from your draft as it stands. |
| (module) | Published canon the draft descends from. Private reference, never pasted. |

Checks are written as who does what to learn what. The numbers are left to drafting.

### Decisions already made (yours)

| Topic | Decision |
|---|---|
| Source draft | "Old Shadows Surface" plus the outline |
| Spine | Four parts, sandbox, no clock, fixed outcomes. The module supplies lore and cast only. No hypnosis scene, card-draw conversions or random guises |
| Plan and ending | The Creature wants to erase Vasili and wear his life. Vasili sacrifices himself in the Apparatus and the Soul-Echo is destroyed |
| Party | Daelilah central, Morana light (Escher thread), Anya and Rudolph short hooks. The draft's fifth party member is dropped |
| Lieutenant | Lord Godefroy's haunt fills the gap left by Azalin, who is not in Mordent in Chapter 5 |
| Wild Cards | The Barovia reunion stays. You will supply their profiles later |
| Roster | Not decided. Section 7 lists everyone; you decide who gets an entry |

### Assumptions (assumed)

| # | Assumption |
|---|---|
| A1 | **Dates.** The diary uses relative dates, never Barovian year numbers. The split happened about a year before the party arrives. Azalin's test and escape came after Strahd's, off the page. Strahd's rule ended 26 years ago (1491 DR, campaign year 1517 DR), so the Apparatus took most of that quarter century. |
| A2 | **Sofya's Darklord line** names Lord Wilfred Godefroy and the Dark Powers' other prisoners (a creature on the moors, a scholar who knows too much). It does not say "fractured, broken", and it does not name Strahd. |
| A3 | **Godefroy** wants his wife and daughter Penelope laid to rest. The Creature keeps them bound in the House and holds them over him (invented). The party can turn him by freeing Penelope and appeasing Lady Godefroy. He speaks. |
| A4 | **Arlie Esterbridge** stays as a deceptive-spawn scene (your own creation). Whether he gets an entry is your call. |
| A5 | **Vasili's rooms.** He rented the room above the smithy before the split and moved to Heather House after. |
| A6 | **Link texts and Vecna's writing register** for Chapter 5 are empty slots (section 10), not written. |

### Target files and Foundry page order

- Chapter journal: `campaign/chapters/05-the-house-on-gryphon-hill/` with `overview.md`, `ev-01` to `ev-13`, `flowchart.md` and `design-notes.md`.
- Foundry page order: overview, events 01 to 13 in sequence, flowchart. `design-notes.md` is dropped at conversion.
- Location journals (each a separate Foundry entry, never inside the chapter folder): `campaign/locations/mordentshire/`, `heather-house/`, `house-on-gryphon-hill/`, `weathermay-mausoleum/`, each with `area-overview.md` and one keyed-room file per area.
- No location journals for Sigil (the Chapter 2 sanctum journal serves Events 1 and 13), the Academy or the Mists. Those scenes live inside their event pages (proposed).
- All file names, area codes and outcome names below are (proposed) until you approve them.

---

## 1. `overview.md` spec

Title: `# Chapter 5: The House on Gryphon Hill`. One `[!gamemaster]` block, then backstory, Involved Characters and Dangers & Enemies. No player-safe Overview.

### The `[!gamemaster]` block, filled in

- **Requirements.** The party has finished Chapter 4. Chapter 4's closing event ends with a Link beat that points at Mordent and sends the party back to the Sigil sanctum (assumed, because Chapter 4 is being rewritten).
- **Level.** Chapter 5 is played at Level 14. The party reaches Level 15 at the chapter's close.
- **General or Threat.** The Creature Strahd, the Soul Harvester: the evil half of Strahd von Zarovich, split off by the Apparatus. He swaps the souls of Mordent's people with monsters and feeds the agony to Vecna's ritual. Ally: the Alchemist Strahd, who lives as Vasili von Holtz.
- **Vecna's Link.** Narrated as a sensation, never as a rule. It shows the coast in a vision (Event 1), holds the heading through the Mists, wrongs the party near the Converted fisher, and peaks at the mausoleum. It also guides the party on to Dargaard Keep at the close. Link texts are slots (section 10).
- **Power of Secrets.** Four secrets (proposed, section 4): The Split Soul, The Creature's Plan, What the Apparatus Is For, Vasili's Choice. Spend and keep rules live in the DM Guide and are not restated.

### Backstory outline (DM prose)

1. **Strahd's fall.** The Wild Cards ended Strahd's rule in Barovia 26 years ago. The Dark Powers moved what remained of him into Mordent as a prisoner in Godefroy's domain. Barovia was his domain; it has since rejoined Faerûn.
2. **The work.** With the lich Azalin he spent most of the quarter century building the Apparatus at the House on Gryphon Hill. It was meant to counterfeit a soul the Mists would not recognize (assumed: relative dates).
3. **The split.** About a year ago he tested it first. It tore him into the Alchemist and the Creature. Azalin's own test and escape came after, off the page. Azalin is gone from Mordent and never appears.
4. **The Alchemist.** He woke in Docteur d'Honaire's care with his memories "behind glass", found his diary in the room he once rented above the smithy, and was taken in at Heather House. He is engaged to Virginia Weathermay.
5. **The Creature.** He took the Apparatus, moved it to the Weathermay Mausoleum and serves Vecna as the Soul Harvester. His private plan is to erase Vasili and wear his life, Virginia included.
6. **Godefroy.** The Darklord's haunt serves the Creature because the Creature keeps Lady Godefroy and Penelope bound in the House (invented mechanism, see section 13).
7. **The missing pieces.** The diary's last page is torn out and hidden in the House. The Rod of Rastinon sits in a doctor's display case. The Ring of Reversion sits in Byron's safe.

### Involved Characters (list shape: bold name, faction in parentheses, one-line role)

- **Vasili von Holtz** (Heather House): the Alchemist Strahd, the party's ally, who sacrifices himself.
- **The Creature Strahd** (Vecna's generals): the Soul Harvester.
- **Lord Byron Weathermay** and **Lady Virginia Weathermay** (House Weathermay): quest-giver and the Creature's target.
- **Docteur Germain d'Honaire** (Mordentshire): keeper of the Rod.
- **Sofya Kovachi** (Vistani): guide through the Mists, returns for the party.
- **Lord Wilfred Godefroy**, **Lady Godefroy** and **Penelope Godefroy** (the House's dead): lieutenant, banshee, child ghost.
- **Arlie Esterbridge** (the House): vampire spawn posing as a castaway.
- **Elwin Hobson**, **Father Joshua**, **Tobais**, **Dominic** (Mordentshire): clue givers.
- **The Wild Cards** (Van Richten's Academy): Amanya, Ireena, Ismark, Dae and Hyalma, the party's parents.
- **Alustriel**, **Tasha** and **"Mordenkainen"** (the Wizards Three): briefing and debrief.

### Dangers & Enemies

The Creature Strahd and his Soul-Echo form. Godefroy's haunt if the party fails to turn him. The Converted (villagers with swapped souls). The House's haunts and guardians: ghosts, ghasts, wraiths, a behir, vrocks, a bound deva, a mummy lord's court, lurkers and slimes. Two vampire spawn. The Mists themselves.

---

## 2. Event list

Thirteen events (proposed final list). The first six are linear. Events 7 and 8 are sandbox hubs with no clock and no required order. Events 9 to 13 resume the line.

| # | File | Type | Trigger | Location journal | Level |
|---|---|---|---|---|---|
| 1 | `ev-01-the-vision-and-the-briefing.md` | Social | Chapter 4 closes; the Link stirs in the Sigil sanctum | none (Chapter 2 sanctum) | 14 |
| 2 | `ev-02-homecoming.md` | Social | The party steps through the portal | none | 14 |
| 3 | `ev-03-sofya-and-the-mists.md` | Social | Sunset at the western gate | none | 14 |
| 4 | `ev-04-the-summons.md` | Social | The wagon leaves the Mists | mordentshire | 14 |
| 5 | `ev-05-heather-house.md` | Social | The party reaches the manor | heather-house | 14 |
| 6 | `ev-06-the-alchemists-confession.md` | Social | A servant leads the party to Vasili | heather-house | 14 |
| 7 | `ev-07-mordentshire-investigation.md` | Exploration | Event 6 ends | mordentshire | 14 |
| 8 | `ev-08-the-house-on-gryphon-hill.md` | Exploration | The party goes to the hill | house-on-gryphon-hill | 14 |
| 9 | `ev-09-the-gathering.md` | Social | The party brings the Missing Page to Vasili | heather-house, mordentshire | 14 |
| 10 | `ev-10-the-serpents-triumph.md` | Social | The party first leaves Heather House after the Ring is secured | heather-house | 14 |
| 11 | `ev-11-the-weathermay-mausoleum.md` | Combat | The party reaches the mausoleum | weathermay-mausoleum | 14 |
| 12 | `ev-12-the-soul-echo.md` | Combat | The Creature reaches 0 Hit Points | weathermay-mausoleum | 14 |
| 13 | `ev-13-the-price-of-redemption.md` | Social | The Apparatus is destroyed | heather-house | 14 to 15 |

Every event page ends with `## Overview` and `## Summary`. The placeholder lines are given per event. Scene headings are in-fiction names, never "Combat" or "Rewards".

### Event 1: The Vision and the Briefing

- **Scenes (H3):** The Vision; The Briefing.
- **Readaloud beats:** the sanctum going still and the vision arriving (your vision paragraphs are raw material); the street, the tolling bell and the manor on the hill; the whispered line; the return to the sanctum; Alustriel's opening; "Mordenkainen" on why the Mists reject the Wizards Three's magic; Alustriel's portal offer and her remark about returning to the party's parents.
- **Social and qna:** Alustriel, Tasha, "Mordenkainen" (DM Notes name him Kas). Topics: What is a Domain of Dread? Why can't you open a portal there? Why the Academy? Who is the Soul Harvester? What is transpossession? What do the Mists do? Answers stick to the place and the vision (open item 12).
- **Exploration:** any character who had the vision and works from architecture or history recognises a coastal Domain of Dread. A miss costs nothing, because Alustriel names Mordent anyway (proposed).
- **Hazards:** none.
- **Outcomes:** none.
- **Next Steps:** Event 2.
- **Link:** slot L1 (the vision itself).
- **Spoiler note:** the page may state Kas plainly in DM text. Nothing a player hears marks "Mordenkainen" as Kas.
- **Overview / Summary:** "The party sees a fogbound coast in a vision and learns where the next general hides." / "We saw a manor on a hill above a gray sea. Alustriel says it is Mordent, and the way in is through Barovia."

### Event 2: Homecoming

- **Scenes:** The Courtyard; Family Reunions; Hyalma's Word.
- **Readaloud beats:** arrival in the Academy courtyard with the restored silver dragon statue; a parent's voice calling Daelilah (which parent: ask, recommend Amanya); one reunion beat per family (Daelilah with Amanya and Ireena, Rudolph with Ismark and Dae, Anya with Hyalma); Morana's welcome as a guest (proposed); Hyalma sending word to Sofya.
- **Social and qna:** one `[!social]` per Wild Card (profiles pending). Topics: What happened to Strahd? What do you know of the Soul Harvester? Can you come? (No: the Dark Powers would not let them leave once they entered.) What can the Academy give us?
- **Fixed results (proposed):** each family scene gives exactly one thing. Amanya tells Daelilah how the Sunsword ended Strahd's rule. Ismark gives Rudolph the lesson that a plan needs a second exit. Hyalma gives Anya the Academy's records on the Domains of Dread. The Academy gives a full Long Rest and no goods. Morana is offered a bed and a seat at the table.
- **Hazards, Outcomes:** none.
- **Next Steps:** Event 3 at sunset.
- **Overview / Summary:** "The party returns to Van Richten's Academy and its families before the road to Mordent." / "We came home to Barovia. Our parents are proud and afraid, and they cannot follow us."

### Event 3: Sofya and the Mists

- **Scenes:** The Western Gate; Three Nights on the Road; The Border; Through the Mists.
- **Readaloud beats:** the Vistani wagon and Sofya's greeting; one campfire beat per night (Sofya's tales, the Mists and the Vistani pact, the border at dawn); the fog taking the world; the thinning fog and "Welcome to Mordent."
- **Social and qna:** Sofya. Topics: About Mordent? About the Mists? About the Domains? About Strahd? About the Wild Cards? Her Darklord line follows A2.
- **Exploration:** none. The Mists are narration plus the Link beat. They carry no check and no test (the draft's test belonged to the dropped party member).
- **Morana thread (proposed, invented):** on the second night Sofya, who knew Barovia, recognises the name Belasco and says a bard of that name poured Strahd's wine. Morana decides what to say back. Nothing mechanical follows.
- **Hazards, Outcomes:** none.
- **Next Steps:** Event 4.
- **Link:** slot L2.
- **Overview / Summary:** "Sofya Kovachi guides the party through the Mists to Mordent." / "We rode three days with Sofya Kovachi and crossed the Mists. She told us the Dark Powers keep more than one prisoner in Mordent."

### Event 4: The Summons

- **Scenes:** The Crossroads; The Blackard; Two Men in Dark Blue.
- **Readaloud beats:** the village arriving out of the fog (the place page's arrival text is a model); Sofya making camp; the common room and Dominic; the guards' request.
- **Social and qna:** Dominic. Topics: Rooms and board; What is wrong in the village? Lord Weathermay? He is one of the Fearfully Silent (draft): he answers the first two freely and whispers the third to any character who is kind to him or offers pay and succeeds on a check; a miss leaves the guards to say it. The guards deliver the summons.
- **Fixed results (proposed):** the guards escort but never force. If the party declines, they leave a standing invitation, and Sofya arrives at the inn that evening with the same advice. The party goes the next morning. No outcome is marked either way.
- **Hazards, Outcomes:** none.
- **Next Steps:** Event 5.
- **Overview / Summary:** "The party arrives in Mordentshire and is summoned to Heather House." / "We reached Mordentshire. The village is frightened, and Lord Weathermay's guards came to the Blackard for us."

### Event 5: Heather House

- **Scenes:** The Parlor; An Awkward Introduction.
- **Readaloud beats:** the manor on its cliff; the parlor, Byron by the fire and Virginia at the window; Byron's request (the changed townsfolk, the missing, the reward); Vasili freezing in the doorway at the Sunsword; Byron's introduction; Vasili's excuse and exit.
- **Social and qna:** Byron, Virginia, Vasili. Byron topics: What is happening? What do you want? Who is Vasili? The reward. Virginia topics: About Vasili? She pleads that he is a victim. Byron's view of Vasili follows the place page (open item 13).
- **Exploration:** none.
- **Hazards, Outcomes:** none.
- **Next Steps:** a servant arrives with Vasili's request; Event 6.
- **Overview / Summary:** "Lord Byron Weathermay asks the party to learn what is changing his village." / "We met Lord Byron Weathermay, his daughter Virginia and her fiance Vasili, who went white at the sight of Daelilah's sword."

### Event 6: The Alchemist's Confession

- **Scenes:** In the East Wing; The Confession; Daelilah's Moment; Trust and Verification.
- **Readaloud beats:** the servant leading the party; Vasili pacing and his eyes on the Sunsword; "I am Strahd. Or what's left of him."; his account in short beats; his plea; one conditional beat for each outcome below.
- **Social and qna:** Vasili. Topics: The monster the Wild Cards fought; The Apparatus (Azalin built it with him, and Azalin is gone); The Creature; Why us; The diary; What he cannot remember (the Rod and the Ring).
- **Fixed results:** Daelilah's reply decides the branch. If she is silent, the first character who speaks to Vasili decides. Compassion marks **Vasili Met With Compassion**. Hostility marks **Vasili Met With Hostility**. In both cases he gives the same help; only his later lines change.
- **Exploration (verification, never a fail state):** *Detect Thoughts* shows guilt, fear and fragmentary memories of being Strahd. *Zone of Truth* makes him speak honestly. Sofya confirms soul-splitting is possible. His working notes in the Heather House laboratory (h06, proposed) corroborate him with no magic.
- **Secrets:** S1.
- **Outcomes:** Vasili Met With Compassion or Vasili Met With Hostility.
- **Next Steps:** Event 7 (the party sets out) and, whenever the Missing Page is read, Event 9.
- **Link:** slot L3 (the Link splits in two near Vasili).
- **Overview / Summary:** "Vasili von Holtz reveals that he is the good half of Strahd von Zarovich and asks the party to stop the other half." / "We learned that Vasili is a piece of the monster our parents fought, and he is begging us to help him end the rest."

### Event 7: Mordentshire Investigation (hub)

- **Scenes (any order):** The Wharf; The Smith's Order; The Room Above the Forge; The Alienist's House; The Burned Church; The Bookshop.
- **Readaloud beats:** one arrival beat per site; the Converted fisher's unblinking smile; the diary's discovery; the Rod in its case; Joshua's whispered account.
- **Social and qna:** Elwin Hobson (the ironwork, delivered by night); d'Honaire (patient notes, the Rod, mesmerism); Father Joshua (the Creature and cargo at the mausoleum); Tobais (the plans, and the Godefroy story). Each `[!social]` is followed by its qna run.
- **Exploration (who does what to learn what):** a character who asks the fishers kindly hears of strange lights near the Weathermay estate. A character who asks Elwin about unusual work and succeeds on a Persuasion check learns the order came two weeks ago and went to the mausoleum at night. A character who searches the room above the forge finds the diary and a smithy receipt. A character who asks d'Honaire about his patients and succeeds on a Persuasion check hears of grinding stone from the mausoleum. A character who calms Father Joshua and succeeds on a Persuasion or Intimidation check hears what he saw carried into the crypt. A character who studies Tobais's plans and succeeds on an Investigation check sees the walls and lower level are too extensive for a family crypt. Section 9 gives the fixed results. Each clue source is one of seven: the Wharf rumor, Elwin, d'Honaire's notes, Joshua, Tobais, the House's tracks (b12) and the fisher's testimony (Event 9). **Any two** mark **Mausoleum Located**.
- **Hazards:** the Converted fisher (optional). He flees into the water if confronted. If cornered he fights, but at 0 Hit Points he falls Unconscious and stable, never dead (proposed).
- **Outcomes:** Diary Recovered; Rod Recovered (or collected at the Gathering, Event 9); Mausoleum Located.
- **Next Steps:** Event 8 and Event 9, in any order. No clock.
- **Link:** slot L4 (all four feel the fisher's wrongness, not "the strongest Link").
- **Overview / Summary:** "The party investigates the village's clues." / "We found Vasili's diary, a crystal rod and a pile of signs pointing at the Weathermay crypt."

### Event 8: The House on Gryphon Hill (hub)

- **Scenes:** The Hill; The Ground Floor; The Upper Floor; The Roof and the Chapel; The Basement; The Long Way Out. Each scene points to its keyed rooms.
- **Readaloud beats:** the approach under lightning; one beat per zone's first echo (section 9); each keyed room's own beat lives in its file.
- **Social and qna:** Godefroy through his portrait (g06), Lady Godefroy (u05), Penelope (u08), Arlie (u09), the Deva (r02).
- **Godefroy qna (g06):** Who are you? What does the Creature hold over you? Where is he now? He answers the second only if the party has met Lady Godefroy or Penelope; otherwise he only orders them out.
- **Exploration (who does what to learn what):** a character who searches the desk in b07 finds the Missing Page. A character who studies the blueprints in b07 and has Arcana learns what the Apparatus is for (S3). A character who follows the gouged tracks in b08 or b12 with Survival learns they run toward the Weathermay estate (a clue source). A character who examines the portrait in g06 notices a peephole, and one who works the flue in the fireplace finds the secret passage.
- **Hazards:** the House is a dungeon crawl. All encounters are in section 8. The Mummy Lord never pursues beyond the cells (fixed). Long Rests inside the House always fail to restore anything because of the nightmares. The party can retreat at will.
- **Outcomes:** Missing Page Found; Penelope Freed; Lady Godefroy Appeased.
- **Next Steps:** Event 9 once the Missing Page is read; Event 7 sites remain open.
- **Overview / Summary:** "The party explores the haunted manor where the Apparatus was built." / "We fought through the House on Gryphon Hill and found the torn page and a trail leading to the Weathermay estate."

### Event 9: The Gathering

- **Scenes:** The Missing Page; What Vasili Remembers; The Ring; A Glimmer of Hope.
- **Readaloud beats:** Vasili reading the page ("To wear my happiness like a crown"); his tears and recovered memories; Byron handing over the Ring; the soul torn from the fisher; the fisher waking and speaking.
- **Social and qna:** Vasili, Byron, the fisher, and d'Honaire if the Rod is still to be collected (see the Rod result below). Byron topics: Why the Ring, what does it do, who ordered the ironwork (he did not).
- **Fixed results (proposed):** presenting the Missing Page needs no check and Byron hands over the Ring. If the party withholds it, Byron refuses until Virginia, told everything by the party, asks him to. The Ring always changes hands, and the branch decides only whether **Byron Read the Page**. Vasili does not go to the wharf: he stays at the manor.
- **The Rod (proposed):** if **Rod Recovered** is not marked when the Gathering begins, Vasili asks d'Honaire for the Rod in person at the Gathering, d'Honaire attends at Byron's request as the village's physician, and he hands it over there. No check. Event 7's Persuasion route is a shortcut, never a gate.
- **Exploration:** none beyond the diary comparison if the diary is held.
- **Secrets:** S2, with a fallback in Event 11.
- **Reads (proposed):** Missing Page Found (the Gathering opens on it). Diary Recovered: if marked, the party can lay the diary beside the page, and the comparison confirms the page is in Vasili's hand; nothing else follows. Rod Recovered (the Rod result above). Vasili Met With Compassion or Vasili Met With Hostility: only Vasili's tone changes, warm and leaning on the party if Compassion, formal and guarded if Hostility; the information he gives is the same.
- **Outcomes:** Ring Secured; Fisher Saved; Byron Read the Page; Mausoleum Located and Rod Recovered (each if not already marked).
- **Next Steps:** the Serpent's Triumph triggers when the party first leaves Heather House after Ring Secured.
- **Link:** none planned.
- **Overview / Summary:** "The missing page reveals the Creature's plan, and the party gets the Ring of Reversion." / "The torn page shows the Creature means to take Vasili's life. We have the Ring, and it worked."

### Event 10: The Serpent's Triumph

- **Scenes:** The Hall in Ruins; The Note; What Byron Saw.
- **Readaloud beats:** servants fleeing and smoke from a wing; Byron wounded on the floor; the note pinned by a spectral dagger; Byron's account.
- **Social and qna:** Byron (and the servant who tends him). Topics: What did he look like? Where did they go? The note.
- **Fixed results (proposed):** Byron tells everything regardless of any check. Virginia is not in the hall (open item 14), because she and Vasili have been taken. If Mausoleum Located is not marked, Byron names the family crypt. The Creature does not start the machine until the party arrives, so Short and Long Rests at Heather House are allowed.
- **Reads (proposed):** Ring Secured (the trigger). Mausoleum Located (the crypt line above). Byron Read the Page: if marked, Byron opens by saying he read the page and believed it too late; if not, he says he did not look and should have listened to Virginia; he names the crypt either way. Fisher Saved: if marked, the freed fisher is among the servants and confirms that the Creature's wagon went up the hill; he adds nothing else.
- **Hazards:** none.
- **Outcomes:** none.
- **Next Steps:** Event 11 whenever the party walks up the hill.
- **Overview / Summary:** "The Creature takes Vasili and Virginia and invites the party to watch." / "We came back to a wounded Lord Weathermay and a note signed 'S.' The Creature wants an audience."

### Event 11: The Weathermay Mausoleum

- **Scenes:** The Hill of the Dead; The Open Doors; The Stage; The Creature's Welcome; Phase One.
- **Readaloud beats:** the cemetery, the green light and the grave marker for Virginia's mother; the open doors; the Crypt with the Apparatus, Virginia chained, Vasili in the pod; the Creature's greeting and speech; Daelilah's reply branch; Godefroy's choice; one phase-ending beat.
- **Social and qna:** the Creature (brief qna runs only if the party talks before the fight). Godefroy's haunt appears (encounter in section 8, turn condition in section 9): he turns if **Penelope Freed** and **Lady Godefroy Appeased** are both marked, and otherwise fights as the Creature's lieutenant.
- **Morana beat (proposed, invented):** the Creature knows her father's face and speaks to her. Her answer decides nothing mechanical.
- **Exploration:** the batteries; Virginia's chains. Destroying any one battery marks **Batteries Destroyed** (open item 33). Freeing Virginia marks **Virginia Freed**.
- **Hazards:** Phase One (boss-design build). The Apparatus's shield is impenetrable in this phase.
- **Secrets:** fallback gates for S2 in the Creature's speech.
- **Reads:** Penelope Freed and Lady Godefroy Appeased (together they decide Godefroy Turned).
- **Outcomes:** Godefroy Turned; Batteries Destroyed; Virginia Freed.
- **Next Steps:** Event 12 when the Creature reaches 0 Hit Points.
- **Link:** slot L5 (the pull peaks).
- **Overview / Summary:** "The party faces the Creature Strahd in the Weathermay Mausoleum." / "We found the Apparatus under the Weathermay crypt. The Creature talked about our parents, and then we fought."

### Event 12: The Soul-Echo

- **Scenes:** The Creature's Last Form; The Rod in the Machine; The Golden Light; What the Machine Left.
- **Readaloud beats:** the vortex of shadow; the Soul-Echo's voice; the Rod going in; the Apparatus turning gold; Vasili stepping out and meeting his other half; "It ends now."; his farewell (one variant per outcome); the explosion; the crater and the blade.
- **Social and qna:** Vasili's farewell only.
- **Exploration (who does what):** a character holding the Rod stands at the control panel and contests the Soul-Echo's will; allies guard that character and give the Help action. Two readings of Batteries Destroyed are on the table (open item 33): the draft's, where it gives the Soul-Echo disadvantage on its contested checks (recommended), or the simplified one in this plan, where it gives the Rod-bearer advantage. Godefroy Turned gives the Rod-bearer advantage (proposed). The draft's count of successes stands and is not adjusted (section 9; open item 34).
- **Hazards:** Phase Two, the Soul-Echo (boss-design build), with its lair actions ordered, not rolled.
- **Secrets:** S4.
- **Reads (proposed):** Rod Recovered (always marked by now, so a character always holds the Rod). Batteries Destroyed and Godefroy Turned (the advantage above). Vasili Met With Compassion or Vasili Met With Hostility (his farewell is warm or formal, and says the same thing). Virginia Freed: if marked, he speaks his last words to her within reach; if not, he speaks them across the chamber and the golden surge snaps her chains as he goes.
- **Outcomes:** none. The ending is fixed: Vasili dies, the Soul-Echo is destroyed, the Apparatus is destroyed, the Rod is destroyed with it (open item 8).
- **Next Steps:** Event 13.
- **Overview / Summary:** "The party must use the Rod of Rastinon to overload the Apparatus." / "We drove the Rod into the machine. Vasili chose to take the Creature into the light with him."

### Event 13: The Price of Redemption

- **Scenes:** The Cliffs of Heather House; The Road Back; The Sanctum; Level Up.
- **Readaloud beats:** the funeral on the cliff and Virginia's rose; Byron's thanks and the reward; Virginia's words (variant per outcome); Daelilah's moment with Virginia; Sofya's return and the Mists; the Academy courtyard and the Wild Cards (always occurs, because the portal is there); the sanctum and the debrief.
- **Social and qna:** Byron, Virginia, Sofya, the Wild Cards, Alustriel, Tasha, "Mordenkainen". Topics at the debrief: How did you do it? What was the Apparatus? What do we do next?
- **Exploration:** any character who watches "Mordenkainen" at the debrief and succeeds on an Insight check notices his questions are only about killing generals efficiently. It has no mechanical effect (open item 18).
- **Fixed results:** Alustriel does not number the generals (open item 7).
- **Outcomes:** none new. Reads Penelope Freed, Virginia Freed, Byron Read the Page, Vasili Met With Compassion, Vasili Met With Hostility, Godefroy Turned, Ring Secured.
- **Next Steps:** `#### Level Up`: the party reaches Level 15, and Vecna's Link now points toward Krynn and Dargaard Keep, narrated as a sensation (slot L6). Then Chapter 6.
- **Overview / Summary:** "The party buries Vasili, returns to Sigil and reports to the Wizards Three." / "We buried Vasili above the sea. The Soul Harvester is gone, and Alustriel has our next target."

---

## 3. Event Outcomes registry

Names are written once and reused verbatim. An outcome appears only where a later event reads it.

| Outcome | Marked in | Marked when | Read by |
|---|---|---|---|
| Vasili Met With Compassion | 6 | Daelilah (or the first speaker) answers with compassion | 9, 12, 13 |
| Vasili Met With Hostility | 6 | Daelilah (or the first speaker) answers with hostility | 9, 12, 13 |
| Diary Recovered | 7 | The party takes the diary from the room above the forge | 9 |
| Rod Recovered | 7 or 9 | d'Honaire hands over the Rod, in Event 7 or, if it is not in hand by then, at the Gathering in Event 9 when Vasili asks him (proposed) | 9, 12 |
| Mausoleum Located | 7 or 9 | Any two of the seven clue sources listed in Event 7 (the fisher's testimony, from Event 9, is one of the seven) | 10 |
| Missing Page Found | 8 | The party opens the concealed drawer in b07 | 9 |
| Penelope Freed | 8 | The party escorts Penelope off the grounds | 11, 13 |
| Lady Godefroy Appeased | 8 | The party shows the banshee compassion | 11 |
| Ring Secured | 9 | Byron hands over the Ring | 10 (the trigger), 13 |
| Byron Read the Page | 9 | The party shows Byron the Missing Page. Not marked if the party withholds it and Virginia asks him instead | 10, 13 |
| Fisher Saved | 9 | The Ring frees the fisher | 10 |
| Godefroy Turned | 11 | Penelope Freed and Lady Godefroy Appeased are both marked | 12, 13 |
| Batteries Destroyed | 11 | Any one arcane battery is destroyed (departure from the draft, open item 33) | 12 |
| Virginia Freed | 11 | The party breaks Virginia's chains | 12, 13 |

Notes:

- **Lady Godefroy** is only released if Penelope Freed is also marked (the two pass on together at the gate). Appeased alone stops her attack and gets the clue.
- **No outcome** is made for the Deva, Arlie, the Wharf fight or the debrief, because no later event reads them.
- The draft's optional "Saving Vasili" branch would need a Vasili Spared outcome and is dropped (open item 9).

---

## 4. Secrets registry

Rule source: DM 14 (secrets are learned through social interaction, investigation or showing empathy; the DM says "You have learned a powerful secret" and names it). No file names a Chapter 5 secret, so all four are the draft's "Secrets Learned" list, given gates and flat statements. Names and wording are (proposed).

| Secret | Flat statement (DM text) | Gate | Event | Fallback |
|---|---|---|---|---|
| The Split Soul | A soul split by the Apparatus divides along conscience and appetite, and both halves keep every memory. | Any character who hears Vasili's account in full and succeeds on an Insight check, or whose reply marks Vasili Met With Compassion | 6 | Vasili repeats it to anyone who asks in Event 9 |
| The Creature's Plan | The Creature means to erase Vasili and live his life, with Virginia. | Any character who reads the Missing Page itself and succeeds on an Investigation check | 9 | The Creature's speech (Event 11): any character who listens and succeeds on an Insight check |
| What the Apparatus Is For | The Apparatus harvests the agony of swapped souls, and Vecna feeds it into the Ritual of Remaking. | Any character who studies the blueprints in b07 and succeeds on an Arcana check. Anya learns it without a check (proposed; her Forbidden Text, see section 10) | 8 | Tasha's debrief questions in Event 13 (keep only) |
| Vasili's Choice | Vasili redeemed himself by choosing to die with the Creature. | Any character who answers Vasili before he enters the Apparatus (empathy, no check) | 12 | None |

Notes:

- **Spending** follows DM 14: one spend per chapter, with no timing gate. Note, not a rule: Vasili's Choice is learned in Event 12, one scene before the chapter's last (Event 13), so in practice it is a keep. The first two are available from Events 6 and 9.
- **Moment of Clarity answers (proposed), decided in text:** in Event 8, the Apparatus is not in the House; in Event 11, the shield will not break until the Creature is brought low; in Event 12, the Soul-Echo cannot be killed by blows, only by the Rod.
- **Chapter 11 pool.** Four learnable secrets raise the Keeping Secrets count. Confirm that four is wanted (open item 21).

---

## 5. Location journals

All area codes and file names in these tables are (proposed). Flag key: R readaloud needed, N NPC present, K check, H hazard or combat, S secret, I item.

### 5a. `mordentshire` (village sites)

**Area Overview fields.**

- **Levels & Elevation:** the village sits at the foot of the sea cliffs. The wharf lies below. The church stands on a rise.
- **Illumination:** overcast daylight. Fog at night, with lamps only at the inn and the forge.
- **Terrain:** damp cobbles and steep lanes.
- **Inhabitants:** frightened villagers (the Fearfully Silent), fishers, the named NPCs below. During Event 7, Converted townsfolk walk unmarked among them.
- **Enemies:** none by default. During Event 7 the Converted fisher.
- **Named mechanics:** **The Converted** (swapped souls show wrong eyes; Link beat L4) and **Clue Tally** (any two of seven sources mark Mausoleum Located).

| Code | File | Area | Flags |
|---|---|---|---|
| m01 | `m01-the-crossroads.md` | Crossroads camp, Sofya's wagon | R, N |
| m02 | `m02-the-blackard-inn.md` | Inn, Dominic | R, N, K |
| m03 | `m03-the-wharf.md` | Docks, the Converted fisher | R, N, K, H |
| m04 | `m04-the-smithy.md` | Elwin Hobson | R, N, K |
| m05 | `m05-the-room-above-the-forge.md` | Vasili's old room, diary | R, K, I, S |
| m06 | `m06-the-alienists-house.md` | d'Honaire's sanitarium, the Rod | R, N, K, I |
| m07 | `m07-the-burned-church.md` | Father Joshua | R, N, K |
| m08 | `m08-the-bookshop.md` | Tobais, plans, Godefroy's story | R, N, K, I |

### 5b. `heather-house`

**Area Overview fields.**

- **Levels & Elevation:** a manor on a sea cliff. East wing, second floor holds Vasili's rooms. Estate grounds and the mausoleum hill lie beyond the fence.
- **Illumination:** firelit parlor, dim halls, grounds under overcast skies.
- **Terrain:** fenced lawns, gravel drive, a cliff garden above a steep drop to the sea.
- **Inhabitants:** the Weathermays, House Weathermay guards, servants. Vasili from Event 5.
- **Enemies:** none. In Event 10 the manor has just been attacked, and the hall is smoking and empty of foes.
- **Named mechanic:** **House Weathermay's guests**: Long and Short Rests are allowed here, always.

| Code | File | Area | Flags |
|---|---|---|---|
| h01 | `h01-the-gate-and-grounds.md` | Gate, drive, guards | R, N |
| h02 | `h02-the-parlor.md` | Byron and Virginia meet the party | R, N |
| h03 | `h03-vasilis-quarters.md` | East wing, second floor | R, N, S |
| h04 | `h04-lord-byrons-study.md` | The safe and the Ring | R, N, K, I |
| h05 | `h05-the-great-hall.md` | Event 10's scene | R, N |
| h06 | `h06-vasilis-laboratory.md` | The manor's laboratory (place page); corroborating notes (proposed) | R, K |
| h07 | `h07-the-cliff-garden.md` | The funeral | R, N |
| h08 | `h08-the-guest-rooms.md` | The party's lodging | R |

### 5c. `house-on-gryphon-hill`

About 38 areas, grouped by level. Codes start with the level letter (x outside, g ground, u upper, r roof, b basement). They do not follow the module's numbering. The Hidden Track (b13) is the draft's own area 47.

**Area Overview fields.**

- **Levels & Elevation:** three storeys plus roof towers, a basement and cells, and a two-storey laboratory dome that runs from the basement floor to the roof. A shaft and a hidden ladder join the levels.
- **Illumination:** dark. Dim light by day through grimy windows, Darkness at night and in windowless rooms.
- **Terrain:** swollen oak doors, rotten stairs, unstable roof, flooded stair, weak floor at the chapel.
- **Inhabitants:** ghosts of the Godefroy household, Arlie, the Deva, and the guardians listed in section 8.
- **Enemies:** per section 8.
- **Named mechanics:** **Nightmares** (Long Rests restore nothing), **Psychic Echoes** (one per zone on first entry, fixed), **Gryphon Guardians** (the statues animate if a character leaves by g01 carrying the ruby brooch from u05), **The Lightning Dome** (hazard in b08 and b09).

| Code | File | Area | Flags |
|---|---|---|---|
| x01 | `x01-the-approach.md` | Hill, fog, lightning | R |
| g01 | `g01-the-front-door.md` | Knocker trap, statues | R, K, H |
| g02 | `g02-the-foyer.md` | Footprints | R, K |
| g03 | `g03-the-grand-stair.md` | Unstable stair | R, H |
| g04 | `g04-the-long-hall.md` | Portraits, three ghosts | R, N, H |
| g05 | `g05-the-reception.md` | Ghasts | R, H |
| g06 | `g06-the-dining-hall.md` | Godefroy's portrait, peephole | R, N, K, H |
| g07 | `g07-the-kitchen.md` | No encounter | R |
| g08 | `g08-the-study.md` | Vasili's note | R, I |
| g09 | `g09-the-library.md` | Secret door | R, K |
| g10 | `g10-the-hidden-passage.md` | Crack to the lab, ladder | R, K |
| g11 | `g11-the-fireplace-passage.md` | Peephole route | R |
| g12 | `g12-the-servants-entrance.md` | Falling portcullis | R, H |
| g13 | `g13-the-iron-doors.md` | Glyph | R, H |
| u01 | `u01-the-top-of-the-stairs.md` | Behir | R, H |
| u02 | `u02-the-guest-quarters.md` | Wraiths | R, H |
| u03 | `u03-the-servants-quarters.md` | Secret door | R, K |
| u04 | `u04-the-closet.md` | Illusion | R, K |
| u05 | `u05-the-masters-quarters.md` | Lady Godefroy, strongbox, brooch | R, N, K, H, I |
| u06 | `u06-the-masters-walk.md` | Trapdoor | R, K, H |
| u07 | `u07-the-west-tower-stair.md` | Slick stair | R, H |
| u08 | `u08-the-north-tower-stair.md` | Penelope | R, N |
| u09 | `u09-the-upper-study.md` | Arlie | R, N, K, H |
| r01 | `r01-the-rooftop.md` | Vrocks, unstable roof | R, H |
| r02 | `r02-the-tower-chapel.md` | Bound Deva, altar chest | R, N, K, H, I |
| b01 | `b01-the-basement.md` | Landing | R |
| b02 | `b02-the-pantry.md` | Rust monster | R, H |
| b03 | `b03-the-wine-cellar.md` | Secret compartment | R, K |
| b04 | `b04-the-secret-entry.md` | Mummy | R, K, H |
| b05 | `b05-the-private-room.md` | Coffins | R, K |
| b06 | `b06-the-secure-door.md` | Locks, poison trap | R, K, H |
| b07 | `b07-the-private-study.md` | Blueprints, lurker, Missing Page | R, K, H, I, S |
| b08 | `b08-the-laboratory.md` | Tracks, lightning | R, K, H |
| b09 | `b09-the-shaft.md` | Electrified ladder | R, H |
| b10 | `b10-the-lost-cells.md` | Mummy lord's court | R, H, I |
| b11 | `b11-the-long-passage.md` | Green slime | R, K, H |
| b12 | `b12-the-true-way.md` | Tracks | R, K |
| b13 | `b13-the-hidden-track.md` | Vampiric mist | R, K, H |

### 5d. `weathermay-mausoleum`

**Area Overview fields.**

- **Levels & Elevation:** a hilltop mausoleum above Mordentshire's cemetery. The interior is much larger than the exterior, a vaulted chamber with a sunken center.
- **Illumination:** green light from the Apparatus, otherwise Darkness.
- **Terrain:** broken stone and debris, sarcophagi as cover, wires and cables across the floor.
- **Inhabitants:** the Creature, Virginia (chained), Vasili (in the pod). Godefroy's haunt (section 8; turn condition in section 9).
- **Enemies:** the Creature (Phase One), the Soul-Echo (Phase Two), Godefroy's haunt if not turned.
- **Named mechanics:** **The Apparatus Shield** (impenetrable in Phase One, falls to the overload in Phase Two; open item 33), **Arcane Batteries**, **Virginia's Chains**, **Sarcophagus Cover**.

| Code | File | Area | Flags |
|---|---|---|---|
| w01 | `w01-the-hill-and-the-cemetery.md` | Approach, grave marker | R |
| w02 | `w02-the-open-doors.md` | Entrance | R |
| w03 | `w03-the-crypt-chamber.md` | The stage, the Creature, Virginia; the Creature's speech carries S2's fallback gate | R, N, K, H, S |
| w04 | `w04-the-soul-forge.md` | The Apparatus and pod | R, N, K, H, S |
| w05 | `w05-the-crater.md` | Aftermath, the Blade | R, I |

---

## 6. Items table

| Item | Function | Holder | Location | How the party gets it | What it teaches or does |
|---|---|---|---|---|---|
| The Alchemist's Diary | Strahd's record of the work and the split | Nobody | Under the mattress in m05 | Search the room; automatic | The Apparatus's history and the split (S1 support) |
| The Missing Page | The Creature's last entry before the split | The Creature | Concealed drawer in b07 | Search the drawer in b07 after the lurker; any character who searches | The Creature's plan (S2) |
| Rod of Rastinon | Crystal key to the Apparatus's control panel | d'Honaire | Display case in his study (m06) | He hands it over on the fixed rules in section 9; if it is not in hand by Event 9, Vasili asks for it in person at the Gathering and d'Honaire hands it over there (proposed). Not a Rod of Seven Parts piece | Overloads the machine in Event 12; destroyed with it |
| Ring of Reversion | Restores a transpossessed soul | Byron | His safe (h04) | Byron hands it over (section 9) | Frees the Converted fisher; proof of the Apparatus |
| The Apparatus | Swaps souls and harvests agony | The Creature | Weathermay Mausoleum (w04) | Not obtained | Destroyed in Event 12 |
| Ruby brooch | A Godefroy relic that alerts the Creature | None | Master's wardrobe (u05) | Taking it | The Creature greets that character first in Event 11; the statues animate if it leaves by g01 (proposed) |
| Blade of the Redeemed | Strahd's mortal sword, cleansed | Nobody | The crater (w05) | Found automatically after Event 12 | Legendary, numbers per the draft; reviewed by the item designer |
| House loot | The draft's treasure, unchanged | Various | b10, r02, u05 | Per area | Draft values stand |

- **Soul Searcher** (module): not in your draft and not placed. Recommend leave out, because the fisher scene already shows who is converted (open item 20).
- **Favor of House Weathermay** (draft): recommend drop, because the party never returns to Mordent (open item 19).

---

## 7. Speaking-roles ledger

The user decides who gets an entry. Status values: **roster** (on the facts-sheet Chapter 5 roster), **candidate**, **non-speaking**, **awaiting your profile** (Wild Cards), **existing entry** (already written). Origin values: draft, module, new. Header = `Name (Alignment, Ancestry, pronouns)` only where a file writes the fields; "ask" otherwise. Alignment follows the stat block the chapter picks (session 5 ruling), so the Noble and Vampire blocks supply it later.

### 7a. Sigil, the Academy and the road

| # | Character | Event: scene | Says or does | Origin | On roster | Header | Status |
|---|---|---|---|---|---|---|---|
| 1 | Alustriel Silverhand | 1, 13: briefing, debrief | Briefs on Domains of Dread and the portal; congratulates | draft | no (Ch 2) | Alustriel Silverhand (Chaotic good, Human, she/her) | existing entry (11) |
| 2 | Tasha | 1, 13 | Explains transpossession; asks technical questions | draft | no (Ch 2) | Tasha (Chaotic neutral, ask, she/her) | existing entry (12) |
| 3 | "Mordenkainen" (Kas) | 1, 13 | Routes the party; asks only tactical questions | draft | no (Ch 2, 9) | Kas (Neutral evil, Human, he/him) | existing entry (13) |
| 4 | The vision's voice | 1: the vision | One whispered line | draft | no | none | unnamed |
| 5 | Amanya | 2, 13: reunion, return | Welcomes Daelilah; tells how the Sunsword ended Strahd | draft | no | ask | awaiting your profile |
| 6 | Ireena Kolyana | 2, 13 | History professor, Daelilah's mother | draft | no | ask | awaiting your profile |
| 7 | Ismark Kolyanovich | 2, 13 | Gruff Master-at-Arms, Rudolph's father | draft | no | ask | awaiting your profile |
| 8 | Dae Goltorah | 2, 13 | Headmistress, Rudolph's mother | draft | no | ask | awaiting your profile |
| 9 | Hyalma Stonepond | 2: Hyalma's Word | Sends word to Sofya | draft | no | ask | awaiting your profile |
| 10 | Sofya Kovachi | 3, 4, 6, 13 | Guide, lore, return to Barovia | draft | **yes** | ask | roster; no profile, no voice |
| 11 | Academy students, scholars | 2: courtyard | Background | draft | no | none | non-speaking |

### 7b. Mordentshire

| # | Character | Event: scene | Says or does | Origin | On roster | Header | Status |
|---|---|---|---|---|---|---|---|
| 12 | Dominic | 4, 7: the Blackard | Innkeeper; whispers that Byron asks about newcomers | draft, module | no | ask | candidate |
| 13 | House Weathermay guards (two) | 4: the summons | The taller delivers the request | draft | no | none | unnamed speaker |
| 14 | The Converted fisher | 7, 9: the wharf | Smiles with wrong eyes; wakes and tells what he heard | draft | no | none | unnamed speaker |
| 15 | Elwin Hobson | 7: the smithy | Smith; the ironwork order | draft, module | no | ask | candidate |
| 16 | Docteur Germain d'Honaire | 7: the sanitarium; 9: the Gathering (if the Rod is still to be collected) | Skeptic; patient notes; the Rod | draft, module | **yes** | ask | roster; the profile in the planning file is stale |
| 17 | Father Joshua | 7: the church | Terrified witness | draft, module (Joshua Talbot) | no | ask | candidate |
| 18 | Tobais | 7: the bookshop | Plans; Godefroy's story | draft, module (Tobais Kenkiny) | no | ask | candidate |
| 19 | Gwydion, town balladier | 4: Blackard common room | Rumor source; not used by the draft | module | no | ask | candidate (not placed) |
| 20 | Luker, Marston, Ellie (sanitarium patients) | 7: the sanitarium | Ravings; not used by the draft | module | no | ask | candidate (not placed) |
| 21 | Other module townsfolk (Kirk Terrinton, Malvin Heatherby, Vogler Kervil, Solita Maravan, Sir Tabb Finhallen, the Archers and others) | none | Not placed | module | no | ask | non-speaking |

### 7c. Heather House

| # | Character | Event: scene | Says or does | Origin | On roster | Header | Status |
|---|---|---|---|---|---|---|---|
| 22 | Lord Byron Weathermay | 5, 9, 10, 13 | Quest-giver; hands over the Ring; wounded; funeral | draft, module | **yes** | Byron Weathermay (ask, ask, he/him) | roster |
| 23 | Lady Virginia Weathermay | 5, 11, 12, 13 | Pleads for Vasili; chained; mourns | draft, module | **yes** | Virginia Weathermay (ask, ask, she/her) | roster |
| 24 | Vasili von Holtz (the Alchemist Strahd) | 5, 6, 9, 12 | Confesses; reads the page; sacrifices himself | draft, module | **yes** | Vasili von Holtz (ask, ask, he/him implied by DM 10) | roster |
| 25 | Heather House servant | 6: summons; 10: tending Byron | One line | draft | no | none | unnamed speaker |
| 26 | Mistress Ardent | 6, 10: could be the servant | Virginia's retainer and childhood friend | module | no | ask | candidate (not placed) |
| 27 | Other module household (the Fielders, Winifred Kleinen, Bridget Dumas, the Heatherbys) | none | Not placed | module | no | ask | non-speaking |

### 7d. The House on Gryphon Hill

| # | Character | Event: scene | Says or does | Origin | On roster | Header | Status |
|---|---|---|---|---|---|---|---|
| 28 | Lord Wilfred Godefroy (haunt) | 8: g06 portrait; 11 | Warns the party off; says the Creature holds his family; turns or fights | new (module haunt; the draft says only "a Darklord" and "former Godefroy servants") | no | Wilfred Godefroy (ask, ask, he/him) | candidate |
| 29 | Lady Godefroy | 8: u05 | Banshee; grief; the clue "one half wept" | draft, module | no | ask | candidate |
| 30 | Penelope Godefroy | 8: u08 | Wants to leave; the machine below | draft, module | no | ask | candidate |
| 31 | Three servant ghosts | 8: g04 | "Join us in eternal service" | draft | no | none | non-speaking beyond one chant |
| 32 | Arlie Esterbridge | 8: u09 | Posing as a shipwrecked sailor | draft, module | no | ask | candidate (assumed A4) |
| 33 | The bound Deva | 8: r02 | One command | draft | no | none | unnamed speaker |
| 34 | The dining-hall vampire spawn | 8: g06, g11 | Stalks silently | draft | no | none | non-speaking |
| 35 | Module named undead (Tandle Coreystal, Gaston Imrad, Sheckle Duskman, Carl Ramm, Ellen Stinworthy, Karen Edgerton) | 8: optional names | Not placed | module | no | none | non-speaking |
| 36 | Creatures with no lines | 8 | Ghasts, wraiths, behir, vrocks, rust monster, lurker, mummy lord's court, mist | draft | no | none | non-speaking |

### 7e. The Mausoleum and the close

| # | Character | Event: scene | Says or does | Origin | On roster | Header | Status |
|---|---|---|---|---|---|---|---|
| 37 | The Creature Strahd | 10, 11, 12 | The note signed "S."; the speech; Phase Two taunts | draft, module | **yes** | Creature Strahd (ask, ask, he/him implied by DM 10) | roster |
| 38 | The Soul-Echo | 12 | The Creature's second form; same voice | draft | no | none | form of row 37 |
| 39 | Converted villagers (the Creature's minions) | 11 | Background | draft | no | none | non-speaking |
| 40 | Azalin | none | Absent; backstory in the diary and Vasili's account only | draft | no | none | no appearance |
| 41 | Lady Elise Weathermay | 11: grave marker | Virginia's mother, dead | draft | no | none | non-speaking |
| 42 | Vecna | none | No scene; Link slots only | n/a | no | none | non-speaking |
| 43 | The dropped party member | none | The draft's Mists and Vasili visions are removed | draft | no | none | removed |

**Roster check.** The six facts-sheet names appear in rows 10, 16, 22, 23, 24 and 37. The Wild Cards are rows 5 to 9. Row count: 43.

---

## 8. Encounter register

Numbers deferred. The Hard, Medium and Deadly labels are the draft's and are re-derived by the builder. Route: **boss-design** for named bosses and lieutenants, **cr2-encounter-builder** for every other fight (tier 3). The draft's "Vampire stat block with modifications" for the Creature is replaced by a boss-design build. Creature names are the draft's; confirm each against 2024 sources through rules-lookup before use.

| Event | Area | Creatures | Role | Route |
|---|---|---|---|---|
| 7 | m03 | Converted fisher (Sahuagin Warrior stat block, reduced) | Optional fight, flees first | standard |
| 8 | g01 | Will-o'-Wisp (cursed knocker), Stone Golems (statues, fixed trigger) | Trap and guardian | standard |
| 8 | g04 | Three Ghosts | Hard | standard |
| 8 | g05 | Two Ghasts | Medium | standard |
| 8 | g06, u09 | Vampire spawn pair (the second is Arlie) | Stalkers | standard |
| 8 | u01 | Behir | Hard | standard |
| 8 | u02 | Two Wraiths | Hard | standard |
| 8 | u05 | Banshee (Lady Godefroy) | Deadly unless appeased | standard |
| 8 | r01 | Four Vrocks | Deadly | standard |
| 8 | r02 | Bound Deva | Deadly unless freed | standard |
| 8 | b02, b04, b07 | Rust Monster, Mummy, Lurker Above | Single monsters | standard |
| 8 | b08 | Lightning Elemental after three strikes in a row | Hazard escalation | standard |
| 8 | b10 | Mummy Lord, Wight, Mummy | Deadly | standard |
| 8 | b11, b13 | Green slime hazard, Vampiric Mist | Hazard, Medium | standard |
| 11 | w03, w04 | **The Creature Strahd** (Phase One) | Boss | boss-design |
| 11 | w03 | **Godefroy's haunt** (if not turned) | Lieutenant | boss-design |
| 12 | w04 | **The Soul-Echo** (Phase Two) | Boss | boss-design |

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
| Elwin's order "from Lord Weathermay" | The order carried Byron's seal and was brought by a servant with wrong eyes (invented). Byron denies ordering anything in Event 9 |
| d'Honaire and the Rod | He hands over the Rod if any character names it as Vasili's and succeeds on a Persuasion check, or if Vasili asks in person. If the Rod is not in hand by Event 9, Vasili asks him in person at the Gathering, he attends at Byron's request, and he hands it over there. A miss never blocks the chapter. He never offers to join |
| Psychic echoes "at the DM's discretion" | One echo on first entry to each of four zones (ground floor, upper floor, roof and chapel, basement). No echo anywhere else |
| Gryphon statues "stolen property determined by the DM" | They animate if a character leaves by g01 carrying the ruby brooch (u05) |
| Vampire spawn stalking at "an opportune moment" | The dining-hall spawn attacks the first time one character is alone, or at the party's first Short Rest in the House. Arlie attacks the first time he is alone with a character or when the party sees through him |
| Banshee "may cease hostilities" | Compassion ends her attack and gets the clue. Release needs Penelope Freed too |
| Godefroy's turn (the draft has no lieutenant here) | He turns if **Penelope Freed** and **Lady Godefroy Appeased** are both marked. Otherwise he fights as the Creature's lieutenant. No roll decides it (proposed) |
| Penelope's departure | If a character she possesses carries her off the grounds, she passes on, and the character gains Heroic Inspiration. Refusing or attacking her makes her flee at half Hit Points |
| Deva's alternatives | A character who identifies the binding as a curse and casts *Remove Curse* or *Dispel Evil and Good* frees it. The Deva restores every character's Hit Dice and leaves. Otherwise it fights |
| Mummy Lord "if the party is struggling" | He never leaves the cells. Retreat is always possible |
| Ring refused by Byron | The page needs no check and the Ring changes hands. Withholding it brings Virginia's request. The Ring is never stolen in the plan (departure from the draft, open item 32) |
| Byron's stabilization (Event 10) | The draft makes him stabilize on a Medicine check or healing magic before he talks. The plan has a servant tend him, and he tells everything regardless of any check or healing (proposed; departure from the draft, open item 34) |
| "Combat (Optional)" for the fisher | He flees from a confrontation and fights only if cornered. At 0 Hit Points he falls Unconscious and stable, never dead |
| "More than an hour" clock | Dropped. The Creature will not start the machine until the party arrives. Rests are allowed (departure from the draft, open item 34) |
| "Softened up" Phase One | Phase Two begins when the Creature reaches 0 Hit Points. Nothing else triggers it |
| Contested-check count and "Adjusting Difficulty" | The draft's count stands. No reduction, no push effect (departure from the draft, open item 34) |
| "Saving Vasili" optional branch | Dropped. Vasili steps past any grasping hand, because the choice is his, and the golden surge keeps everyone back a round |
| "Allow her player a moment" (Daelilah, Virginia) | Daelilah's moment with Virginia always occurs at the funeral, one conditional beat per outcome |
| "If the party chooses to visit the Academy" | Always occurs, because the portal is in the courtyard |
| Ruby brooch curse "aware of their presence" | The Creature greets that character by name and targets them first in Event 11. Nothing else |
| Kas's tell "might plant seeds" | The Insight success notices; it has no mechanical effect in Chapter 5 |

---

## 10. Party threads and Link beats

### Party threads

- **Daelilah (central).** (a) Event 2: Amanya on how the Sunsword ended Strahd's rule. (b) Event 5 and 6: Vasili's eyes go to the Sunsword, and her reply decides his later lines. (c) Event 11: the Creature taunts her about her parents; one fixed reply per answer (defiance, silence, immediate action). (d) Event 12: Vasili's farewell looks at her. (e) Event 13: her moment with Virginia and the Academy return with Amanya. **The Survivor's Debt is not touched** in Chapter 5 (DM 18: the stranger stays unnamed until Chapter 9). The draft's cloaked figure belonged to the dropped party member and is not reused (open item 17).
- **Morana (light).** DM 18: Chapter 5 reminds her of what she left. (a) Event 3: Sofya's memory of her father (invented, optional). (b) Event 6: Vasili recognises her name and apologizes for what the Strahd he was did to the consort's household (invented). (c) Event 11: the Creature's remark about her father's face, answered or not (invented).
- **Anya (short hook).** Her Forbidden Text. DM 18 suggests she be the one who recognizes a general's role in the ritual. The plan makes her learn S3 (What the Apparatus Is For) without a check, once she sees the blueprints or the harvest at work (proposed). Event 2: Hyalma's records.
- **Rudolph (short hook).** DM 18: give him chances to plan and lead. Event 2: Ismark's lesson. Event 10: Byron and the guards turn to him when the party plans the assault. The contract is not touched.
- **Kas.** Event 13: his tell (section 2). No outcome, because Chapter 9 does not read one.

### Link slots (empty; no text written)

| Slot | Event | What it must carry |
|---|---|---|
| L1 | 1 | The vision of the coast; your vision paragraphs are the raw material |
| L2 | 3 | The pull stays steady while the Mists hide everything else |
| L3 | 6 | The pull splits in two near Vasili, echoing "two voices" |
| L4 | 7 | All four characters feel a wrongness near the fisher (replaces "the strongest Link") |
| L5 | 11 | The pull peaks at the mausoleum. Narration only: the shield falls to the overload, not to the Link |
| L6 | 13 | Level Up: the pull turns toward Krynn and Dargaard Keep |

**Vecna's writing register.** No Chapter 5 scene needs a Vecna note. If you want one at the Creature's speech in Event 11, it is an empty slot (proposed). The Link gains no rules (guidance and bypassing protections only).

---

## 11. `design-notes.md` plan

Each note answers: what was wrong, what replaced it, what it accomplishes. Written without naming any old module.

1. **From a random haunted house to a sandbox with a human enemy.** The source adventure's Chapter 5 was a linear dungeon. Replaced by two hubs and fixed outcomes. Accomplishes: player freedom, a clue structure that never blocks.
2. **The split-soul premise.** One villain in two bodies. Accomplishes: the Creature's plan to erase Vasili has a mirror ally. Payoff: the Rod and the sacrifice.
3. **Vasili's sacrifice.** Replaces the draft's optional rescue. Accomplishes: a clean ending, a fixed emotional beat, a secret (Vasili's Choice).
4. **The Soul-Echo.** Replaces the "cannot be killed" boss with an objective. Accomplishes: the Rod becomes a puzzle, not a damage race.
5. **Azalin absent, Godefroy promoted.** Replaces the lich lieutenant with a Darklord's haunt. Accomplishes: a lieutenant the party can turn through the House's dead.
6. **The dropped party member.** The draft's fifth PC and her Mists visions are removed. Accomplishes: the four-PC party is the chapter's whole.
7. **No clock.** Replaces the draft's one-hour timer. Accomplishes: players never feel punished for preparing.
8. **Rod of Rastinon is not a Rod of Seven Parts piece.** Accomplishes: it can be destroyed without touching the General Hunt's structure.
9. **Four secrets.** Accomplishes: one secret per act of the chapter, with fixed gates and fallbacks.
10. **Planted payoffs.** Kas's tell at the debrief (Chapter 9), the Link's turn to Krynn (Chapter 6), Morana's Escher thread (Chapter 1 payoff).

---

## 12. `flowchart.md` plan

Text diagram first, Mermaid later.

```
Start -> Event 01 The Vision and the Briefing
      -> Event 02 Homecoming
      -> Event 03 Sofya and the Mists
      -> Event 04 The Summons
      -> Event 05 Heather House
      -> Event 06 The Alchemist's Confession
            branches: Vasili Met With Compassion | Vasili Met With Hostility (rejoin at 07)
      -> HUB (any order, no clock)
            Event 07 Mordentshire Investigation  (marks Diary Recovered, Rod Recovered, Mausoleum Located)
            Event 08 The House on Gryphon Hill    (marks Missing Page Found, Penelope Freed, Lady Godefroy Appeased)
      -> Event 09 The Gathering  (requires Missing Page Found; marks Ring Secured, Fisher Saved, Byron Read the Page, and Rod Recovered if not already marked)
      -> Event 10 The Serpent's Triumph  (triggers on first exit from Heather House after Ring Secured)
      -> Event 11 The Weathermay Mausoleum  (Godefroy Turned or fights; Batteries Destroyed; Virginia Freed)
      -> Event 12 The Soul-Echo  (fixed ending)
      -> Event 13 The Price of Redemption  (Level Up)
      -> Chapter 6
```

Notes: Events 7 and 8 can interleave with each other and with Event 9's prerequisites. Event 9 cannot start without the Missing Page. The Rod is the only item the finale needs, and it is always in hand by the end of Event 9 (Vasili collects it from d'Honaire at the Gathering if Event 7 did not).

---

## 13. Open items

Recommendations stand unless you rule otherwise. Items marked [C#] came from the research ledger's conflicts list. Items not settled by A1 to A6 are listed here.

| # | Item | What the files say | Recommendation |
|---|---|---|---|
| 1 | Rod of Rastinon vs the General Hunt [C10] | The facts sheet says rod-piece rules do not carry over | Keep the Rod. It is Vasili's key, not a Rod of Seven Parts piece. State it in design notes |
| 2 | Barovia "adjacent" to Mordent [C7] | The Domains page says each domain is isolated; only Vistani and Mist Walkers cross freely | Drop "adjacent". The Mists connect. Sofya's Vistani pact carries the party |
| 3 | How the party leaves Mordent | The place page says the Mists hold anyone they take unless the Dark Powers allow | The Dark Powers allow it once the Apparatus is destroyed (proposed) |
| 4 | Sofya "briefly a Wild Card" [C8] | The Academy page says five heroes | Sofya traveled with the Wild Cards as a guide, not as a sixth member |
| 5 | Link "strongest" flash [C9] | The Link has no ranking; the facts sheet adds no rules | All four feel the beat (L4) |
| 6 | Facts sheet tense for Azalin [C3] | Line 116 says "Strahd's halves and Azalin are prisoners in his domain", line 117 says Azalin is out of Mordent. DM 08 says both halves of Azalin escaped and Strahd did not | Split line 116: "Strahd's halves are prisoners in his domain. Azalin's halves were too, and both escaped." Strahd's tense does not change |
| 7 | "Two generals have fallen" [C5] | The bible calls the Creature the fourth general; the facts sheet bars numbering | Alustriel says "another general has fallen" |
| 8 | Rod after the overload | The draft lists the Rod as kept | Destroyed with the machine |
| 9 | Optional rescue of Vasili | Your plan says he sacrifices himself | Drop it (section 9) |
| 10 | Mordentshire-on-the-Sea [C11] | The place page says "Mordentshire" | Use "Mordentshire" |
| 11 | Heather House laboratory [C11] | The place page says the manor has a laboratory; the draft has none | Keep a small one (h06) with corroborating notes |
| 12 | Tasha's "our scrying has revealed" (briefing) | The facts sheet bars saying the Wizards Three research each general | The vision supplies "Soul Harvester" and the briefing covers only Domains of Dread; transpossession is explained by Vasili |
| 13 | Byron's view of Vasili | The draft says "a good man"; the place page says deeply suspicious | Byron says he likes him and does not trust him |
| 14 | Virginia at Byron's side while also taken (Event 10) | The draft contradicts itself | A servant tends Byron; Virginia is gone |
| 15 | Objective list vs Vasili's memory (Event 9) | Part Two names the holders up front; Part Three has Vasili unlock them | The Ring's holder is unlocked in Event 9. The Rod is findable earlier through d'Honaire's notes |
| 16 | Godefroy: haunt or Darklord himself | The place page makes him Mordent's Darklord; your plan says "haunt" | He is the Darklord, present in the House as a haunt. A Darklord cannot leave his domain, so he never appears outside Mordent |
| 17 | Daelilah's debt in Chapter 5 | DM 18: keep the stranger unnamed until Chapter 9 | No echo in Chapter 5 |
| 18 | Kas's tell outcome | No file | No outcome; revisit in Chapter 9 |
| 19 | Favor of House Weathermay | The draft lists it as treasure | Drop |
| 20 | Soul Searcher (module) | Not in the draft | Leave out |
| 21 | Four secrets vs the Chapter 11 pool | DM 14 | Confirm four, or cut S3 |
| 22 | Sofya's memory of Escher; the Creature's remark to Morana; Vasili's apology | Facts: Escher was Strahd's consort and cupbearer | Keep as optional invented beats; strike if unwanted |
| 23 | What the Creature holds over Godefroy | No file | Invented: the Creature keeps Lady Godefroy and Penelope bound in the House, as section 1 (backstory 6) and A3 say, and tells Godefroy that finishing his work will release them. Freeing Penelope and appeasing Lady Godefroy breaks that hold |
| 24 | Whose voice speaks in the vision | None | Leave unnamed |
| 25 | Wild Cards' ancestry and pronouns; which parent calls out in the courtyard | The draft gives some; no file does | Fill from your profiles; recommend Amanya calls out |
| 26 | Inspirations in the profiles file vs the draft [C11] | They differ (Xavier, Van Helsing, Moiraine vs Professor X, Mina Harker) | Use the draft's lines when profiles are written |
| 27 | Who ordered Elwin's ironwork | The draft says "Lord Weathermay", yet Byron is not the Creature's ally | Invented: the order carried Byron's seal and came by a Converted servant. Byron denies it |
| 28 | The Mummy Lord's backstory (draft: "a former rival of Azalin's") | Azalin is absent from Mordent | He is one of Godefroy's old prisoners in the cells Godefroy built |
| 29 | Reward and loot figures [C11] | The draft says 5,000 gp; no campaign file mentions a Mordent reward | Keep the draft's figures; they conflict with nothing |
| 30 | Diary dates | Your draft's diary uses Barovian years 736 (the defeat entry) and 756 (the split entry), a 20-year gap. The facts sheet says Strahd fell 26 years ago (1491 to 1517 DR) and the split was about a year ago. No file maps Barovian years to the DR calendar | Use relative dates in the diary. The entries become "the year Strahd fell" and "about a year ago". Keep A1 as it stands. If you want year numbers, supply the mapping |
| 31 | Penelope's sex | Your draft makes Penelope a girl (a child ghost, "her", "she"). This plan's earlier "wife and son" was an error | Corrected to "wife and daughter Penelope" in A3. No other change |
| 32 | The Ring check and theft route (departure from the draft) | Your draft gates the Ring behind a Persuasion or Intimidation check (advantage with the page), with a fallback of Virginia's intercession or stealing it from the safe | This plan replaces it with a no-check handover on presenting the Missing Page, and the Ring is never stolen. Recommend keeping the replacement: the draft's own failure path ends in Virginia's guaranteed success, so the check changes nothing, and a heist scene would add a safe, a lock and no new outcome |
| 33 | Arcane batteries (departure from the draft) | Your draft: destroying three or more batteries weakens the Apparatus's shield in Phase Two, and destroying any in Phase One gives the Soul-Echo disadvantage on its contested checks. This plan: any one destroyed battery marks Batteries Destroyed, the shield falls only to the overload, and the advantage goes to the Rod-bearer | Recommend restoring your wording: three or more destroyed weaken the shield in Phase Two, and any destroyed gives the Soul-Echo disadvantage on its contested checks. Keep Godefroy Turned giving the Rod-bearer advantage (proposed). If you prefer the simplification, the advantage goes to the Rod-bearer instead and the shield is unchanged. Event 12 states both |
| 34 | Dropped draft mechanics needing a ruling (departure from the draft) | Your draft has (a) a Medicine check or healing to stabilize Byron before he talks, (b) a "more than an hour" clock after which Vasili is already in the Apparatus, and (c) "Adjusting Difficulty": reduce the Rod successes to two if the party struggles, and a push effect on the Rod-bearer if they breeze. This plan replaces (a) with a fixed result (section 9: Byron tells everything regardless of any check), drops (b), and drops both parts of (c) | Recommend keeping (a) and (b) dropped, since a failed check would hold back information the party needs and the clock punishes preparing. For (c), drop the reduction, because it depends on a DM judgment of how the party is doing. The push may return as an ordered effect: the Soul-Echo uses it once after the Rod-bearer's second success (proposed). Your ruling decides |
