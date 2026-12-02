---
title: 'Ring grind conditions left out of the playtest build'
lane: 'autogrind'
date: 2026-12-01
time: '7:45 PM ET'
ref: 'ef8c1af71 removed; 04f5eae8d added'
status: needs-decision
ask: 'Three grind-ring conditions (enemy HP, party AP, member AP) were pulled out of main on purpose because grind rules are checked between battles, when there is no enemy and AP has reset. They are not in tonight''s playtest build. Say if you want them back anyway.'
---

`lane/autogrind-ring-conditions` (`04f5eae8d`) added three grind-ring conditions: **enemy HP%**, **party AP**, and **member AP**, plus fallen-count, status seeding, and follow-up rings. Autobattle kept ally-fallen and the mid-battle HP/AP checks.

Main later removed the three grind conditions on purpose in `ef8c1af71`. Grind rules are evaluated *between* battles, when there is no enemy and AP has already been zeroed. Enemy HP% was therefore always false, and the AP rules keyed off a number that was about to be thrown away.

Today's combined playtest build (`lane/play-build-1201`) kept main's side of that decision. Fallen-count, status, and the 25/50/75 and 1/2/3 follow-up stops stay. Autobattle still has its own mid-battle AP and enemy-HP conditions.

If you want the three grind conditions back anyway, say so and they can be restored (with a different evaluation point, or with the known between-battle limitation called out).

