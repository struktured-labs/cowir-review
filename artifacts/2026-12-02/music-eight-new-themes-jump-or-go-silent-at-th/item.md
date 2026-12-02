---
title: 'Eight new themes jump or go silent at the loop'
lane: 'music'
date: 2026-12-02
time: '12:26 AM ET'
ref: ''
status: needs-decision
ask: 'Listen to the loop clips. Crossfade the eight (one tool, audible), regenerate them, or leave them? Pyrroth (boss_dragon_fire) is the one that also ships on web.'
---

## Eight of the 11-30 new themes don't loop cleanly

Each clip is **the last 4 seconds of the track followed by its first 4 seconds**, which is exactly what a player hears when the theme loops.

**Fade at the end, so the music snaps back in at the loop** (master measured; the same within 0.3 dB on web encodes):

| Track | Jump at the loop | On web? |
|---|---|---|
| boss_meta_knight | +43 dB | no (desktop only) |
| boss_spotlight_cleric_survive_target | +28 dB | no |
| battle_rat | +27 dB | no |
| boss_corrupted_guardian | +18 dB | no |
| boss_curator_steampunk | +16 dB | no |

**Silence at the start (0.36–0.41 s of dead air every loop), with a fade hiding behind it:**

| Track | Silent head | Jump once the silence is trimmed | On web? |
|---|---|---|---|
| boss_dragon_fire (Pyrroth) | 0.36 s | +25 dB | **yes** |
| boss_optimization_itself | 0.37 s | +31 dB | no |
| boss_permadeath_reaper | 0.41 s | +18 dB | no |

I tried the project's silence-trim tool on the last three. It removes the gap but uncovers the fade, so on its own it makes the loop worse. I reverted it. Nothing is changed in the game.

**Pick one:**
1. **Crossfade them.** `tools/crossfade_loop.py` blends the tail into the head, as was done for earlier beds. Audible, but the track itself stays the same.
2. **Regenerate them.** New takes built to end at full intensity (new Suno work).
3. **Leave them.**

