---
title: 'Field menu: make all five party cards fit at 100%?'
lane: 'controller'
date: 2026-12-01
time: '7:48 PM ET'
ref: '40fd073cd'
status: needs-decision
ask: 'Re-lay out the party card (HP|MP side by side, ailment row only when needed) so five members fit at 100%, or keep the "▼ N more" line as the fix?'
---

**What you reported:** "can't see all 5 any more" in the field menu.

**What's queued (.862, 40fd073cd):** when the cards don't all fit, a line under them says who is out of sight ("▼ 2 more", "▲ 1 more"). Frames attached at 100% and 200%.

**Why only 4 fit at 100%:** in the pixel face the cards' 14 px text draws at 2x, so each card is 148.8 px tall; five need about 784 px of a ~600 px window. At 200%, 3 are out of sight.

**The decision:** make all five fit at 100%? That needs the card about 120 px tall instead of 149, which means re-laying it out, roughly:
- HP and MP bars side by side (one row instead of two);
- the ailment row only when someone has an ailment (the blank band under each card's Lv row today);
- a lower floor for the card so the leader star and KO mark still sit right.

It changes how every party card looks, at every Text Size. If you say yes, I'll cut it and post before/after frames before it folds. If no, the "▼ N more" line stands as the fix.

