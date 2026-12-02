---
title: 'Recursive Summon: which redesign (Call Stack, Fork Bomb, Memoized)?'
lane: 'battle'
date: 2026-12-01
time: '7:49 PM ET'
ref: ''
status: needs-decision
ask: 'Pick R1, R2 or R3 (or none), the final summon, and whether depth is fixed at 3 or grows.'
---

**Why it changes:** today 45 MP buys ×2.0 magic for 3 turns. In your Pyrroth fight that stacked into 3 Overclocks × 3.0 × 2.0 = 18× in one turn. That's the exploit.

Three designs. Numbers are against one boss at summon base 3.0. Nothing is built.

**R1 · Call Stack**
- Re-casts *your* last summon one level deeper, at 3.0 × 0.6^depth: 1.8 · 1.08 · 0.65 · 0.39. Four levels total about 3.9×, less than one fresh summon.
- The screen draws the frames: `summon_ifrit()` › `summon_ifrit()` › …
- Depth 5 is **STACK OVERFLOW**: the summon turns on the party at 1.5× and the caster's MP drops to 0.
- 20 MP. With no earlier summon it fizzles ("RecursionError: no base case") and refunds the MP.

**R2 · Fork Bomb**
- Spawns an allied *Summoner (child process)* at about 25% of the caster's HP for 3 rounds.
- Each round it casts a 0.75× copy of the caster's last summon, with a 30% chance to fork a grandchild (max 3 alive).
- Killing a parent kills its children ("orphaned processes reaped").

**R3 · Memoized**
- Replays a cached copy of the last summon's hit for less MP.
- After a phase change the cache goes "stale" and the replay misfires.

**Look:** the animation mock (ghost Summoners at depth 1/3 → 3/3, then the summon lands) was sent to you directly earlier; it needs no new art.

**Also yours to call:** what the final summon is, and whether depth is always 3 or grows with the cast.

