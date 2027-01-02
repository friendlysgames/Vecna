"""Write the fixed part of a brief for a writer or a checker, so that nothing required is left out.

    python3 -I scripts/writing/brief.py write --page <page> [--page ...] --voices <voice file> \\
        --who "Makubli Khee" --who Gertrude --near <page to read> [--near ...] > brief.md
    python3 -I scripts/writing/brief.py check --page <page> [--page ...] --voices <voice file> --who ...

Add what is to be written, with every decision made, under "What to write" (or what is new, under
"What to look at"). Never add a line that tells an agent to skip a skill or its reading.
"""
import argparse, os, re

FACTS = ".claude/skills/vecna-voice/references/vecna-facts.md"
SIGNS = ".claude/skills/vecna-voice/references/signs-of-ai-writing.md"
SKILLS = {
    "write": ("vecna-voice", "adventure-reloaded", "vecna-adventure-style", "dnd-adventure-text", "character-voices", "foundry-journal"),
    "check": ("vecna-voice", "deslop-text", "humanize-prose", "character-voices", "vecna-adventure-style", "adventure-reloaded"),
}
LORE = ("vecna-setting-style", "ttrpg-sourcebook-style")
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

RULES = """- **The main session writes no dialogue, and this brief holds no sample line.** You write every spoken line, new for the scene. Never copy one from a voice file or an NPC entry.
- Every line of speech has a tag that shows who's talking. Looks until a name is said, names after.
- An argument is about something that matters, and each side has a real case.
- Scenes are on event pages. Rooms and fights are on location pages, with only what is shouted in the fight.
- Boxes hold what the characters see, hear and smell. Never what they feel, think, say or do. Choices are "if", with a result for doing nothing.
- Everything is decided in the text. No "the DM decides", no dice for the DM, nothing explained to the players out of character.
- No strings of "and", no run of clipped sentences, no neat endings, no sentence about what isn't there. American spelling, British talk. "DM", never "GM". No em-dashes. 2024 rules words.
- One moment with two outcomes is two events. If a page would hold two different scenes for the same moment, say so in the report and don't write both into it. Different lines in the same scene stay in one page.
- Never make up a name. Use the names in this brief. If somebody needs one and has none, leave them unnamed and say so in the report.
- Nothing on a page says how it was made."""

HABITS = """1. Who already knows, under each check.
2. A way on when the players are stuck, inside the story.
3. Pointers to the scene's heading, both ways.
4. The location's overview first. Rooms say only what's different.
5. What Changes Here, for each outcome that alters the room.
6. A turn in the middle of every fight, another way out, and what comes after.
7. What each choice closes.
8. A `[!social]` summary before each conversation: wants, knows, won't say."""

ap = argparse.ArgumentParser()
ap.add_argument("job", choices=("write", "check"))
for flag in ("--page", "--who", "--near"):
    ap.add_argument(flag, action="append", default=[])
ap.add_argument("--voices")
a = ap.parse_args()


def section(path, name):
    """Line range of a character's section in a voice file."""
    lines = open(os.path.join(ROOT, path), encoding="utf-8").read().split("\n")
    heads = [i for i, l in enumerate(lines) if l.startswith("## ")] + [len(lines)]
    for i, h in enumerate(heads[:-1]):
        if name.split()[0].lower() in lines[h].lower():
            return f"lines {h + 1} to {heads[i + 1]}"
    raise SystemExit(f"No voice for {name} in {path}. A voice is approved by the user before anyone writes in it.")


out = [f"# Brief: {a.job} {', '.join(os.path.basename(p) for p in a.page)}", "",
       "This brief adds to your skills and never replaces them. Skip nothing in this list, whatever else you have been told.", "",
       "## Skills", "",
       "Each of these applies. **If you can't already see a skill's full text in your context, read its file from start to end before anything else.**", ""]
lore = any("/setting/" in p or "/guides/" in p for p in a.page)
out += [f"- `.claude/skills/{s}/SKILL.md`" for s in SKILLS[a.job] + (LORE if lore else ())]
out += ["", "## Read next", "", f"- `{SIGNS}`, all of it, the examples above all"]
if a.voices:
    out += [f"- `{a.voices}`: {w}, {section(a.voices, w)}" for w in a.who]
elif a.who:
    raise SystemExit("--who needs --voices")
out += [f"- `{p}`" for p in a.near]
facts = open(os.path.join(ROOT, FACTS), encoding="utf-8").read().split("\n")
hits = [i + 1 for i, l in enumerate(facts) if any(w.split()[0] in l for w in a.who)]
if hits:
    out += [f"- `{FACTS}`: lines {', '.join(map(str, hits))}, which name these people"]
out += ["", "## Pages", ""] + [f"- `{p}`" for p in a.page]
if a.job == "write":
    out += ["", "## Rules that hold for every page", "", RULES, "", "## The Eight Habits, as a checklist", "",
            "Full text in `adventure-reloaded`. Leave one out if it doesn't fit, and say so.", "", HABITS,
            "", "## What to write", "", "(every decision made, and no sample lines)", "",
            "## Report", "", "Files, what you couldn't fit or had to decide, anything here that contradicts a page, then one line for each skill, as your instructions say."]
else:
    out += ["", "## What to look at", "", "(what is new; what the user has approved and is not to be touched)", "",
            "Check narration, DM text and every spoken line. Fix real faults in place and leave what works alone. Don't change a rule, a number, a name or an outcome. Report a contradiction between two pages instead of picking a side.", "",
            "**Hold each page against these as well:**", "", RULES, "", HABITS, "",
            "## Report", "", "What you changed and why, each spoken line by itself, contradictions, then one line for each skill, as your instructions say."]
print("\n".join(out))
