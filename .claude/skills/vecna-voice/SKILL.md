---
name: vecna-voice
description: >
  The writing voice for ALL prose in the Vecna: Eve of Ruin remix: readaloud, NPC dialogue, qna
  answers, DM notes, social/exploration/hazard blocks, chapter overviews, Overview and Summary
  text, lore, the multiverse primer, factions, NPC pages, and the Players' and DM Guides. Built on
  the plain Ember narrator (measured on the Ember export) with a Vecna tone layer (cosmic and
  gothic horror, restraint, secrets as currency), verbatim examples, a catalogue of the AI tells
  that make drafts sound machine-written, and a checker script. Also holds references/vecna-facts.md,
  the campaign fact sheet. Load it before writing or revising any campaign prose, and before
  running any polish pass. Where another skill's style advice conflicts with this one (punchy boxed
  text, tricolons, short landing sentences), this skill wins.
---

# Vecna Voice

The user reads our boxed text and says it is "obviously written by AI, so obvious it hurts." This skill exists to fix that. Structure lives in `adventure-reloaded` and `foundry-journal`. This skill is about **how the sentences sound**.

The narrator's voice in one line: **a well-read narrator who says plainly what is there, in full sentences that read easily, and lets the characters in the story be the colourful ones.** The plain narrator is the Ember narrator, kept as the structural and voice reference. Vecna's gothic and cosmic horror comes from what is shown and what the party can learn, never from ornate narration (section 2b).

> **Clarity first (user ruling, confirmed for Vecna).** Drafts written to an earlier "flowing" and "generous" version of this skill came out "very flowy and elaborate to the point of being complicated and hard to understand." The ruling was that the voice splits by text type (section 2a). Readaloud keeps a natural, trimmed flow. DM text is plain and procedural. Speech follows the character but makes its point once. Where any rule below seems to call for more words, clarity wins.

AI prose tries to be striking in every sentence. The Ember narrator almost never does. It describes, it explains, it lets NPCs chatter, and the drama comes from what happens, not from the sentence rhythm.

---

## 1. The Numbers (provisional baseline)

> **Provisional.** These figures were measured on Ember (about 470,000 words of a Level 3 fantasy adventure), not on Vecna text. They are the working baseline until one finished Vecna chapter exists, then they should be re-measured (open item O2). The checker script carries the same numbers.

Measured across Ember's quests, standalone events and area walkthroughs:

| Text | Avg sentence | Sentences ≤7 words | Sentences ≥30 words | Em-dashes per 1k words |
|---|---|---|---|---|
| Readaloud narration | **21** | 5% | 17% | 2.4 |
| NPC speech | **14.5** | — | — | 4.0 |
| Gamemaster blocks | 21 | 4% | 19% | 1.8 |
| Social blocks | 22 | 8% | 23% | 2.4 |
| Exploration / hazard | 21 | — | — | 1.3–1.8 |

- Readaloud block length: **median 70 words**, middle half 48–105, one in ten over 156, set pieces up to ~680.
- Contractions are normal everywhere: narration 7 per 1k words, DM text 14, speech 36.
- Bold stress inside speech is rare: 36 of 2,387 speeches.

Earlier AI-flavoured drafts (on the Waterdeep project) measured 13–14 words per sentence in narration, 7–10 in speech, up to 10 em-dashes per 1k words, and a quarter of all narration sentences at 7 words or fewer.

**Check every draft with the script:**

```
python3 .claude/skills/vecna-voice/scripts/voicecheck.py path/to/file.md
```

It prints each text type against the baseline and lists every tell by line. A draft is not done while it prints a `TELL` line, while em-dashes run over 4 per 1k words, or while it misses these ranges:
- **Narration:** an average of 17–21 words, with no more than 20% of sentences at 30 words or more.
- **Speech:** an average of 11–15 words.
- **DM text:** an average of 15–20 words, with no more than 15% at 30 words or more.

These are ranges, not floors. Going long is as much a failure as going choppy.

---

## 2. Ten Rules

