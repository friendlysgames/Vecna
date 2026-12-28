# Session 11 handoff

**Chapter 2, The Wizards Three, is finished:** 36 pages, all merged and in the viewer. Read this file, `CLAUDE.md` and every page of `campaign/guides/dm-guide/` before starting.

## Where it is
- `campaign/chapters/02-the-wizards-three/`: overview, seven events, flowchart, design notes.
- `campaign/locations/alustriels-sanctum/` (S1 to S8, the party's home until Chapter 9) and `campaign/locations/webs-edge/` (W1 to W12, four cells).
- The blueprint is `drafts/chapter-2-structure.md`. The pages win where they differ.
- The Antigravity version of Chapter 2 was removed with the user's consent (PR 465). It isn't a source.

## Rulings made this session
- No line on a page is taken from the voices. They are guidance (`scripts/writing/voice_lines.py` checks it).
- Dialogue is ordinary talk, and people answer each other. No small gesture between every two lines. Alustriel finishes her sentences and never jokes. Tasha talks in bursts about the problem. Maaltok talks in broken speech.
- The three archmages are very powerful and unbothered. What they lack is access to the generals, never strength.
- Characters look like their official art (`drafts/plans/character-art.md`).
- Kas's only tell in Chapter 2 is the collar. Malaina's remark about the humming stays, and he never hums before Chapter 9.

## Added while writing, for the user to veto
- A tunnel into the Underdark just outside Web's Edge's outer doors. Without it, Gertrude and the council had no way to the camp.
- If the party left Gertrude locked up and tells Alustriel, she brings her to the sanctum and the party can still learn the secret.
- If Anya writes down the forbidden text, Mordenkainen keeps the pages.

## How a chapter gets written (it worked)
1. Plan, blueprint, boss and voices, each approved. Then two sample pages, approved.
2. One brief per batch with every spoken line written in it. At most two agents at once.
3. Read each batch, rewrite the speech, run `check.sh` and `voice_lines.py`, merge.
4. A consistency check over the whole chapter, then report-only polish rounds until one finds nothing real.
5. `node scripts/writing/viewer-check.js` on every page. If the network blocks the CDN, set `MARKED` to a local copy of the library.

## Next
Chapter 3, The Lambent Zenith's Last Voyage, with a plan first, when the user asks. The Interlude between Chapters 3 and 4 is The Debt Collector.
- Chapter 3 reads: the Link's pull (cold, silver, no ground), Level 12, the street-door keys, the loans from the shelf. Kas's Chapter 3 tell is the stillness at the portal.
- Still needed from the user: profiles for Sofya (49) and the Wild Cards (56 to 60), by Chapter 5.
- Official art not checked yet: J'mon Sa Ord, Fall-from-Grace, Lorry Wanwillow.
- Merge after every agent, so the user can read it in the viewer. Load `boss-design`, `dnd-monster-designer` and `cr2-encounter-builder` before any fight.
- When all the writing is done, remind the user to make the repository private.
