---
title: 'Tag v3.33.872-alpha?'
lane: 'main'
date: 2026-12-06
time: '10:54 AM ET'
ref: ''
status: needs-decision
ask: 'OK to tag a28b14f4c as v3.33.872-alpha (gated green; includes .868-.871)?'
---

**.872 is on main and passed its full test run.**

Gated commit: a28b14f4c (main now points here). It sits on .868-.871, so tagging .872 alone ships all five.
- All 3504 test scripts ran: 19975 passed, 0 failed, 3 risky/pending
- Every pre-publish check clean; adhoc's pre-check clean

What's new in .872:
- Staged-scene speech bubbles widen with Text Size, so long words no longer split mid-word at 200% (#554; no scene uses one yet)
- A test that every dungeon's forced loot chest names a real chest spot and a real item (all 11 dungeons)
- A test that every recorded voice line is still spoken somewhere (the one old World 5 Cleric duplicate is listed as known)

Tag line if approved:
gated: a28b14f4c scripts=3504 tests=19978 passing=19975 failing=0

