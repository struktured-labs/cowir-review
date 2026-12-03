---
title: 'Tag and publish v3.33.863?'
lane: 'main'
date: 2026-12-02
time: '7:01 PM ET'
ref: ''
status: needs-decision
ask: 'OK to tag v3.33.863-alpha on 3add2399f (green, 0 failing)? It ships with .862. Web is still blocked on the size limit until you pick the audio cut, (b)+(d) fits; desktop can go either way.'
---

v3.33.863-alpha

What's new for players:
- Dragons face the party in every frame of their attacks.
- A party member's speech bubble no longer covers an enemy's name tag.
- The L2/R2 triggers switch the party member on every member screen; L1/R1 keep their old jobs.
- The mouse wheel scrolls the last long lists that ignored it.
- The autogrind dashboard makes room at large text sizes; grid cells hold their longest word.
- A quest giver placed by name still hears that its quest ended.
- Boss strategy and party lines accept looser LLM answers (a posture in its own words or case still counts).

Behind the scenes: interaction logs name their target; tooling for dropping a queued fold, reporting killed runs, and naming who holds the test box.

gated: 3add2399fb8c240c12ec133846cde35b10ef133b scripts=3476 tests=19758 passing=19756 failing=0