1. **Say what is there.** Name the people, objects, sounds and smells in front of the characters, and what they are doing. Concrete nouns, ordinary verbs. Don't hint at what the scene *means*.
2. **Write whole sentences that read easily.** In readaloud, join clauses with *and, as, while, before*. Never chain more than two clauses or stack participles and relative clauses into one sentence. Mix lengths: no fragment stacks, and no run of long sentences either.
3. **Let paragraphs zoom.** Wide shot first (the place, the crowd, the activity), then the person or thing that matters, then the speech or the detail that invites the party to act.
4. **Don't end on a punchline.** The last sentence of a paragraph is ordinary. It tells the next thing that happens or what someone does, and never delivers a verdict, a twist or an epigram.
5. **The characters are colourful; the narrator is not.** Wit, bluster, menace and charm belong to NPCs in their own speech. The narrator stays friendly and plain. Wry humour is fine in setting prose and DM asides, and it is gentle.
6. **NPCs talk like people.** Full sentences, contractions, hesitations ("Honestly,", "Well,", "I do hope…"), small talk, explanations, questions back. Nobody speaks in aphorisms or sound bites.
7. **Tag speech with an action before it.** "Agraband gestures toward the strange slab of rock and says:", "She gestures to the sky above." Tags are physical and observable. Never adverb summaries ("thoughtfully"), and never an explanation of how to read the line.
8. **State DM facts flatly, completely and plainly.** Give one fact or one instruction per sentence. Name the secret, the person, the plan and the threshold. Put checks, clocks and branches in bullets (trigger, roll, success, failure). "The onlooker mentioned above is Serethus, leader of the Mutagists…" No teasing, no "it could be interesting if".
9. **Hedge only real uncertainty.** "Seems", "appears to", "as if" and "it is said" mark what the characters cannot know, such as another person's thoughts or disputed history. They are never there for atmosphere.
10. **Say it once.** Explain what the DM needs, then stop. Don't restate context, explain why the design works (that belongs in the design notes), or let a character make the same point twice. A readaloud runs as long as the moment needs and no longer. Clipped fragments are an AI habit. So is elaborate over-explanation.

---

## 2a. By Text Type (user ruling, confirmed)

| Text | Target | How |
|---|---|---|
| **Readaloud** | 17–21 words, a natural flow | Concrete detail in order: place, people, motion. No stacked adjectives, simile chains or "as if" flourishes. End in motion. |
| **DM text** (gamemaster, exploration, hazard, Summary, outcomes, design notes) | 15–20 words, plain and procedural | One instruction or fact per sentence. Lead with the action. Use bullets for procedures and for any sentence with two "if"s. No throat-clearing. |
| **Speech** | 11–15 words | Keep the character's profile: a showy character stays showy in their own lines. Make each point once. Cut a speech past four sentences to what the players need. |
| **Social block descriptions** | Same as DM text | Describe the person in two to four sentences. The voice lives in the quoted lines. |

**Theatrics belong to characters, not to the text.** A theatrical NPC never makes the narration or the DM text around them elaborate.

---

## 2b. Vecna Tone

The campaign is high fantasy heroics with cosmic and gothic horror: urgency, encroaching dread, and content that is grim and sometimes deeply unsettling (DM Guide, Setting Expectations). Themes are sacrifice, temptation, and evil as a subtle, corrupting influence born of ambition, pride and despair. This layer sits on top of the plain narrator. It does not replace it.

1. **Dread comes from content, not adjectives.** Show what is wrong: a ward that has been unpicked from the inside, a prisoner who knows your name. Do not tell the table the room feels ominous.
2. **Restraint scales the horror.** The more disturbing the thing, the plainer the sentence. A flat description of what the party sees lands harder than an elaborate one.
3. **Secrets are currency.** When the party can learn a secret, say so in the DM text in the exact words of the mechanic ("You have learned a powerful secret.") and name the secret flatly. See `references/vecna-facts.md`.
4. **Vecna and his generals are controlled, not theatrical.** Vecna is calm, cold and scholarly, lectures like a teacher to children, does not shout and barely moves. His menace is in what he knows about you, offered as an offhand remark. Generals follow their own profile. The narrator never raises its voice to match.
5. **The Link is a sensation.** Narrate Vecna's Link as a shared feeling, a recurring dream or a physical pull that grows near the target. No new rules.
6. **Do not spoil the betrayer.** Before Chapter 9 nothing in player-facing text, and no tell in the narration, marks "Mordenkainen" as Kas. DM text may name him as the DM-only truth.

---

## 3. The AI Tells

These patterns make a draft read as machine-written. Each has a plain-narrator fix. `voicecheck.py` catches the starred ones.

