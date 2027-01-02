#!/usr/bin/env python3
"""After each agent, ask whether its work has been merged (user request, session 12).

The rule in CLAUDE.md: every agent's finished work gets its own pull request and is merged
before the next agent starts. Three hooks in .claude/settings.json run this script:

  finished   SubagentStop          note which files in this repository the agent wrote
  launch     PreToolUse on Agent   refuse a new agent while such a file isn't merged
  turn-end   Stop                  ask once, when a turn ends with such a file

A file counts as merged when it's the same here as on the default branch on GitHub. The notes
are kept in .git/agent-merge, so they're never committed. An agent that wrote nothing, or wrote
only outside the repository, is never asked about. Files changed through a shell aren't seen.
If anything in here goes wrong it says nothing, so that it can't block the work, and writes the
error to .git/agent-merge-errors.log.
"""
import json, os, pathlib, subprocess, sys

DEFAULT = "claude/new-session-vrhhwr"
WRITES = {"Write", "Edit", "MultiEdit", "NotebookEdit"}


def git(root, *args, timeout=15):
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, timeout=timeout)


def written(transcript, root):
    files = set()
    for line in open(transcript, encoding="utf-8", errors="ignore"):
        try:
            content = json.loads(line).get("message", {}).get("content")
        except (ValueError, AttributeError):
            continue
        for c in content if isinstance(content, list) else []:
            if isinstance(c, dict) and c.get("type") == "tool_use" and c.get("name") in WRITES:
                path = c.get("input", {}).get("file_path") or c.get("input", {}).get("notebook_path")
                if path:
                    try:
                        files.add(str(pathlib.Path(path).resolve().relative_to(root)))
                    except ValueError:
                        pass  # outside the repository, such as the scratchpad
    return sorted(f for f in files if git(root, "check-ignore", "-q", f).returncode)


def unmerged(root, files):
    ref = f"origin/{DEFAULT}"
    left = []
    for f in files:
        here, there = (root / f).exists(), git(root, "cat-file", "-e", f"{ref}:{f}").returncode == 0
        if here != there or (here and git(root, "diff", "--quiet", ref, "--", f).returncode):
            left.append(f)
    return left


def pending(root, store):
    """What is still waiting. A note whose files are all merged is thrown away."""
    notes = sorted(store.glob("*.json")) if store.is_dir() else []
    for fetched in (False, True):
        waiting = []
        for n in notes:
            note = json.loads(n.read_text())
            left = unmerged(root, note["files"])
            if left:
                waiting.append((note["agent"], left))
            elif n.exists():
                n.unlink()
        if not waiting or fetched:
            return waiting
        git(root, "fetch", "-q", "origin", DEFAULT, timeout=20)
    return waiting


def question(waiting):
    lines = [f"- {agent}: {', '.join(files)}" for agent, files in waiting]
    return ("Has everything been merged? These agents have finished, and their files aren't on the default branch yet:\n"
            + "\n".join(lines)
            + "\nEach agent's work gets its own pull request, merged before the next agent starts (CLAUDE.md, Git).")


def main():
    mode, data = sys.argv[1], json.load(sys.stdin)
    root = pathlib.Path(os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or ".").resolve()
    store = root / ".git" / "agent-merge"
    if mode == "finished":
        files = written(data["agent_transcript_path"], root)
        if files:
            store.mkdir(exist_ok=True)
            agent = str(data.get("agent_id") or "agent")
            (store / f"{pathlib.Path(agent).name}.json").write_text(
                json.dumps({"agent": f"{data.get('agent_type') or 'agent'} ({agent})", "files": files}))
        return
    if data.get("agent_id") or (mode == "turn-end" and data.get("stop_hook_active")):
        return  # inside an agent, or this turn has been asked already
    waiting = pending(root, store)
    if not waiting:
        return
    if mode == "launch":
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                                 "permissionDecisionReason": question(waiting)}}))
    elif mode == "turn-end":
        print(json.dumps({"decision": "block", "reason": question(waiting)}))


try:
    main()
except Exception as e:
    try:
        log = pathlib.Path(os.environ.get("CLAUDE_PROJECT_DIR", ".")) / ".git" / "agent-merge-errors.log"
        with open(log, "a") as f:
            f.write(f"{' '.join(sys.argv[1:])}: {e!r}\n")
    except Exception:
        pass
