---
name: character-voices
description: >
  How named characters in the Vecna: Eve of Ruin remix speak: a voice profile per NPC (sound,
  sentence shape, word choice, how personality shows in speech, quirks, signature phrases, what they
  never say, sample lines). The framework and roster are in place; approved voices for Chapters 1 to 11 and the Sigil cast are in voices/.
  Further profiles are drafted chapter by chapter, with the user's approval. Load it whenever writing
  or revising NPC dialogue, qna answers, readaloud speech, or social blocks, and whenever a DM needs
  to perform a character at the table. Works with vecna-voice, which sets the narration around the
  speech.
---

# Character Voices

`vecna-voice` sets the narrator's voice: plain and easy to read. Colour belongs to the characters, and this skill holds that colour. Each NPC gets a profile that says how they sound, so that two characters never sound like the same person reading different lines.

> **Status:** approved voices exist for Chapters 1 to 11 and the Sigil cast; `voices/README.md` lists them. Only Sofya Kovachi (Chapter 5) and the Wild Cards have none yet. **Never improvise a voice profile or present one as canon.** To get a voice, draft a profile for one chapter's NPCs from their NPC profile, show it to the user, and save it only once approved.

## Where profiles will live

One doc per chapter in `voices/`, named `chNN-slug.md`, in the order of the roster below. `voices/README.md` records which docs exist.

## Roster

The full, current roster is in `.claude/skills/vecna-voice/references/vecna-facts.md` (speaking roles only; Eleos is a player character and the Wild Cards, Azalin and Camlash are not profiled). The table is a summary with notes. Chapters 1 to 11 and Sigil have approved voices, except Sofya Kovachi's (Chapter 5).

| Ch. | NPCs | Notes |
|---|---|---|
| 1 | Lord Dagult Neverember, Eldon Keyward, Indrina Lamsensettle, Sarcelle Malinosh, Umberto Noblin, Jerot Galgin, Shanzezim, Escher Belasco, Newmy | Draft sample lines exist for Escher, Newmy, Neverember, Sarcelle, Indrina and Shanzezim (canon, rule 9) |
| 2 | Alustriel, Tasha, Kas (as "Mordenkainen"), Malaina van Talstiv, Ker-arach, Gertrude, Ylellith, Maaltok, Sril Brayspoke | Kas needs a cover voice (rule 6). Ker-arach does not speak |
| 3 | Inda Malayuri, Figaro, Ilren, Cosmic Horror, Kycera Duskstride, Tivvum | The Cosmic Horror does not speak |
| 4 | Curator of Whispers, J'mon Sa Ord (Devo'ssa), Ayira Maydak, Jamil A'alithiya and eleven ball guests | Approved (session 9). The Curator matches its Echo in Chapter 11 |
| 5 | Sofya Kovachi, Byron Weathermay, Virginia Weathermay, Alchemist Strahd (Vasili von Holtz), Germain d'Honaire, Wilfred Godefroy, Creature Strahd | Approved (session 9), except Sofya, who waits for her profile. The two Strahds are two characters (rule 7). Neither ever lies or loses his composure |
| 6 | Lord Soth, Leedara, Caradoc, Lorry Wanwillow, Marantha | Approved (session 9). Soth speaks in one word or close to it, admits every crime and keeps his honor |
| 7 | Rerak, Laysa Matulin, Marian Xavere, Talo Yieria, Vogren Starcloak | |
| 8 | Windfall, Tiamat, Nykaia, the five pit masters, Oganath | |
| 9 | Kas (revealed), Velgar Vera | Kas speaks in his own voice after the reveal (rule 6) |
| 10 | Kas (gatekeeper), Vaeve, Naxa, Lord Malignus, Lyraelle | Vaeve and Naxa have quote lines in the reference |
| 11 | Vecna the Archlich, the real Mordenkainen, Dabus, Sphinx of Lore | Vecna's notes are in DM 09 (Roleplaying Vecna); the real Mordenkainen waits for a ruling |
| Sigil | Gazetteer and side-quest cast | Last batch, after the gazetteer is checked |

