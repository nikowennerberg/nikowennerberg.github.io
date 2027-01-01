Pitch Replay Stats v68, Dec 31 2026

Veo parity cycle run 11. Honest result: the real ball on
the second real Veo clip is now tracked for part of the
clip, 9 real ball points where v67 had none, while 17
false points remain there. Still not Veo parity.

What changed:
- Settled ball segment exemption. Segment extraction
  tracing on the second clip showed the real ball segment
  was found, nine strong candidates from 6.2 to 8.8 s as
  the ball settled at feet in a crowd, then rejected
  whole by the later segment displacement rule because
  its net displacement was only 41 px, and its candidates
  were blocked for good. A long segment (at least six
  candidates) of strong candidates (mean grass surround
  at least 0.85) staying near players (mean player
  distance at most 30 px from the gate) is now exempt
  from the displacement rule, like the supported held
  segment. A marking segment far from players still
  fails, and candidates with no gate evidence get no
  exemption.
- Segment density precedence. Frame conflicts between
  accepted segments went to whichever segment was
  extracted last, so once the settled ball segment was
  accepted a weaker shoe segment overwrote it frame by
  frame. Conflicts now go to the segment with the higher
  value per candidate, its evidence density. Extraction
  order by total value favours long segments, so neither
  first nor last is the right rule on its own.
- Dim single frame bridge. A ball at feet alternates
  normal and dim candidates frame to frame. One missing
  frame between near identical accepted points now
  bridges from a dim candidate, which already requires
  grass surround at least 0.80, as it already did from
  held and weak shapes. A normal shape repeating
  fragment there is still rejected.

Real footage benchmark, same clips and landmarks as v58
to v67:
- Benchmark clip: ball coverage unchanged at 96
  percent, 48 of 50 frames, point for point identical
  to v67. Gaps at 8.0 and 9.8 s remain.
- Second clip: ball points 20 of 55 to 26 of 55. Nine
  points changed, all to the real ball, overlay checked
  at the crowd feet from 6.6 to 8.8 s, replacing three
  shoe points and filling six gaps. False points fell
  from 20 to 17: a goal frame fragment from 3.6 to
  6.4 s (15 points) and a shoe at 7.4 and 8.0 s remain,
  and the throw in flight before 6.6 s is still missed.
- Third clip: ball points 45 of 175 to 49 of 175, 17
  points changed, identity there is still unproven.
  Overlay checking the changed points was inconclusive
  at contact sheet scale, so no improvement is claimed
  on that clip.
- Tests: 140 passed, including a new settled segment,
  density precedence, and dim bridge test. The v57
  direction reversal failure, fixed in v58, still does
  not reproduce.

Still missing versus Veo Analytics:
- On the second clip the tracker still reports a goal
  frame fragment for 15 frames and a shoe twice, and
  misses the throw in flight. Real ball coverage there
  is 9 of 55 frames.
- Ball coverage is 96 percent on the benchmark clip
  but identity on the third real clip is unproven. One
  clip at 96 percent is not a full match result.
- No automatic goals, shots, fouls, corners, tackles,
  dribbles, or assists. Defensive actions are manual
  tags only.
- Identity accuracy across a full match is unproven.
- Next cycle: audit accepted segments against player
  proximity over time to kill the goal frame segment,
  whose mean player distance is about 65 px against
  about 15 px for the real settled ball, then human
  checked event accuracy.
