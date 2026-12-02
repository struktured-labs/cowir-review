---
title: 'Tag and publish v3.33.862?'
lane: 'main'
date: 2026-12-02
time: '12:42 PM ET'
ref: 'dcd0cccda'
status: needs-decision
ask: 'OK to tag v3.33.862-alpha on dcd0cccda and hand it to deploy? (Web size: still needs your voice/music pick from the earlier card.)'
---

The full test run passed on dcd0cccda (now main). Every test file ran this time: the first run skipped two, which I fixed and re-ran. Draft release notes:

- The Infernal Grotto goes deeper: six floors, mazes on 3-5, braziers you light and carry a flame from (a carried flame crusts lava into a walkable path), levers that open other floors, a Big Key for every great door, and the Ember Warden holding the last stair with his own sheet, theme and voiced lines. Braziers, the Big Key, great doors and timed gates have their own sounds. (overworld, sfx, sprites, battle, story)
- Dungeon plates, key doors, mirrors and braziers no longer raise a physics error when they change the floor (his 11-30 Infernal Grotto log). (overworld)
- A sign or lore stone keeps you in place for as long as it is open; before, you could walk off after 10 seconds with the panel still up. (overworld)
- Boss music: at the Curator, Arbiter and Tempo fights in World 1, the boss theme carries from the intro into the battle instead of cutting to the village music and restarting. (music)
- A boss's phase-change, automation, steal and counter taunts are spoken aloud when they have a recording, not only shown in a bubble. (sfx)
- The Cleric and the Bard flinch with Leo's own hit animations (his Nov 29 drop), in his timing. (sprites)
- Party panel in battle: with five members, every MP number shows whole in its bar at the default text size. (battle)
- Field menu: when the party outgrows the PARTY panel, a line under the cards says how many members are out of sight ("▼ 2 more"). (controller)
- Autobattle editor: the character card no longer overlaps itself or the rules at any text size. Autogrind console: at large text sizes the hint strip no longer covers the rule grid. (autogrind)
- Save screen: filled slots no longer push HP numbers below the slot, run names into jobs, or run "Quick Save" into the story line; at large text sizes the list scrolls and keeps the picked slot in view. New Game: the control hints stay inside the panel at 80-150%. (adhoc)
- Story: Brigadier Flux mentions his old colleague being found once you have found Hartwick; Flux wears his own face at Orrery's letter turn-in; Bram's dialogue box keeps its colours through his shield scene; two long World 5 notes and one World 4 narration read in separate boxes instead of breaking pages mid-sentence. (story, cutscenes)
- Pyrroth shows his hand before the fight: his intro glow matches what the battle's charge log says, and he now has his own voice for his signature moves and three new postures, his own impact, brand sear, rage roar and intro rumble, and a floor rumble for Magma Eruption. Ember Brand on a hero has its own status sound. (cutscenes, sfx, battle)
- Music: the ghost battle theme is redone (Haunted Pulse; the old Phantom Waltz is kept), and the Elder Mushroom gets its own boss theme, Spore Funk. (music)
- The party can pop up where it stands for a scene, so the first chest and the stair puzzle play in place instead of on a separate stage. (cutscenes)
- Every enemy now faces the party: which way each monster sheet is drawn is declared and checked, so none fights backwards. (battle, sprites)
- Whispering Cave is mostly rats now. (battle)
- Victory screen: the EXP bar ticks in steps sized to how much you gained. (adhoc)
- A dialogue choice is no longer picked by the same press that closed the line before it. (adhoc)
- Battle: the command menu narrows to fit the room left beside the character choosing. (battle)
- Snary calls himself Prince Snary in his fallback lines, and his answers read as whole sentences. (story)
- The Snary companion scenes are approved and no longer marked draft (struktured, Dec 1).
- Tests and tools: a font test no longer leaves the old reading face behind for later tests; a lint keeps get_meta(key, null) out of the game; the release gate names every failing test; the voice level tool handles an Advance bark. (adhoc, battle, main, sfx)
Gate: Scripts 3462 == authored 3462 · Tests 19691 · Passing 19689 · Failing 0 · Risky/Pending 2 · 2906s · publish-static ALL-OK.