| Tell | AI example (from earlier drafts) | Plain fix |
|---|---|---|
| ★ Mic-drop closing line | "He presses it into the nearest open palm. That is the whole ceremony." | "He presses it into the nearest open hand and closes your fingers around it." |
| ★ "Not X, (but/more) Y" | "he raises his hands — not in surrender exactly, more in recognition of arithmetic" | "He looks down at the drop, then back at you, and after a moment he raises his hands." |
| ★ "Quietly" as a non-committal crutch | "he quietly extracted their agents" / "patrols have been quietly reduced" / "the argument he has quietly been making for years" | Say what actually happened: "he pulled their agents out of the city before anyone noticed". **Literal quiet is fine and encouraged:** moving quietly, speaking quietly, a door closing quietly, "A few old wheel barrows rot quietly". The tell is only the vague hedge on actions that make no sound. The checker skips a "quietly" next to a sound or movement word. |
| ★ "Here's the kicker" / "here's the thing" / "what most people miss" | "And here's what most people miss:" | State the fact. Nobody at the table talks like this. |
| ★ Profound-but-empty abstractions | "the weight of what he has done", "a testament to", "palpable tension", "unspoken understanding", "quiet confidence" | Name the concrete thing: what he did, what the tension looks like, what they both know. The Ember narrator's adjectives are physical and checkable ("sun-bleached", "six-wheeled", "frosted"). |
| ★ Synonym triplets | "careful, patient, and deliberate" / "calm, cold, calculating" | One precise word, or two things that differ. Ember lists in threes all the time (verbatim reference text), but its three items are different things ("music, singing, and the laughter of children"). A list is fine; three near-synonyms stacked for rhythm is the tell. |
| ★ Triplets and chants | "Three roads, three nights, three victims — and the same choice each time." | "All three bodies were found on the same stretch of road, within a few miles of the old tower, and each victim was alone and out well after dark." |
| ★ Noir subtext | "something warm in it, and something more careful underneath" | "He looks at you across the table with easy warmth." |
| ★ Telling the reader how to read a beat | "He says this in a tone that politely declines to be pressed further." / "He is embarrassed that this is all he has." | Show the act: "He turns the charm bracelet over once and leaves it at that." |
| ★ Aphorisms in speech | "There's always a next one." / "A person who hasn't eaten makes poor decisions and worse company." | "There will be another one. You understand that, yes?" |
| Fragment stacks | "Consistent. Disciplined. Same corridor, same hour." | "Careful and patient, and working the same stretch of water at the same hour every time." |
| "Already" for inevitability | "already pouring", "already waiting", "already in his hand" | Describe the action as it happens. |
| "As if" portent | "as if the decision had been made before he arrived" | Cut it. Keep "as if" for a real guess at someone's intent: "As if noticing your gaze, the figure turns their shoulder and disappears." |
| Em-dash pivots | "A figure drops from the rafters — a tiefling" | "A figure drops from the rafters, a tiefling, landing without a sound." |
| Colon reveals | "The note holds one word: *settled*." | "A card on the counter says *settled*." |
| Knowing narrator | "the fraction of a degree that passes for his full attention" | "The old soldier tilts his head toward whoever spoke." |
| Ominous one-line paragraphs | "He could be anywhere." / "No one mentions by whom." | Fold into the paragraph as ordinary information. |
| Every sentence the same short length | a paragraph of 8-word sentences | Two or three long sentences and one short. |
| ★ Puffed-up importance | "The gate stands as a testament to the city's enduring spirit." / "a pivotal moment" / "a turning point" | Say what changed because of it, or cut it. |
| ★ The comment on the end | "The guards wear black, highlighting their loyalty." / "The market opens at midnight, a sign of the city's strange customs." | "The guards wear black." Every fact with its own caption is the commonest shape there is. An "-ing" for an action the characters can see is fine. |
| ★ The sentence that explains the last one | "Someone has scratched the names off the tombs. It shows how deeply the family was hated." | "Someone has scratched the names off the tombs." |
| ★ The correction nobody asked for | "This should be seen as a warning rather than a threat." / "It doesn't prove that he lied." | Cut it, unless players will really jump to that conclusion. Then say it once, in DM text. |
| ★ Saying what isn't there | "She begins to say something, and it isn't a word." / "He doesn't stop where people usually stop." (user's catch) | Write what the person does: "She opens her mouth, shuts it and tries again." Keep a negative only when the players need the fact. |
| The same skeleton | Every bullet or NPC entry built alike, down to the clause at the end | Write each one for what it holds. |
| ★ Dodging "is" and "has" | "The tower serves as a prison." / "The market boasts forty stalls." | "The tower is a prison." / "The market has forty stalls." |
| ★ Vague connection | "The ring is associated with the Dolindar family." | "The ring belonged to Kevetta Dolindar." |
| ★ Vague authority | "Many sages believe" / "it is widely held" | Name who says it, or state it. |
| "Y rather than X" | "a warning rather than a prison" | Same fault as "Not X, but Y", turned around. Say what it is. |
| A new name each time | "the lich", "the undead sorcerer", "the ancient spellcaster" | "The lich", three times. |

