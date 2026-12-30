# Session 11 handoff

**Chapter 2 is gone, and starts again from scratch.** The user had all of it removed: the 36 pages, both location journals, the plan, the design brief, the blueprint, the room layout, the fight review, the boss, its simulation and the voices draft. Don't restore it, continue it or copy from it unless the user asks. It is in git history, last whole at commit `daa341b`.

Chapter 1 and Chapter 1.5 are finished and stay as they are.

## What is left that touches Chapter 2
- `drafts/chapter-2-the-wizards-three.md`: the older write-up in the old format, from before the remix pages.
- `drafts/kas-timeline.md` and `drafts/treasure-plan.md`: campaign-wide plans. Their Chapter 2 rows were written for the removed version.
- `campaign/setting/npcs/11` to `19`, places, factions, the DM Guide and the Players' Guide: some lines were matched to the removed version (the map table that lights only for the party, the three lost agents).
- The Chapter 2 section of the facts sheet. Lines marked as user rulings still count. Check the rest with the user.
- `.claude/skills/character-voices/voices/ch02-the-wizards-three.md`: the voices approved in session 5. Guidance only, and the user has since rejected dialogue written from it.

## The user's rulings about the writing
- The main session never writes dialogue. Agents do.
- No line comes from the voices files. They are guidance.
- Never get a check to pass by adding an exception.
- Alustriel and Tasha must not sound alike. An argument has to be an argument, not two people explaining things to the players.
- The three archmages are immensely powerful and unbothered. What they lack is access.
- The players are all British, so British speech is fine.
- Malaina's overheard remarks: only the humming.
- Alustriel doesn't mention Anya's old question in Chapter 2. Anya's player would ask for the answer there and then.
- Nobody thinks the map does anything with the party until somebody notices it.
- The lost agents went in as cultists through a tunnel, and were caught.
- Characters look like their official art (`drafts/plans/character-art.md`).

## What went wrong, so that it doesn't happen again
1. The main session wrote the dialogue itself, in bulk, against the Delegate rule.
2. Readers were given lists of lines to skip, and findings were overruled.
3. All 36 pages were written before the user had agreed how the people sound.
4. A last pass over every page, meant to cure habits, told the writers to cut and shorten. It took the life out of scenes that worked, and was reported as an improvement.

So: one scene at a time, read by the user before the next. Change what the user points at, and leave what works alone.

## State
- Everything is merged into `claude/new-session-vrhhwr`. No agent is running and nothing is half done.
- The checks in `scripts/writing/` run with no filters or skip lists. `voice_lines.py` also matches very ordinary phrases ("Thank you,"): show those to the user, don't filter them out.
- `check.sh` compares speech with Ember's average of 14.5 words a sentence. Finished Chapter 1 averages 4 to 9, so the number is no target.
- At most two agents at once. The usage limit is a five-hour window and stops agents midway: resume them with SendMessage.
- `gh` works only as `gh api`. Merge each piece of work straight away, so that the user can read it in the viewer.

## Next
Ask the user first what they want from Chapter 2 that the old one didn't give them. Then load `boss-design`, `dnd-monster-designer` and `cr2-encounter-builder` before planning any fight.

A new plan for Chapter 2, from the beginning, when the user asks. Chapter 3 comes after it.
- Still needed from the user: profiles for Sofya (49) and the Wild Cards (56 to 60), by Chapter 5.
- Official art not checked yet: J'mon Sa Ord, Fall-from-Grace, Lorry Wanwillow.
- When all the writing is done, remind the user to make the repository private.
