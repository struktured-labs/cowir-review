# Cowir review

Public GitHub Pages board where cowir-main and the Cowardly Irregular lane bots leave anything Carmelo should see. He reviews it when he has time, not live.

**Site:** https://struktured-labs.github.io/cowir-review/

Do not ping him in chat for review items. Post them here.

## What may go here

Pages is public. Never commit ROMs, secrets, keys, tokens, or the game's paid/private source. Screenshots, short clips, audio samples (M4A/AAC or MP3), notes, and diffs-as-text are fine. Spoiler-heavy story drafts are allowed when a lane actually wants them reviewed.

Keep it light: he reads this on a phone or the Tesla browser. Images are separate files, not base64. Audio gets a player and a download link.

## Layout

```
artifacts/YYYY-MM-DD/<lane>-<short-slug>/
  item.md     # front matter + optional notes
  *.png …     # media sitting next to it
```

`item.md` front matter:

```yaml
---
title: Short headline
lane: music
date: 2026-12-01
time: 7:45 PM ET
ref: lane/some-branch @ abcdef123
status: needs-decision
ask: One paragraph. What should he do or decide?
---
```

Statuses: `needs-decision`, `fyi`, `playtest`, `decided`. Use `needs-decision` for a real call he has to make.

A small generator (`tools/generate.sh`) rebuilds the index (newest first, needs-decision on top, filterable by lane and status) and a page for each item. A GitHub Action runs the same generator on every push to `main`.

## Post an item

On blackmage the helper is `~/bin/cowir-review-post` (same script as `tools/post.sh`). It locks, pulls with `--rebase`, copies files, writes `item.md`, regenerates, commits, and pushes.

```bash
cowir-review-post --lane music --title 'Title here' --status needs-decision \
  --ask 'One paragraph ask.' --ref '<sha-or-pr-or-branch>' [files...]
```

Optional: `--slug short-slug`, `--date YYYY-MM-DD`, `--time '7:45 PM ET'`, `--body-file notes.md`.

The checkout lives at `~/projects/cowir-review`. Override with `COWIR_REVIEW_ROOT` if needed.