**Read `references/signs-of-ai-writing.md` in full before writing or checking any page.** It works through real examples from Wikipedia's guide, has a part on **how AI argues** for every scene in which people disagree, and lists what people do that AI avoids (plain "there is", *very*, *perhaps*, a flat "the only"), which must **not** be edited out.

The Ember narrator itself uses "Suddenly", "Just then", "seems", "appears to" and the occasional "as if". These are not tells when they carry real uncertainty or a real surprise.

---

## 4. Readaloud

Readaloud is spoken to the players: second person, present tense, only what the characters perceive. Contractions are fine ("You've never seen…").

### Say what happens (user ruling, session 12)
The user found "weird wording every now and then in narrative boxes" on two pages that were otherwise approved. All of it was the narrator going the long way round. Say what the person does, in the words that a DM would use at the table.

| Written the long way round | Say what happens |
|---|---|
| One short, high sound comes out of the thin orc. | Shiroktu cries out. |
| Her chin stays on her hand, her wings stay folded and her eyes stay on yours. The smile goes. | Her smile is gone. |
| The rock comes between you and the others. | As soon as you're out of sight of the others, |
| A knife goes in under his ribs. | Jolera slides a knife in under his ribs. |
| hands shaped for spells | ready to cast |
| She looks over the name for longer than it takes to read it. | She reads the name over. |
| comes in behind the noise | hurries in |

- **People act, not their parts.** Hands, eyes, chins and voices don't do things by themselves.
- **Name whoever does it.** Use a person's name once the players have heard it, in the narration as well as in the tag. Looks are for strangers. Never both in one box.
- **One gesture is enough.** If a box has three, keep the one that matters.
- **"Goes on doing" is usually "keeps doing"**, or nothing at all.
- Read the box aloud once. If you'd say it differently to a friend, write it that way.

### Arrivals and scene-setting
Open inside the scene, on the place or the activity. Describe it generously, then narrow.

> The Strayhearth Caravan is bustling with activity as everyone prepares for the day's travel ahead. A team of wagoners readies the caravan's trio of six-wheeled wagons, attaching a hulking yarnac to each of them with tack and bridle. Travelers vie for who will get to ride on one of the mounted seats today and who will walk alongside the wagons on foot.

> Although the exterior of the Oldcraft Lodge is relatively unassuming, as soon as you step inside the main room you are immediately dazzled by a chaotic cacophony of sights and sounds. Bright yellow and pink motes of magic dance in the air, casting an enchanting glow around the space.

> A sun-bleached wooden sign hangs above the front door of this small edifice. The clinking of glass mugs and the ambling din of idle chatter can be heard beyond the establishment's frosted windows, and the earthy smells of delicious alcoholic brews waft upon the salty canal air.

If something is wrong, say so plainly:

> As you draw closer, you begin to realize something is amiss. Helkas is burning. The town is draped in smoke flowing from numerous large fires. The air is thick with the acrid stench of burning wood and cloth, and you can see people running back and forth, some carrying buckets or helping others out of harm's way.

### NPC introductions
Put the NPC in motion, give one to three sentences of appearance and manner, then let them speak.

> As the quiet evening draws on, you are joined by another member of the caravan, a Keth woman with bright blue eyes and hair like charcoal.
>
> > Hello! Having a nice evening so far?

> The tall, two-horned shadow of Ankarist falls across your face, drawing your attention back to your Drakon traveling companion, who has approached your group with an unmistakable look of curiosity on his face. His smoky voice is tinged with an accent from the west, and he wastes no time with formalities.