Names in the DM Guide's Character Flaws and Character Bonds tables (Valendar, Gazaia) have no lines and no profile.

When an NPC's page under `campaign/setting/npcs/` and their voice profile disagree on a fact, the page wins. Fix the profile. Before a page exists, the NPC profiles file wins.

## The template

Every profile uses this shape. Keep each field to one to three lines.

```markdown
### Name
*One sentence: the voice as a DM would perform it.*

- **Sound:** accent, pitch, pace, volume, and what the voice does when they relax.
- **Sentence shape:** how long, how complete, how they build a thought (clipped orders, rambling asides, questions answered with questions).
- **Word choice:** register, the vocabulary they reach for, oaths, what they call the party and other people.
- **Swearing:** *Frequency · Creativity · Length* (from the scales under Profanity), then how and when they swear, with an example. For **Pearls** and **Artisan**, include at least one example of the creative curse.
- **Personality in speech:** how their traits and emotions come out in the words; what changes when they're pleased, pressed, lying or afraid.
- **Quirks:** verbal tics, and the physical habit that goes with their speech (the tag line a readaloud uses before they talk).
- **Signature phrases:** two to four things they say often, in quotes.
- **Never:** what this character would not say or do in speech.
- **Sample lines:**
  - *Greeting:* "…"
  - *Business:* "…"
  - *Under pressure:* "…"
```

## Rules for writing and using voices

1. **Start from the profile.** The voice turns the NPC profile's Resonance, Emotions, Motivations, Inspirations, Persona and Morale into speech. The profiles file has no speech guidance and no sample lines, so every voice is new work. Never add a fact, a relationship or a secret that the profile doesn't have. For Vecna himself, also use the DM Guide's Roleplaying Vecna notes.
2. **Distinct on four axes.** No two characters in the same scene should match on all of these:
   - sentence length
   - register (street, trade, court, scholarly, military, pious)
   - tempo (rushed, measured, languid)
   - how directly they answer

   Read a line with the name removed. If it could belong to three other characters, the voice is not done.
3. **Signature phrases are habits, not slogans.** A signature phrase is something a person really says again and again: a greeting, an oath, a pet name, a filler, a way of closing a deal. It is never a poster-worthy aphorism. `vecna-voice` bans those, and a catchphrase that sounds like one is still an AI tell. Use a signature phrase at most once or twice per event, so it stays theirs and does not become a gag.
4. **Quirks are light.** A quirk shows up once in a speech, not in every sentence. Accents and dialects are suggested with word choice and rhythm, never with phonetic spelling. The one exception is a voice that the user has approved with it, such as Makubli Khee, who drops the ends off words.
5. **Personality comes through what they choose to say.** A greedy character steers toward money, a frightened one hedges and over-explains, and a proud one corrects small details. Adjectives in the tag line can't do this job; the words have to.
6. **Secrets stay secret.** A voice never leaks what the character hides. Kas posing as "Mordenkainen" needs a **cover voice**: until Chapter 9 nothing in it hints at Kas, and the profile notes what slips when the cover strains (decide that with the user when the profile is drafted). After Chapter 9 he speaks in his own voice. A character's secret goes in the DM text, not in their speech.
7. **Voices change when the character does.** Where a character has phases or states (the patrons before and after the Chapter 9 reveal, a general at the start of a fight and when pressed), the profile says how the voice changes. Creature Strahd and Alchemist Strahd are two characters and need two profiles.
8. **Speech still follows `vecna-voice`** for rhythm (speech averages about 14 words a sentence, with contractions, hesitations and ordinary talk), except where a profile deliberately goes against it. A terse soldier talks in short sentences; a pompous noble never contracts. Vecna himself is calm, cold and scholarly, lectures like a teacher to children, and does not shout. Those deliberate breaks are written into the profile.
9. **Voice lines are examples, never lines to use** (user ruling: "no line taken from voices verbatim. Those are examples, not the actual lines of speech. It's guidance."). Sample lines and "Fixed lines" show how a character talks. A habit, such as a pet name or an oath, can still turn up (rule 3). Write every line on a page new, from what the character wants and what was just said to them. Lines already on finished pages stay there and aren't reused. Check a page with `python3 -I scripts/writing/voice_lines.py <page>`.
10. **Take examples from outside the chapter.** An example line comes from an ordinary moment that never happens in the chapter (a leaking roof, a broken glass), so nobody is tempted to paste it in. Its details are not facts, and they never go into chapter content. If a scene must convey certain facts, list the facts and don't write the line.

