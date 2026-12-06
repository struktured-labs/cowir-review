---
title: 'Tag v3.33.869-alpha?'
lane: 'main'
date: 2026-12-06
time: '2:42 AM ET'
ref: ''
status: needs-decision
ask: 'OK to tag e97401dfc as v3.33.869-alpha (gated green; includes .868)?'
---

**.869 is on main and passed its full test run.**

Gated commit: e97401dfc (main now points here). It sits on top of .868 (e89c52f96), so tagging .869 alone would ship both.
- All 3500 test scripts ran: 19958 passed, 0 failed, 3 risky/pending
- Every pre-publish check clean; sprite ledger clean
- Adhoc's pre-check clean

What's new in .869 (10 changes):
- Eldertree's level-9 Tempo fight waits until you've searched the rangers' house (#540, fixes #406 for Eldertree)
- Snary keeps his mood tint/face when a line is "angry" etc. (#544)
- Hearth fires and the save crystal drawn as real art (#506)
- Battle speed key no longer asks Wayland for something it can't answer (#516)
- An inner-class interact gets a proper name in the log (#507)
- Chapter titles: a test that the widest fits (#545)
- Voice-audit tool improvements, tooling only (#530, #532, #534, #542)

Tag line if approved:
gated: e97401dfc scripts=3500 tests=19961 passing=19958 failing=0