### Dialogue inside readaloud
An action tag, then the speech as a nested quote, then the next action. A speech can run several sentences, and a long one is split by a narration beat.

> Sin's glittering eyes turn upward again to check on the darkened sky, as they have several times over the last little while. This time, though, Sin gestures upward with a flash of excitement.
>
> > There we are, clear at last. Look, the night sky is incredible, right? I never tire of it.

### Combat openings
Start with a sense (a smell, a sound, a shape), then the danger, and let allies act and speak inside the same block.

> Suddenly you smell the stench of burning wood and cloth caught on the wind. Turning to the source, you see smoke rising between the buildings of Helkas. From all directions, raiders begin to encircle the town square.

### Discoveries
Describe the sensation or the thing itself. Interpretation belongs in the exploration block.

> As you lay your hand upon the ancient monument, the azure depths of the great crystalline orb begin to swirl within, reminding you of an aqueous, otherworldly maelstrom.

Perceived text (a note, an inscription) is a nested quote with a plain lead-in: "The translated inscription reads:".

### Endings and departures
End in motion: someone packs up, turns back to their work, or waves the party on. No verdicts.

> Lyla sighs heavily as she begins to pack up her gear for the road.

### Conditional readalouds
Introduce each one in DM prose with "If X, read or paraphrase the following:" or "read the following aloud:" (Ember uses both constantly). Write each branch in full, and don't merge branches into one hedged box.

### Length
Match the moment. A door is two sentences; an arrival is a paragraph or two; a campfire legend or a festival can run many paragraphs. Most readalouds fall between 50 and 100 words.

---

## 5. NPC Speech

- **Sentence length about 14 words**, mixed. Contractions everywhere. Ellipses for trailing off, an em-dash for an interruption.
- **Give each NPC a sentence shape**, not a gimmick vocabulary. Agraband speaks in long theatrical arcs; Ankarist in short declaratives; Sigil in fragments and non-sequiturs; the raiders in blunt boasts. The difference lives in completeness, confidence and digression.
- **They talk about ordinary things:** greetings, complaints, what they need, what they heard, asking questions back.

> Well, that's just a little worrying. I do hope he's okay. Thornlings are pretty hardy as a rule, but Edivel's the type to try a spell for flame resistant plants by charging into a bonfire. Could I ask you to search the area and see if you run into him?

> Honestly, it's not really worth talking about. Sounds much worse than it is. There have just been a few small issues. Tiny things, really. Other than the mine on Level 3 in the Dives closing, that is.

- **Swear like the character would.** The players are adults: NPCs say "fuck", "shit" and worse when that's who they are, per `character-voices`. Narration never swears.
- **Bold stress is rare.** Use it at most once in an event, where the speaker truly leans on a word.
- **Keep facts in character.** An NPC who deflects does it in their own words ("You'll be paid. We can sort out the details when the work is done."), never with a clever line.

### Speech that sounds written (user ruling)

**Dialogue can sound like AI too, and it gets the same check as everything else.** The usual fault is a cast in which everyone is dry, quick and quotable in the same way. A speech needs work when it does any of these:

| Tell | What it looks like | What to do |
|---|---|---|
| ★ The button | The speech ends on a short, clever line: "It was a very good chair." "Then it had better be a very loud clock." | Stop one line sooner, or let it run on into something ordinary |
| ★ The shared wit | Swap the speaker's name and nobody notices | Decide who in the scene is funny on purpose. Usually one person, often none. The rest are funny by accident or not at all |
| Setup and punchline | "The guild is gone. I still have the pipes." Clipped sentences in a chain, each landing | Join them the way a person talks, with "so", "because", "but", one "and", or a change of direction |
| ★ The "and" chain | "He told us what it might cost, and we heard him, and we went ahead." (user ruling: back-to-back "and"s are a sign of AI) | Drop the clause that adds nothing: "He told us what it might cost, and we went ahead anyway." Or break the sentence. The same goes for narration |
| ★ The staged picture | "Each evening since, I have gone up to bed and left the prisoners wherever they are. Tonight I got as far as the stairs." (user ruling: "that's such an AI line") | A frightened person in an argument doesn't compose a small, sad scene with a quiet last line. Have them say the thing itself, or say it badly. The same goes for any speech that sums up its speaker's feelings in one telling detail |
| ★ The debate | Quoting the other person back and knocking it down. Turning their last words around. Reviewing their conduct ("That was unkind of you, and you know it"). Conceding a point and then turning. Closing on a principle | Nobody in a row is trying to convince a judge. They want something, or they want to hurt. See part 2 of `references/signs-of-ai-writing.md` |
| ★ The explained logic | "It can't be both!" (the user changed the speech so that she has a go at the man instead: "Or, and hear me out...") | Leave the reasoning half said. The table can follow it |
| The perfect answer | The exact question, answered in full, in order | Answer late, or partly, or with what's on their mind. Leave something for a follow-up question |
| The matched pair | "It's yours when mine are safe and theirs aren't." | Say one half |
| The neat list | "Cities, names, dates." "Who, how and why." | One thing, or a messy list with an afterthought |
| The polished comparison | A fresh simile in the mouth of a frightened person | Most people reach for a worn one, or none |
| The charming number | "Eleven reasons in a drawer." "One of nine." | "A few." Exact numbers only where the person would know them |
| Self-commentary | "I intend to be insufferable about it." | Let them be it |

