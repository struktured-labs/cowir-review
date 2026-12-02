---
title: 'How much a boss''s stance raises its big attack (Pyrroth, Rat King)'
lane: 'ai'
date: 2026-12-01
time: '7:48 PM ET'
ref: 'a69d53bca'
status: needs-decision
ask: 'Pyrroth: should all three magma stances raise the glow-turn odds, or only Eruption? Rat King: should a stance raise Royal Flush''s odds, or keep it at its fixed rare rate?'
---

# How much a boss's stance raises its big attack

**Shipped in .861:** Pyrroth's Magma Eruption is a big attack with a warning. On a "glow turn" the cave floor glows, and the next turn it erupts. Each boss turn it starts winding up with a 35% chance.

When the AI (or the scripted fallback) picks one of Pyrroth's stances, that stance can lean toward an ability. A stance that leans toward Magma Eruption now raises the wind-up chance by its lean:

| Stance | Wind-up chance |
|---|---|
| no stance / any other stance | 35% |
| Scorch (leans fire breath, a little magma) | ~45% |
| Ember Judge | ~52% |
| Eruption | ~52% |

## Decision 1: Pyrroth
Should all three magma stances raise the glow turn, or **only Eruption**? If only Eruption, Scorch and Ember Judge go back to 35%. It's a one-line data change either way.

## Decision 2: the Cave Rat King
The Rat King's Royal Flush works the same way (30% below half HP, at most twice a fight). You asked for it to be **rare**. Right now none of his stances leans toward it, so the AI can't make it more frequent. Should one stance (for example his "aggress" stance) raise it like Pyrroth's Eruption, or should it stay at its fixed rare rate?

Until you rule, nothing changes: Pyrroth stays as shipped and the Rat King stays fixed.