## Profanity

**The players are all adults. Characters swear as much and as hard as they would in life.** *(User ruling, confirmed for this campaign: "Never be scared to actually use profanity. Say fuck, shit, pussy, cunt, whatever the character needs to say." Where a table has set a line or a veil at Session 0, that overrides this for that table.)*

- Swearing is character voice. A dock thug, a mercenary or a furious smith says "fuck" and "shit" without euphemism. Never soften it to "curses under his breath" or "a string of oaths", and never fall back on fantasy stand-ins ("by the gods' blasted…") when the character would actually swear.
- Each profile's **Swearing** field rates the character on three scales, then describes the habit.

  **Frequency:**

  | Rating | Meaning |
  |---|---|
  | **Never** | Doesn't swear. That's part of who they are. |
  | **Stingy** | Almost never, so when a curse comes it lands like a hammer and everyone notices. |
  | **Triggered** | Only on a specific subject or under specific pressure: their enemy, their craft, real fear. |
  | **Casual** | Swears the way ordinary people do, a few times in a conversation. |
  | **Punctuation** | Curses are part of the grammar, in nearly every sentence, and mean almost nothing on their own. |

  **Creativity:**

  | Rating | Meaning |
  |---|---|
  | **Plain** | The basics: fuck, shit, damn. No flourish. |
  | **Colourful** | Vivid insults and compound curses ("shit-brained", "fuck-knuckle"), crude but fluent. |
  | **Pearls** | Mostly plain, but now and then an inspired, specific gem that the table will quote for weeks. |
  | **Artisan** | Cursing as a craft: elaborate, inventive, often long and themed to their trade or background. |
  | **Euphemist** | Substitutes on purpose ("fiddlesticks", "blasted"). The substitution *is* the character. |

  **Length:**

  | Rating | Meaning |
  |---|---|
  | **Clipped** | One word, spat out: "Shit." / "Fuck." |
  | **Phrase** | A short burst or a single insult: "fucking amateurs", "you useless shit". |
  | **Rant** | A sentence or two of sustained swearing aimed at one target. |
  | **Tirade** | Scotsman level: a long chain of compound epithets, one after another, the longer the better ("you pox-ridden, gutter-born, goat-kissing, arse-faced, mule-brained…"). It's a performance, and the table should be laughing or wincing by the end. |
  | **n/a** | Doesn't swear. |

  A **Tirade** character gets at least one full example in their profile. Spend tirades on big moments: one per session at most, or the magic goes.

  A Stingy speaker's one curse and a Pearls speaker's gem are the lines players remember, so spend them on big moments. Punctuation swearers should be written consistently, or the voice goes flat.
- Each profile's **Swearing** field says how the character swears: never, mild, casual, filthy, or only when pushed past a limit. That makes a sudden curse from a careful speaker land.
- The narrator doesn't swear. The readaloud narration stays in `vecna-voice`'s plain voice, and the profanity lives inside the quotation marks.
- Profanity is not a tell, and `voicecheck.py` doesn't flag it.

## How to use a profile when writing dialogue

0. Read "Speech that sounds written" in `vecna-voice` section 5. A line that fits the profile can still sound like AI, and it is the first thing to check.
1. Open the profile and read the Sound, Sentence shape and Word choice fields.
2. Write the line in their sentence shape and vocabulary, then check it against Never.
3. Pick the tag line from Quirks for the readaloud beat before they speak.
4. Use a signature phrase only where it fits naturally, and no more than once or twice per event.
5. Run `vecna-voice`'s `voicecheck.py`. Speech that is short on purpose (a clipped soldier, a monosyllabic thug) is exempt from the sentence-length target. It is never exempt from the tells.