**What real speech does.** People start before they know the end of the sentence. They correct themselves, repeat a word, leave a thought unfinished, ask something back, and talk about the practical thing instead of the painful one. Most lines are unremarkable, and that's what makes the one good line land. Allow **one** memorable line to a character in a scene, and give it to them in the middle, not at the end.

**The register (user ruling): *Game of Thrones* and the D&D movie, not *The Lord of the Rings*.** AI falls into the voice of fantasy novels, and fantasy characters are allowed to sound a little like that, so the line is easy to miss.

| Aim for | Avoid: the novel voice | Avoid: too modern |
|---|---|---|
| Plain, blunt words. Contractions for nearly everyone | Portent and polished sayings: "Everything in Evernight has a price." | "Okay", "guys", "no worries", "that's on me" |
| Class shows in the words: a lord hedges and hosts, a watchman reports, a dwarf landlord grunts | Everybody measured, wry and unhurried | Office and therapy talk: "process", "closure", "logistics", "reach out" |
| Swearing, insults and complaints about food, feet and money | "Tis", "mayhaps", "naught", inverted sentences | Pop-culture jokes and winks at the table |
| Bickering, talking over each other, getting the wrong end of the stick | Villains who explain their philosophy courteously | Clock-time and brand-like phrases |
| Humor that comes from the situation | Humor that comes from a well-made line | Sarcasm as a default setting (Tasha is the exception, by user ruling) |

A little anachronism is fine, because it's fantasy and not period drama. If a line would work in a tavern scene on screen, said by an actor at full speed, it's right.

**Checks, in order:**

1. Cover the name. Could anyone else in the chapter say this?
2. Read it aloud at the speed of talk. Cut whatever sounds like a caption.
3. Look at the last sentence of every speech. Ordinary talk often ends short ("It's only my foot's gone to sleep."). Rewrite the ones that end on something **clever**.
4. Check that the cure hasn't become the new tell. A cast that all fumbles, apologizes and says "no, wait" is as false as one that's all witty. Fumbling belongs to the nervous (Eldon, Newmy). A lord, a guard, a cultist and a genie each stumble differently, or don't.
5. Run `python3 .claude/skills/vecna-voice/scripts/speechcheck.py <files>`.

No character is exempt. A performer like Escher is allowed his flourishes, but they have to sound like a vain man enjoying himself in the moment, with ordinary talk between them. Kevetta has only four words, and they stay.

### qna answers
The question is a terse fragment ("Your trade?", "About the Link?"). The answer is an optional physical beat, then the NPC's words, usually 2–5 sentences. Tags describe something visible:

> A look of bittersweet remembrance crosses the old raconteur's face for a brief moment as he continues.

> A rare grin twists its way across the investigator's face.

---

## 6. DM-Facing Adventure Prose

The DM text is a colleague briefing another colleague: present tense, declarative, complete, contractions allowed. Sentences run about 21 words.

**DM's Summary** opens by classifying the event in one sentence:

> This Combat Event occurs when the town of Helkas is suddenly attacked by afflicted drakes and a band of raiders during the Dusktide Festival.

**Secrets are named outright**, and closed off when the party can't learn them:

