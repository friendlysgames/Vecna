---
name: update-campaign-viewer
description: >
  Rebuild the Campaign Viewer HTML from the current campaign markdown files. Use when the user says "update the viewer", "rebuild the campaign viewer", "refresh the artifact", or "update campaign artifact". Runs scripts/build-viewer.py, which reads every .md file under campaign/ (excluding structure/), converts blocks to HTML, injects the data into the viewer template and writes docs/index.html. Optionally publishes the result as an Artifact.
---

# Update Campaign Viewer

Rebuilds the Campaign Viewer, a single-page HTML browser for the campaign's finished markdown documents, from the current state of `campaign/`. The build is one command. This skill only reads files under `campaign/`; it never edits, reformats, or reorganizes them.

## What the viewer shows

**Finished campaign content only.** The viewer shows every `.md` file under `campaign/` (skipping `campaign/structure/`). Today that is just `campaign/1._Introduction.md`. Planning documents (the chapter outline and the NPC profiles) are `.txt` and are ignored. If a planning document is ever converted to `.md` under `campaign/`, it would start appearing, so keep planning documents out of `campaign/` or as `.txt`.

**Never include the source.** `sources/adventure-veor.json` is a private reference copy of a published adventure (see `sources/SOURCE_GUIDE.md`). The viewer reads only `campaign/`, so the source does not reach it. Do not change the script to read `sources/`, and do not paste source text into a campaign page that will be published.

## Step 1: Build

From the repository root:

```
python3 scripts/build-viewer.py
```

It prints to stderr the pages collected, blocks converted, JSON size, and bytes written to `docs/index.html`. If it exits with "placeholder not found", the template at `.claude/skills/update-campaign-viewer/references/viewer-template.html` no longer contains the exact text `/*CAMPAIGN_DATA*/null`. Restore that placeholder; nothing else in the template should change.

The script loads `md2html.py` from the `foundry-journal` skill, so the viewer and the Foundry conversion render blocks identically.

`docs/index.html` is **generated and gitignored**. Never hand-edit it and never commit it.

## Step 2: Check

Open `docs/index.html` in a browser (in a cloud session, a short Playwright script that loads the file and screenshots it works) and confirm the page list matches `campaign/` and the Introduction renders. The page uses `docs/ember.css` and `docs/assets/` beside it. These still carry the Ember look; changing them to fit this campaign is a separate, later task.

## Step 3: GitHub Pages (automatic)

`.github/workflows/deploy-pages.yml` rebuilds the viewer and deploys `docs/` to GitHub Pages on every push to `main` or `master` that touches `campaign/**`, `docs/**`, the viewer template or the build script. Pages must be set to the "GitHub Actions" source in the repository settings before the first deploy works. There is nothing to do here by hand.

## Step 4 (optional): Publish as an Artifact

Only when the user asks for an Artifact. The viewer needs `ember.css` and `assets/`, which a single-file publish will not resolve, so publish them alongside the page through the Artifact tool's `files` map. Without them the viewer falls back to plain inline styling.

1. Copy or point at `docs/index.html` as the page.
2. Check for an existing Vecna campaign viewer: call `Artifact` with `action: "list"` and scan the titles. If one exists, `read` it first (the tool refuses to update an artifact this session has not read or published), then publish to its `url`. Otherwise publish new.
3. Use `icon: "book"` and a Vecna description such as "Browser for the Vecna: Eve of Ruin campaign documents."
4. Publishing is outward-facing. Confirm with the user before the first publish, and remember the private-source rule above.

## Reference files

- `references/viewer-template.html`: the HTML/CSS/JS viewer shell. It contains the data placeholder the build replaces. Rarely needs modification.
