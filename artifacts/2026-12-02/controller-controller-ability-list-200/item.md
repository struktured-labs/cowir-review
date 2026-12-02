---
title: 'Battle Ability list at 200%: where should it get room?'
lane: 'controller'
date: 2026-12-02
time: '3:00 AM ET'
ref: '#428'
status: needs-decision
ask: 'Pick A (list covers the enemy panel at 200%), B (rows grow to 3-4 lines) or C (narrower command menu) for shape (d) at 200% Text Size.'
---

## The battle Ability list at 200% Text Size: where should it get room?

Your Ability list ruling (shape **(d)**: the list stops before the command menu's text, and a long name wraps instead of being cut) works at 80–150%. At **200%** it can't fit.

**The numbers (Fighter's full kit, measured in a test run on 2026-12-02):**
- The list has to sit between the enemy panel (right edge at 216 px) and the command menu's text (496 px), which leaves about **274 px for the whole list** and a **99 px column for names**.
- In the pixel face at 200%, each letter is about 3x its 100% size. "Power Strike >" needs **4 lines**, "Cleave [AoE] ~3 total" needs **6**, and every row wraps. A row holds 2 lines.
- That room was sized before the 11-30 pixel-face switch made 200% text larger.

**Options:**
- **A. The list covers the enemy panel at 200%** (recommended). It starts at the screen's left margin instead of after the enemy panel, which gives it roughly 200 px more and lets most names fit in 1–2 lines. The enemy panel is information only while you pick an ability, and the target list that follows brings the enemies back.
- **B. Rows grow to 3–4 lines at 200%.** Every name stays whole, but fewer abilities show at once and the list scrolls more.
- **C. The command menu gets narrower at 200%,** so the list gets the room. The command menu already narrows to the room left of the character choosing (.861), so this would squeeze it further.

**What waits on this:** draft PR #428 (shape (d) and three wheel-scroll lists). Your L2/R2 ruling was split out to #466 so it doesn't wait.

