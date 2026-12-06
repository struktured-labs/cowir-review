---
title: 'Tag v3.33.871-alpha?'
lane: 'main'
date: 2026-12-06
time: '8:01 AM ET'
ref: ''
status: needs-decision
ask: 'OK to tag 6fe0528fc as v3.33.871-alpha (gated green; includes .868-.870)?'
---

**.871 is on main and passed its full test run.**

Gated commit: 6fe0528fc (main now points here). It sits on .870, .869 and .868, so tagging .871 alone ships all four.
- All 3501 test scripts ran: 19965 passed, 0 failed, 3 risky/pending
- Every pre-publish check clean; adhoc's pre-check clean

What's new in .871:
- Autogrind Complete summary: a long session no longer squeezes its stats to tiny text at 100% or 200%; it uses two columns at the largest size that fits (#551)
- A test that every quest giver waiting on a story flag waits for one the game actually sets
- Voice-audit tool reads "25%" and "3-frame" properly (#549, tooling only)

Tag line if approved:
gated: 6fe0528fc scripts=3501 tests=19968 passing=19965 failing=0

