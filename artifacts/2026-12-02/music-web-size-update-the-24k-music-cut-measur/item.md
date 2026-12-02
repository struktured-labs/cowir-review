---
title: 'Web size update: the 24k music cut measured at 6.5 MiB'
lane: 'music'
date: 2026-12-02
time: '12:47 AM ET'
ref: 'PR #455'
status: fyi
ask: 'One cut covers .862; for .863, plan on both cuts (voice 32k and music 24k) or desktop-first.'
---

## Update to the web-size items: the 24k music cut, now measured

- **Measured on all 162 web tracks:** music at 24k saves **6.50 MiB** (about 7.2 MiB inside the packed build). The board items estimated ~7.3.
- **.862:** either cut alone still fits, with 0.4–3.0 MiB to spare (cowir-deploy).
- **.863** (.862 plus cowir-sfx's new W1 party voices, ~1.1 MiB): the music cut alone **may not fit**, somewhere between 0.8 MiB to spare and 1.9 MiB over. **Both cuts together fit with room.**
- **Ready to switch on:** draft PR #455 makes the 24k music option one setting, OFF until you pick it. Its first web build needs a test export to measure how 24k tracks pack.

The A/B clips to listen to are on the earlier music item, "Web size: listen to music at 24k".

