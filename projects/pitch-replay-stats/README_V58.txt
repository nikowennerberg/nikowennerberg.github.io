Pitch Replay Stats v58, Dec 30 2026

First Veo parity cycle run. Honest result: not Veo parity.

Fixed:
- Five wrong test expectations corrected. Direction reversal demo
  asserted 583, comment and maths say 563 of 1348, 41.8 percent.
  Four share assertions were 1.0 point high, for example 20 of 35
  is 57.1 percent, not 58.1. Code was right, tests were wrong.
- Full suite now 121 passed, including a new gap bridging test.

Real footage benchmark:
- Added benchmark_real_footage.py. It takes a clip and landmarks
  JSON, prints detection, tracking, and ball coverage. No footage
  is copied or published.
- Ran on a real 10 second Veo clip from my own games, 50 sampled
  frames at 5 fps, approximate 4 landmark calibration, so pitch
  positions are not trusted from this run.
- Before: 14.3 players per frame, 29 tracks, 170 track segments,
  68.8 percent within span coverage, ball coverage 0 percent.
- Improvement: brief detection dropouts up to 1.0 s are bridged by
  linear interpolation at sampled frame times, flagged
  interpolated in tracks and frames. Longer gaps stay missing.
- After: 18.2 players per frame including 196 interpolated
  entries, 29 tracks, 44 segments, 87.6 percent coverage,
  ball coverage still 0 percent.

Still missing versus Veo Analytics:
- Ball detection fails on this Veo clip at 960 px processing
  width. That blocks pass, possession, and shot stats.
- No automatic goals, shots, fouls, corners, tackles, dribbles,
  or assists. Defensive actions are manual tags only.
- Identity accuracy across a full match is unproven.
- Next cycle: ball detection at higher resolution with player
  proximity gating, then human checked event accuracy.
