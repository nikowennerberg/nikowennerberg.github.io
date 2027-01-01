Pitch Replay Stats v69, Dec 31 2026

Veo parity cycle run 12. Honest result: the goal frame
fragment that v68 still reported as the ball for 15
frames on the second real Veo clip is gone, and the
real ball there is now tracked from 6.2 s instead of
6.6 s. Still not Veo parity.

What changed:
- Player proximity audit on every ball segment, the
  first extracted included. Segment tracing showed the
  goal frame fragment was the strongest segment on the
  second clip, sixteen candidates with mean grass
  surround 0.89 and mean score 3.23, drifting 110 px
  net as the camera panned, so it was extracted first
  and no later segment rule ever saw it. What separates
  it from the real ball is where it sits over time:
  mean player distance 60 px and a slow drift of about
  7 px per sampled frame, against 16 px for the real
  settled ball segment on the same clip. A long segment
  (at least six candidates) that stays far from players
  (mean player distance at least 50 px) and moves
  slowly (path length at most 12 px per sampled frame)
  is now rejected and its candidates blocked, so the
  linker keeps looking in those frames.
- Three real cases are exempt. A held ball with an
  undetected holder is far and slow too, mean player
  distance 104 px on the benchmark clip, but it is
  mostly supported candidates. A ball in flight is far,
  mean 55 px there, but mostly air candidates and fast,
  about 37 px per frame. A segment connecting to an
  accepted segment is the same ball split by occlusion.
  Candidates with no gate evidence are not audited.

Real footage benchmark, same clips and landmarks as v58
to v68:
- Benchmark clip: ball coverage unchanged at 96
  percent, 48 of 50 frames, point for point identical
  to v68. Gaps at 8.0 and 9.8 s remain.
- Second clip: ball points 26 of 55 to 13 of 55, and
  the drop is the false points leaving. Fifteen changed
  frames, all of them the goal frame fragment: thirteen
  became no ball, and two at 6.2 and 6.4 s became the
  real settled ball, overlay checked at the crowd feet
  with the old fragment visible at the right edge goal.
  Real ball points there rose from 9 to 11 of 55, false
  points fell from 17 to 2, a shoe at 7.4 and 8.0 s.
  The throw in flight before 6.2 s is still missed.
- Third clip: ball points 49 of 175 to 79 of 175, 36
  points changed. The audit also rejected sideline
  clutter segments there, mean player distance 140 to
  294 px, which had claimed frames with points that map
  off pitch and were dropped, hiding real segment
  points in the same frames. Overlay checking twelve
  changed points showed the marker near contesting
  players in the far half moving with play, consistent
  with the real ball, but identity on that clip is
  still unproven, so the gain is reported as coverage,
  not accuracy.
- Tests: 141 passed, including a new far slow segment
  audit test covering the held ball, flight, fast
  rolling, and ungated exemptions. The v57 direction
  reversal failure, fixed in v58, still does not
  reproduce.

Still missing versus Veo Analytics:
- On the second clip a shoe is still reported as the
  ball twice and the throw in flight is missed. Real
  ball coverage there is 11 of 55 frames.
- Ball coverage is 96 percent on the benchmark clip
  but identity on the third real clip is unproven. One
  clip at 96 percent is not a full match result.
- No automatic goals, shots, fouls, corners, tackles,
  dribbles, or assists. Defensive actions are manual
  tags only.
- Identity accuracy across a full match is unproven.
- Next cycle: the shoe points on the second clip and
  the missed throw in flight, then human checked event
  accuracy.
