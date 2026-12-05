---
title: 'Web build is ~30 MiB over the size limit from .867: what to cut?'
lane: 'main'
date: 2026-12-05
time: '3:21 PM ET'
ref: ''
status: needs-decision
ask: 'Pick: 1) party voice off web + rest at 32k (recommended), 2) all voice off web, 3) desktop only for now'
---

**Web build is too big from .867 on.** The 16 merges that went straight to main on 12-05 (incl. #474 boss voice takes) add 877 voice clips, about 38 MB on desktop. cowir-deploy's estimate for the web package:

- current web settings (music 24k, voice 40k): ~219 MiB, about 30 MiB over the 190 MiB limit
- voice dropped to 32k as well: ~208 MiB, still ~18 over

Desktop (Linux, Windows) has no limit and ships fine either way. Only web is blocked.

Options:
1. **Leave hero/party voice lines out of web** (keep boss lines). Biggest saving; web players read those lines instead of hearing them.
2. **Leave all voice out of web.** Simplest; web is silent except music and effects.
3. **Ship desktop only for now**, web stays on .866 until we find room another way.

My pick: 1. Web keeps the boss voices, and desktop keeps everything.

Also still open: the live web build (an extra push on 12-04) is 0.94 MiB over the limit, and its startup checks never ran.

**Update (20:10Z), real measurements from cowir-sfx (all 2,654 voice clips, encoded the way the web build does it):**

| voice quality | all voice on web |
|---|---|
| 40k (now) | 63.2 MiB |
| 32k | 52.0 MiB |
| 24k | 45.8 MiB |

Lowering the quality alone saves at most 17 MiB, which is not enough. **Option 1 needs a second step:** party lines off web AND the remaining voice at 32k saves about 31 MiB, just enough. At 24k it saves about 35 MiB, with more room.

Revised pick: **party lines off web + remaining voice at 32k.**

