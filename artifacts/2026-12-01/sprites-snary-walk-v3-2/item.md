---
title: 'Prince Snary walk sprite redo: overworld, village and dungeon, before and after'
lane: 'sprites'
date: 2026-12-01
time: '11:40 PM ET'
ref: 'PR #426 lane/companion-walk-v3'
status: playtest
ask: 'Take a look at him walking next to the party on the overworld and in a cave (PR #426). If the Mode 7 spacing or the heavier outline feels off, say so and I will tune it.'
---

Prince Snary's overworld/dungeon walk sprite, redone. PR #426 (draft until GUT is green, then auto-merge).

**What was wrong:** main still had the old crude 32px composite (the earlier redo branches were never merged). He was also a head shorter than the party, and on the Mode 7 overworld he was drawn inside the warped world, so he was basically a speck behind the trees (first image, bottom-left).

**Now:** 48px redraw (party scale), 4 directions, one palette and outline, no frame jitter, east = exact mirror of west, foot-aligned with the leader, and a Mode 7 overlay sprite at the player's scale.

Images: `snary_walk_v3_before_after_ingame.png` (village / Whispering Cave / overworld, before vs after), `snary_walk_v3_contact_sheet.png` (old vs new vs the fighter), `ingame_after_contact.png` and `ingame_before_contact.png` (all four directions on all three maps), `snary_walk_v3.gif` (walk cycle, down / left / right / up).

Honest note: he is flatter and bolder than the painterly party sheets; Mode 7 spacing is tuned by eye. Cost: $0.0946, one image call.

