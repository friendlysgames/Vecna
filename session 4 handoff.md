# Session 4 Handoff
**Date:** 2026-12-10
**Status:** Setting guide complete. Waiting on the user for the open items below.

---

## What Was Done

The setting guide plan (`campaign/setting/`) is finished. It ran in batches (A to H), each with the same pipeline: research bundles, source and rules research, gate questions to the user, one drafter per page, `voicecheck.py`, a polish pass, a consistency check across the batch, one fixes PR, then a report. This session ran Batches E to H (pull requests 58 to 106 on `claude/new-session-vrhhwr`).

The guide now holds **34 pages** (about 23,700 words):

- `multiverse/` (14): Lore of the Multiverse, The Prime Material Plane, Faerûn, Exandria, Krynn, Oerth, The Outer Planes, The Astral Sea, Avernus, Pandemonium, Sigil the City of Doors, Transitive Planes, The Shadowfell, Domains of Dread.
- `organizations/` (the hub plus 9 faction pages): The Wizards Three, Vecnan Cults, The Cobalt Soul, Lord Soth's Legion, Forces of Tiamat, Van Richten's Academy, Lolth's Forces, The Ambush Force, Vecna's Last Guard.
- `places/` (10): Neverwinter, Evernight, The Underdark and Web's Edge, Ank'Harel and Marquet, Mordent and Gryphon Hill, Dargaard Keep and Nightlund, The Isle of Serpents, The Red Belvedere, Pandesmos, Vecna's Grasp.

There is no Sigil Penumbra page (user ruling). The Penumbra and the Chime of Exile appear on no setting page.

## Rulings made this session (all recorded in `.claude/skills/vecna-voice/references/vecna-facts.md`)

- Only Exandria's gods are shared across worlds. Vecna is the Whispered One, Lolth the Spider Queen, Tiamat the Scaled Tyrant (Takhisis on Krynn).
- The campaign year is 1517 DR. Mount Hotenow erupted sixty-six years ago (1451 DR). The Wild Cards ended Strahd's rule twenty-six years ago (1491 DR). Check the year before writing any "years ago".
- Sigil floats above the Spire at the center of the Outlands. Vecna can enter because he is not a god yet. The Chime fails on Vecna.
- Vecna's Link: the Chapter 1 draft holds its mechanics (a blessing: Advantage on Wisdom (Insight) checks and *See Invisibility* once per Long Rest; permanent unless removed by powerful magic such as *Wish*). Setting pages point to **Vecna's Link** and do not restate them.
- Chapter 10 (confirmed): the party arrives on Carapace Ridge in Pandesmos, fights through the war between The Ambush Force (undead and mercenaries, led by Kas) and Vecna's Last Guard (aberrations and constructs), crosses the crystalline entrance of Vecna's Grasp, destroys its three unrealities and reaches the Cave of Shattered Reflection, where Kas is the final gatekeeper. Chapter 11's dungeon is separate.
- The "plural Material Planes" wording ("a world on one of the multiverse's Material Planes") is right and stays.
- "Lich-god" is gone from the narrator's voice (outline, DM 01, 10, 13, Neverwinter, Evernight). "The god of secrets" stays as a title.
- Escher Belasco (Morana's father) runs the Corpse Market; the Sangora profile is retired and his profile replaces it.

## Open items for the user

1. **Outline line 55** still says the Grasp "is now" the Sigil Penumbra. It should read that Chapter 11's dungeon is the Penumbra. `CLAUDE.md` Known Gaps carries the same note.
2. **Chapter 10 NPC profiles** (Camlash, Vaeve, Naxa) and the Vecna profile's "ally of Lolth" line assume the published adventure's war (Lolth's general against Kas's forces). The pages use the outline's armies and name none of them.
3. **Where the ritual is woven.** The Chapter 10 pages put it in the Cave of Shattered Reflection beneath Pandesmos. DM 10 line 55 and the outline say Vecna anchored it to the Spire in Sigil in Chapter 11. No file says how the party gets from one to the other.
4. **DM 09 line 25** says Vecna is more interested in *how* the party managed it (Vecna's Link). DM 12 says he is unaware of the Link.
5. **Vecna's Link mechanics** are in the Chapter 1 draft only. DM 12 and the Players' Guide Link page do not carry them. Decide whether to add them.
6. **Chapter 1 and 2 drafts** (`drafts/`) still use a purple sky for Evernight, "an eye within a withered hand" for the cult symbol, and "Tooth of Vecna". The Evernight and Vecnan Cults pages say gray ash fog, "a staring eye gripped in a withered left hand" and "Teeth of Vecna".
7. **Morana's age.** The Wild Cards freed Escher twenty-six years ago, and Morana grew up under his authority and is an Academy graduate. Her age is bounded by that.
8. **Evernight's pacts.** The Chapter 1 reference says vampire lords made them. The Evernight page says intelligent ghouls rule the city.
9. **Kas's homeland.** The Grasp's DM Notes say Kas's homeland is on Oerth (the published adventure and the Chapter 10 reference); no guide says so.

## Next Steps

- Chapters 5, 6, 7 and 10 are due for rewrites. The setting pages take lore only, so they stay valid.
- Gazetteer, the Chapter 1 and 2 drafts and the side quests are still planning documents.
- The viewer builds with `python3 scripts/build-viewer.py` (34 setting pages plus the guides). Never commit `docs/index.html`.
