---
title: 'Village treasure chest sprite rewrite'
lane: 'main'
date: 2026-12-01
time: '11:04 PM ET'
ref: 'PR #413 / 1cd689604'
status: fyi
ask: 'FYI — the village chest rewrite is in PR #413. Before/after (Harmonia, closed and opened) are attached; it auto-merges once GUT is green.'
---

The rewrite you asked for on Nov 30 ("the treasure [chest, in dungeons] needs a sprite rework") was already drawn — banded wood, iron straps, gold rim and lock, gold heap when open — but it never reached main. No PR was opened, and it was registered only as `chest_*_medieval`, so village chests kept the old April `objects/chest_*.png`.

This lands that pair and also registers generic `chest_closed` / `chest_open` prop_art, so every world's village and dungeon uses the same chest. Same 32x32 cell and bottom row; collision does not move. Old files stay on disk (revert = delete the four manifest keys). $0, no new image generation.

PR #413 is still a draft; full GUT is queued on the shared lock, then it will be marked ready to auto-merge. No tag.

