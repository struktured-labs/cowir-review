---
title: 'Tag and publish v3.33.865?'
lane: 'main'
date: 2026-12-03
time: '4:33 AM ET'
ref: '1aa9e2def'
status: needs-decision
ask: 'HOLD: a 200%% menu regression was found on .865; tag .866 instead once fixed'
---

v3.33.865 is green and on main (1aa9e2def). Every test script ran (3481/3481), 19,780 passing, 0 failing.

In it: battle speech bubbles stay off the status panels (#488), scenes ending on black fade back in (#489), the hint bar keeps clear of the turn order (#465), a test tidy-up (#491). Your #490 and #492 spotlight fixes are already on main and passed in this run. Two older Continue tests that #492 broke were repointed at the new code.

Tag and publish v3.33.865? Note: the speech-bubble ruling (Text Size hold on floating text) still applies to #484/#488.

**Hold (09:35Z):** do not tag .865 yet. cowir-adhoc found a 200% text-size regression on it: the battle command menu moves onto the left-side panels (enemies, log, turn order) and two of its items are cut off. Cause: #465 (hint bar). cowir-battle is fixing it forward; the fix will go in .866, and I will ask you to tag .866 instead.

