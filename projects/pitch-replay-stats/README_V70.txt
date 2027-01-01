Pitch Replay Stats v70, Jan 1 2027

Veo parity cycle run 13. Honest result: the two shoe
points v69 still reported as the ball on the second
real Veo clip are gone, replaced by the real settled
ball in those frames. Still not Veo parity.

What changed:
- Teleport audit on the merged on pitch ball points.
  On the second clip the settled ball was accepted at
  510,261 and 506,263 in consecutive sampled frames
  with a bright shoe at 316,340 reported between them,
  and the same shape again at 8.0 s. No ball moves
  about 200 px in one sampled frame and back the next
  while its neighbours sit within 30 px of each other,
  so a single frame point at least 100 px from both
  settled neighbours is now replaced by the best
  candidate near the neighbour midpoint, or dropped to
  no ball when none sits there. The real ball in both
  shoe frames was a dim candidate the linker cannot
  use, within 3 px of the midpoint.
- The audit runs on the merged points the user sees,
  not the linked list. Auditing the linked list was
  simulated first and rejected: it still holds off
  pitch points the merge drops, and on the third clip
  it churned ten points where clutter segments
  interleave frame by frame. Neighbour checks use the
  original points so the audit never cascades, and a
  fast ball is safe because its neighbours are far
  apart. The fastest genuine step on the benchmark
  clip is 47 px, well under the 100 px floor.

Real footage benchmark, same clips and landmarks as v58
to v69:
- Benchmark clip: ball coverage unchanged at 96
  percent, 48 of 50 frames, point for point identical
  to v69. Gaps at 8.0 and 9.8 s remain.
- Second clip: ball points unchanged at 13 of 55, and
  both changed frames are the shoe points at 7.4 and
  8.0 s becoming the real settled ball, overlay checked
  at the crowd feet with the shoe visible on the blue
  player at the left. Real ball points there rose from
  11 to 13 of 55, false points fell from 2 to 0 in the
  frames reported. The throw in flight before 6.2 s is
  still missed, so most of that clip still has no ball.
- Third clip: ball points unchanged at 79 of 175, two
  points changed, both left edge clutter at 22.6 and
  32.6 s replaced by candidates near contesting
  players in the far half, overlay checked and
  consistent with the real ball. Identity on that clip
  is still unproven, so this is reported as false
  points removed, not accuracy proven.
- Tests: 142 passed, including a new teleport audit
  test covering midpoint replacement, the no candidate
  drop, flight, segment boundary, and unsettled
  neighbour cases. The v57 direction reversal failure,
  fixed in v58, still does not reproduce.

Still missing versus Veo Analytics:
- The throw in flight on the second clip is missed and
  real ball coverage there is 13 of 55 frames. Air
  candidates exist at 1.0 and 2.4 s only, so the flight
  has almost no candidate evidence to link.
- Ball coverage is 96 percent on the benchmark clip
  but identity on the third real clip is unproven. One
  clip at 96 percent is not a full match result.
- No automatic goals, shots, fouls, corners, tackles,
  dribbles, or assists. Defensive actions are manual
  tags only.
- Identity accuracy across a full match is unproven.
- Next cycle: the missed throw in flight on the second
  clip, then human checked event accuracy.