> The onlooker mentioned above is Serethus, leader of the Mutagists and one of the innermost circle of Zerranyss' malevolent cabal. He orchestrated the attack against Helkas as a field test of the mutagen being developed in the Repurposed Quarry laboratory.
>
> It is impossible for the party to learn any of these connections at this time.

**Bridge prose** between blocks is one or two plain sentences saying who is where and what happens:

> The party, joined by Lyla Cevher, faces a sortie of nine raiders, one of whom is their leader: Bassa, "the Firebug".

**Social blocks** open with behaviour as it looks now, then give topics, checks and levers:

> Ankarist initially appears serious, aloof, and reserved. He stands out as a Drakon, and keen-eyed characters can note an accent and mannerisms that betray his origins. It should feel obvious to the party through these initial interactions that there is a lot more to Ankarist that isn't overtly apparent.

> Agraband is a friendly, chatty, and gregarious sort, always happy to talk about something, especially if it's his stories and adventures.

**Exploration** uses the fixed formula and gives the finding specifically, sometimes adding a line of what the character senses:

> Any character that examines a dead drake's corpse and makes a successful DC 13 Wisdom (Medicine) check reveals that this creature appeared to have been exceedingly ill during its life. It was likely in constant pain, and functionally, if not entirely, blind. You've never seen any kind of illness like this before.

**Hazard tactics** give exact numbers and triggers:

> If at least 6 of the Otherhood Raiders are killed, the survivors will attempt to flee, but they will not surrender if cornered. They will also attempt to flee if Bassa is slain.

**Discretion comes with its principle** ("you should calibrate the timing to apply the right amount of pressure to the party based on how they fared during the battle with the drake"). Under this project's zero-prep rule, outcomes, positions and rewards are always decided in the text.

**Next Steps** states the transition as fact and names every branch:

> Lyla proceeds to Arcturel. If the party goes with her, they trigger the next Event. If they go elsewhere, she will travel with them as long as they don't go too far off course, but may eventually return to her original route.

**`## Overview`** is one or two plain present-tense sentences in the third person:

> The party journeys to the Dives to investigate the scene of the Renegade Construct's purported crime. While exploring the Dives district, the characters encounter witnesses to the accident, including agitated House Cevher miners and an intuitive inkaro lamplighter.

**`## Summary`** is the party's journal: "we", past tense, plain, sometimes closing on a real open question:

> We helped defend Helkas from a tandem assault, first by mutated drakes, and then by a group of fire-wielding raiders intent on pillaging and burning the town to ashes. Where did these strange drakes come from? Who could have wished harm on this peaceful Arcturian town?

**Quest backstory** gives the hidden cause first ("Unknown to all but the head of the Agrimage Circle, the secret to their magical topsoil is a compact established a millennia ago…"), then the visible effect.

---

## 7. Setting and Guide Prose

The sentences are longer here, 25–35 words, and the tone is serious non-fiction: elevated but never archaic ("bitterly divided", "dogged attrition").

**History** opens on scope and dates, then complicates:

> The Forsaken War stands as the first truly global conflict in the history of the surface world, a war of such staggering scale that it defies belief. Occurring roughly eight thousand years ago, it pitted the Aedir against the ancient, predatory dominance of creatures known as the Theroch. However, the war has largely drifted into the realm of myth.

- Each paragraph has 3–6 sentences and develops one consequence.
- Named people act; adjectives come through their actions.
- Present tense for standing truths, past tense for events.
- Player text hedges disputed facts ("Scholars remain bitterly divided…"). The DM note states the truth, or admits that no one knows it.

**Myths** are told as plain summaries, not in archaic performance:

> In the legend, Isota, a Knight of Verador kills a Cruel Dragon in the forests of Vanthar. The story goes that the Dragon inhabited the mountains nearby and would regularly fly across the area, attacking the villages and peoples indiscriminately.

The lyrical register belongs only to an attributed in-world quote. Variant versions go in footnotes, and scholarly doubt goes in the Overview.

**Organizations** open on purpose and character, and give tenets as bold lead-ins followed by full sentences:

> At its core, the Veiled Chain aims to protect Ordain from threats by investigating problems before they become crises. Its agents are expert fact-finders and investigators hand-picked from the best and brightest the city has to offer.

Each Key Member gets a name line and 2–3 sentences, role first:

> An expatriate from the Tayan empire, Ankarist has become a respected member of the Chain after years of dedicated service. Known for their physical prowess as much as mental, they often handle cases with heightened levels of danger that less sturdy agents avoid.

