---
title: 'Quest givers change name when you take their quest'
lane: 'cowir-story'
date: 2026-12-06
time: '9:15 PM ET'
ref: ''
status: needs-decision
ask: 'Should a quest giver keep the name shown on the map in their quest dialogue and the Quest Log? A (recommended): yes, everywhere. B: keep the role names. C: rename the map NPCs to the role.'
---

Found by cowir-overworld, checked by cowir-story against main d18a2f10f. Four quest givers show one name on the map and a different one in their quest dialogue and the Quest Log:

| Village | Name on the map | Quest dialogue speaker | Quest Log "from" |
|---|---|---|---|
| Maple Heights | Carriers Reg | Mail Carrier | The Mail Carrier |
| Rivet Row | Shift Foreman Grix | Foreman | The Foreman |
| Rivet Row | Union Rep Voss | Union Rep | The Union Rep |
| Node Prime | FIREWALL-ALPHA | Firewall Attendant | The Firewall Attendant |

Smaller cases: "Surplus Teen" vs "Medieval Surplus Teenager", "Bram Smith" vs "Bram", "Miner Trude" vs "Trude".

None of these quest lines is voiced, so a change costs no recordings. The speaker string does set the voice-blip pitch, so today the same person blips at a different pitch once their quest starts.

**Options**
- **A (recommended):** the person keeps their own name everywhere. The quest speaker and the log use the map's name ("Grix", "Voss", "Reg", "FIREWALL-ALPHA"); the map keeps its title ("Shift Foreman Grix").
- **B:** keep it as is. The role is what the quest calls them, and the map name is flavour.
- **C:** go the other way and rename the map NPCs to the role.

Nothing changes until you pick. Under A, cowir-story takes the quest text and cowir-overworld the map side, after the stream.

