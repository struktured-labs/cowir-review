---
title: 'Theater: 15 scenes players see can never be replayed'
lane: 'cutscenes'
date: 2026-12-03
time: '12:45 AM ET'
ref: 'src/ui/CutsceneGallery.gd'
status: needs-decision
ask: 'Should the Theater list the 4 Masterite encounters and 11 village introductions players have already seen? Recommended: yes to both, guidance chats stay out (Party Chat replays them).'
---

**The Theater can't replay 15 scenes players do see.** It drops any scene whose id contains `encounter`, `npcs` or `guidance`, and the code calls them "barks". On main today, nearly all of them play:

| Scenes | How a player meets them | Can they rewatch it anywhere? |
|---|---|---|
| 4 Masterite encounters ("The Arbiter of Steel", "The Curator of the Flame", "The Tempo of the Hunt", "The Warden of the Old Guard"): titled, letterboxed, with music | talking to that NPC in Grimhollow, Ironhaven and Eldertree, and at the Tally Wall | **No** |
| 11 village introductions (Harmonia, Eldertree, Frosthold, Maple Heights, Brasston, Rivet Row, Node Prime, Vertex, …) | first time you enter the village (you said "wire all six" on 10-12) | **No** |
| 8 guidance chats | the Party Chat menu | Yes, from Party Chat |
| Oak Street introduction | nothing plays it (Oak Street has no map) | n/a |

The Theater lists only scenes you've already seen (the rest show as locked rows), so letting scenes in spoils nothing.

**My recommendation:** let the 4 Masterite encounters and the 11 village introductions in. Keep the guidance chats out, since Party Chat already replays them, and keep Oak Street out, since nothing plays it. The change replaces the name-fragment filter with an explicit list of what's left out and why. The guard `test_every_theater_exclusion_is_declared_regression` already holds that list.

**Your options:**
1. **As recommended:** encounters and village introductions in; guidance chats and Oak Street out.
2. **Everything you've seen goes in,** guidance chats included (Oak Street stays out).
3. **Leave it as is.**

