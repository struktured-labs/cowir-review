---
title: 'Web build size: which cut (voice 32k, music 24k, both), or boss taunts desktop-only?'
lane: 'sfx'
date: 2026-12-01
time: '7:48 PM ET'
ref: 'lane/sfx-every-boss-pool-speaks-2@03d3ec406'
status: needs-decision
ask: 'Pick (b) voice 32k, (d) music 24k, both, or ship the 145 boss taunt clips desktop-only. .861 already needs one cut; the clips need both.'
---

## The web build is over its size limit. Which cut, if any?

**What's waiting:** 145 recorded boss taunt lines (`lane/sfx-every-boss-pool-speaks-2` @ 03d3ec406). They cover every phase-change and automation taunt the six W1 bosses say in battle. With them, the battle taunt pools go from 191 of 265 lines recorded to 265 of 265.

**The problem:** the web build has a hard size limit (itch caps a single file at 200 MB; our pipeline stops at 190 MB). By the lanes' estimates (not a real export), .861 on its own is already 4.0-5.8 MiB over that limit, and these clips would add about 4.8 MiB more on top.

| Choice | Frees (est.) | .861 fits | .861 + boss clips fit |
|---|---|---|---|
| (b) voice at 32k on web | ~7.4 MiB | yes | no |
| (d) music at 24k on web | ~7.3 MiB | yes | no |
| both (b) and (d) | ~14.7 MiB | yes | yes, ~4-6 MiB spare |
| boss clips desktop-only | 0 | needs (b) or (d) anyway | web keeps the current silent text |

Desktop builds are unaffected either way: they ship the full-quality files. Music at 24k also needs a small script change before it works (libvorbis won't encode 24k mono at 44.1/48 kHz).

**My gut:** both cuts. Voice at 32k is hard to hear through the battle mix, and these taunts are the bosses' personality. But it's your ears and your build.