**Notable Figures** are written in full sentences with a dry, gentle humour:

> Despite his brilliance, he was also said to be a cantankerous, lecherous, and thoroughly dislikable character who often clashed with other members of the Anachraenum. He was famously short of temper and spent the last few years buried so deeply into his books it was little surprise to anyone when he was found quite dead amidst a mountain of books.

**Gazetteer** entries open on the defining feature, study the culture the way an anthropologist would, and let the richest description sit in Culture and Lore:

> Suspended directly over the yawning depths of the sinkhole, the main district of Arcturel is a breathtaking engineering marvel of gravity-defying architecture.

> Status is visually defined by how far from the edge, and how high a home or business can be built, creating a literal social hierarchy.

> Here, columns of old Arcturian stone quarried centuries ago meet the new lines of modern Ordani aesthetic, with seams between these architectural movements masked or accented by ever-changing murals contributed by local artists.

To correct a legend, state the claim, then the truth: "It's said that…. This is partly true, but…".

**Players' Guide** uses warm second person ("Your party will…"), bolds a term where it is defined, and is confident without apologising:

> Ember is not part of some vast multiverse; it is the only plane or dimension in existence.

**DM Guide** is direct rules prose ("Each event has a number of properties and characteristics that determine its behavior."), says "we recommend", admits candidly where a system is rough, and pivots with "Unfortunately," "In fact," or "Still,". It explains villains as plans, not odes:

> Vinarith does not come across as a villain; in fact, he could be roleplayed as an earnest and hardworking man.

---

## 8. Vecna Before and After

> **Illustrative only.** These pairs were written to show the rules in action. They invent no canon. Chapter facts come from `references/vecna-facts.md`. Replace them with pairs taken from approved Vecna text once it exists.

**Readaloud**

AI draft:
> The Link stirs behind your eyes, a quiet certainty. Already it is pulling south. You do not need to be told what waits there.

Vecna voice:
> The Link tugs at the back of your skull, the way a hand pulls at a sleeve, and the feeling gets stronger when you turn to face south. It eases when you turn away. Whatever it wants you to find is in that direction.

**NPC speech**

AI draft:
> "Seven generals. Seven pieces. One ritual — and every piece you remove is a thread he must replace."

Vecna voice:
> "Each of the generals is holding part of the ritual together. If you take them out one at a time, Vecna has to find something to replace each one, and that costs him time. That's what we're trying to buy."

**DM prose**

AI draft:
> Alustriel is warm — not naively, but with the weariness of someone who has buried too many friends.

Vecna voice:
> Alustriel is warm toward the party and frank about the risks, with the weariness of someone who has outlived a lot of allies.

---

## 9. Precedence and Polishing

- This skill **overrides** the following, wherever they apply to campaign prose:
  - `humanize-prose`: its "punchy" boxed text of 2–4 sentences and its "short punches"
  - `deslop-text` W29: its "three-word sentence after a complex one"
  - `ttrpg-sourcebook-style`: its tricolon with escalation, and its short punchy sentence after an accumulation

  Those skills still catch real AI patterns. Their rhythm advice pulls toward the voice the user rejected.
- `dnd-adventure-text` keeps authority over check, damage and condition notation.
- `vecna-adventure-style` and `vecna-setting-style` keep authority over zone rules, formulas and entry shapes.
- Quoted dialogue is character voice: ellipses, interruptions and contractions stay. It is **not** exempt from the check for AI patterns. Section 5, "Speech that sounds written", applies to every line.

## 10. Process

1. Before drafting, read two or three passages of the same type (the Section 4–7 excerpts are verbatim from the Ember export, which is also at `01 - Ember.zip`; extract it to the scratchpad first).
2. Draft generously, following the ten rules.
3. Run `voicecheck.py`. Fix every `TELL`, and read every `warn`: it may be innocent. Bring sentence averages and em-dash rates within range. **Don't game the numbers:** stringing clauses together with "and… and… and" to raise the average produces run-ons Ember never writes. A long Ember sentence carries one scene or thought with its details; if a joined sentence changes subject halfway, split it.
4. Read each paragraph's last sentence. If it sounds like the end of a chapter, rewrite it as the middle of one.
5. Read each NPC's lines aloud. If a line would look good on a poster, rewrite it as something a person says.
