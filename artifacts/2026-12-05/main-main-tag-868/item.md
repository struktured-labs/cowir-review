---
title: 'Tag v3.33.868-alpha?'
lane: 'main'
date: 2026-12-05
time: '11:23 PM ET'
ref: ''
status: needs-decision
ask: 'OK to tag e89c52f96 as v3.33.868-alpha (gated green)?'
---

**.868 is on main and passed its full test run. It needs your OK to tag.**

Gated commit: e89c52f96 (main now points here)
- All 3498 test scripts ran; 19940 passed, 0 failed, 3 risky/pending
- Every pre-publish check clean
- Adhoc's pre-check clean

What's in it (16 changes):
- Battle: the menu cursor stays inside its row and off its label; the tag check looks only at the menu; at 200% text the battle menu no longer covers the party panel (#449, #450, #496, #513)
- Party names cut to fit keep 6 letters and the "…" (#497)
- Snary sprite pins (#519, already on main) and 5 castle-treeline sprites added to the art ledger (#543)
- Cutscenes: the longest speaker names fit at every text size (#536)
- Release tooling: waits now have a time limit; the box check recognises your game; it names any other running engine; the fold list flags changes already on main (#480, #482, #494, #499, #500, #520, #533, #537)

These 4 fixes were missing from the .867 that shipped: #449, #450, #496, #497.

Tag line if approved:
gated: e89c52f96 scripts=3498 tests=19943 passing=19940 failing=0

