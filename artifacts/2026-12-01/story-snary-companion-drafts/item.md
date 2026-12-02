---
title: 'Three Snary companion scenes still marked DRAFT'
lane: 'story'
date: 2026-12-01
time: '7:45 PM ET'
ref: '39d228790 (hold: strike DRAFT labels only)'
status: needs-decision
ask: 'These three wired World 1 Prince Snary scenes still open with a DRAFT label, and that is one of the holds on tagging .861. Approve the lines as-is so the hold commit can land, or say what to rewrite. File paths: data/cutscenes/world1_companion_join.json, world1_chat_companion_loyal.json, and world1_chat_companion_stitches.json. A separate older draft in world1_mordaine_secondary_unlock.json is not part of this ask.'
---

These three World 1 Prince Snary scenes are already wired in main, but their descriptions still open with `DRAFT (cowir-story, needs struktured's ruling)`. That marker is one of the holds on tagging `.861`. A hold commit already exists that only strikes the DRAFT labels (no line, step, id, or trigger changes) and should land only on your yes: `39d228790`.

A separate, older draft remains in `data/cutscenes/world1_mordaine_secondary_unlock.json` ("DRAFT text pending Carmelo's ruling", shipped since v3.33.764). That is a different ruling and is not part of this ask.

Please approve the lines as-is, or say what to rewrite.

## 1. Snary (join)

`data/cutscenes/world1_companion_join.json`

After the Rat King, a small stitched dragon-goblin joins at a W1 dragon cave. The party tells him to his face that he will betray them, and takes him anyway. The joke is total indifference. Staging is still flat (cowir-cutscenes): the party answers him at once; dead air only after his boasts.

- **Snary:** Halt, mortals. You stand before Prince Snary, Last Ember of the Sky Lords.
- **Snary:** I shall join you. As a guide. A loyal guide. The most loyal.
- **Fighter:** You're going to betray us.
- **Snary:** Prince Snary would never.
- **Rogue:** World 4, probably. Bring snacks.
- **Mage:** Can he carry the potions until then?
- **Cleric:** I don't see why not.
- **Snary:** I do not think you heard me. I said never.
- **Bard:** We heard you. We just don't mind.
- **Snary:** Slimes drop potions. Three times in ten. Do not ask how I know. Prince Snary is ancient.
- **Fighter:** See? Useful. Right up until he isn't.
- **Snary:** Prince Snary is useful forever.
- **Rogue:** Forever ends in World 4. Keep up.
- **Fighter:** Can you fight?
- **Snary:** I will guard the rear. From behind you. Strategically.
- **Mage:** That's also where you'll stab us from. Efficient.

Narration: He does not take orders. He follows rules, if someone writes them for him. The party agrees to write him good ones. It will make the boss fight more fun.

## 2. The Most Loyal

`data/cutscenes/world1_chat_companion_loyal.json`

Party chat: the party plans the betrayal's boss fight in front of him, out loud and bored. He protests; nobody cares.

- **Snary:** Prince Snary wishes it known that he is completely loyal.
- **Fighter:** Sure.
- **Rogue:** When you turn on us, do it after a save point. Common courtesy.
- **Snary:** There will be no turning.
- **Cleric:** Should we give him easy rules so the fight's short, or good rules so it's a fight?
- **Bard:** Good rules. If we're going to be betrayed, I want it to be well written.
- **Mage:** Put Cower on top. Then he hides from us in his own boss fight.
- **Snary:** I am standing right here.
- **Fighter:** We know. That's why we're saying it to you.
- **Snary:** Prince Snary is deeply hurt. Prince Snary will guide you anyway.
- **Rogue:** See, that's why we keep him.

## 3. The Stitches

`data/cutscenes/world1_chat_companion_stitches.json`

Party chat: the seam on Snary's neck, his nine hit points, and the betrayal, all discussed at normal volume.

- **Cleric:** The stitching on your neck. Does it hurt?
- **Snary:** A battle wound. The battle was enormous. Prince Snary won it by leaving.
- **Rogue:** Someone sewed a traitor together and mailed him to us. That's what the stitches are.
- **Snary:** Rude. Accurate in no way.
- **Fighter:** You have nine hit points.
- **Snary:** Nine dragon hit points. That is like ninety of yours.
- **Mage:** Good. Easier when it's time.
- **Bard:** You were right about the slimes. Wrong about the king, the river, the moon and your own birthday.
- **Snary:** Four out of five is a dragon's average.
- **Bard:** Betrayal's the only prediction anyone's made about you that we'd bet on.
- **Snary:** Prince Snary would never.
- **Bard:** You keep saying that.

