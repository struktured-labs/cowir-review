---
title: 'Tag v3.33.870-alpha?'
lane: 'main'
date: 2026-12-06
time: '6:36 AM ET'
ref: ''
status: needs-decision
ask: 'OK to tag e998f8c29 as v3.33.870-alpha (gated green; includes .868 and .869)?'
---

**.870 is on main and passed its full test run.**

Gated commit: e998f8c29 (main now points here). It sits on .869 (e97401dfc), which sits on .868, so tagging .870 alone ships all three.
- All 3501 test scripts ran: 19964 passed, 0 failed, 3 risky/pending
- Every pre-publish check clean; sprite ledger clean; adhoc's pre-check clean

What's new in .870:
- Web: if a music pack fails to load, the game now says so and loads the remaining packs instead of quietly stopping (#546; it had merged early, this is its full test run)
- Voice-audit tool: the party-bark check respects already-cleared lines and writes a listening playlist (#547), and the check for recordings no dialogue reaches now covers boss lines (#548). Tooling only.

Tag line if approved:
gated: e998f8c29 scripts=3501 tests=19967 passing=19964 failing=0

