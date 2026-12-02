---
title: 'Should Tempo, Arbiter and Curator wait for the Rat King (#406)?'
lane: 'story'
date: 2026-12-02
time: '12:17 AM ET'
ref: 'PR #453'
status: needs-decision
ask: 'A new game can walk into three W1 Masterite boss fights before their quests exist. Gate them on the Rat King like the Warden (PR #453, draft), or keep them as an early danger?'
---

## Before (main today)
On a brand-new game, walking north into **Eldertree** puts the party in an escape-disabled fight with **Tempo of the Hunt**, an L7 Masterite, at opening stats (issue #406; the playtest bot lost 31 times in a row). **Arbiter** (Grimhollow) and **Curator** (Ironhaven) can be met the same way. Only Sandrift's **Warden** waits for the Rat King.

Each of the three is the boss of a village quest, and those quests are only offered after the Rat King. So today you can stumble into the boss before the village ever asks you to look for it.

(The other half of #406, Retry looping with no save, is already fixed on main: Game Over offers Title.)

## After (draft PR #453, not merged)
Tempo, Arbiter and Curator wait for the Rat King exactly like the Warden. Before it they aren't there; after it, nothing changes. No text, stats or encounter changes. A new test keeps any Masterite from being reachable before the quest it belongs to.

## The choice
- **A: gate all three on the Rat King** (PR #453 as is).
- **B: keep them reachable early** as a deliberate "too strong, come back later" danger, and leave it at main's Game Over fix.
- **C: something else** (e.g. a warning before the fight, or an escapable first meeting).

