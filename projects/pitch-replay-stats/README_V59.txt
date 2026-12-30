Pitch Replay Stats v59, Dec 30 2026

Veo parity cycle run 2. Honest result: ball detection improved on
one real Veo clip, still not Veo parity.

What changed:
- Ball candidates are now collected at near native resolution
  (up to 1600 px wide) instead of only at the 960 px processing
  width, where the ball is about 4 px wide and vanishes.
- On real Veo footage the ball is light grey, not white. Only its
  top half passes a bright threshold, so the strict detector saw a
  wide, half height blob and rejected it. The new candidate pass
  uses a lower brightness floor, accepts that shape, and requires
  an almost all grass surround, which socks, shoes, and line
  fragments rarely have.
- Candidates are linked across frames by a smooth path search
  that allows gaps of up to three sampled frames. Isolated
  candidates and paths shorter than three frames are dropped.
  Gap frames stay empty: no ball position is invented.
- One more wrong test expectation fixed: total step distance
  585.0 m (mean 3.0 m over 195 pairs), not 595.0.

Real footage benchmark, same clip and landmarks as v58:
- 10 second Veo clip, 50 sampled frames at 5 fps.
- Before: ball coverage 0 percent, 0 of 50 frames.
- After: ball coverage 18 percent, 9 of 50 frames, one linked
  path from 5.8 s to 7.6 s.
- Visually checked against the clip: 8 of the 9 linked positions
  sit on the ball as it rolls; the 6.4 s point is off the ball.
- Player tracking unchanged: 18.2 players per frame including
  interpolated entries, 29 tracks, 44 segments, 87.6 percent
  within span coverage.
- Tests: 122 passed, including a new ball linking test.

Still missing versus Veo Analytics:
- Ball coverage is 18 percent on this clip, far from full match
  ball tracking. The ball is held for a throw in early in the
  clip and occluded in a crowd later; both still fail.
- Pass and possession stats need much higher ball coverage
  before they mean anything on Veo footage.
- No automatic goals, shots, fouls, corners, tackles, dribbles,
  or assists. Defensive actions are manual tags only.
- Identity accuracy across a full match is unproven.
- Next cycle: extend ball path through occlusion with player
  proximity gating, then human checked event accuracy.
