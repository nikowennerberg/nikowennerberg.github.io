Pitch Replay Stats v73, Jan 1 2027

Veo parity cycle run 16. Honest result: a ball chain
inside a bracketed gap is now recovered on two real Veo
clips, four points on the second clip and five on the
third. Still not Veo parity.

What changed:
- Gap chain rescue after linking, bridging, extension,
  the fast segment rescue, and the dim chain rescue. On
  the second clip the accepted ball ended at 459,246 at
  5.0 s, was kicked left to dim candidates at 393,261
  and 403,262, dribbled back right through 423,259 and
  a dim 452,259, hid behind players for one frame, and
  the next accepted point was 491,256 at 6.2 s. The
  bracket bridge cannot take that gap: it only accepts
  candidates near the straight line between the anchors,
  and this ball sat up to 71 px off that line, so only
  one frame qualified. The left anchor itself only
  exists after the fast segment rescue, which runs after
  bridging. The dim chain rescue cannot take it either:
  it needs at least six picks in eleven empty frames
  after a segment end, and this gap is five frames
  closed by the next segment.
- The rescue is anchored at both ends and narrow: a gap
  of three to six missing frames between accepted
  points, a chain filling all but at most one missing
  frame with at least three picks and at least two dim
  picks, mean grass surround at least 0.80 (this chain
  0.83), path at least 100 px (this chain 166 px), at
  least one pick 30 px or more off the anchor line so
  it never duplicates the bridge with weaker evidence,
  first step at most 70 px for the kick, later steps at
  most 45 px per sampled frame, mean velocity change at
  most 35 with no single change over 95, so one kick
  reversal (77 here) is allowed but a zigzag chain is
  not. Simulated on captured candidates first: benchmark
  clip unchanged, second clip gained exactly the four
  gap points, third clip gained five points.
- On the third clip the same rescue recovered 5.8 to
  6.6 s, where the ball rolled right through 450,277
  and a dim 484,263, then was kicked upfield in the air
  through 512,249, 521,221, and a dim 511,204 toward
  the next accepted point. The last two points map off
  the pitch under the ground homography, so they keep
  their real image positions with pitch position clipped
  and flagged approximate, like airborne points. The
  following accepted anchor at 6.8 s still maps off
  pitch and is still dropped, and 7.0 s is still
  missing.

Real footage benchmark, same clips and landmarks as v58
to v72:
- Benchmark clip: ball coverage unchanged at 96
  percent, 48 of 50 frames, point for point identical
  to v72. Gaps at 8.0 and 9.8 s remain.
- Second clip: ball points rose from 24 to 28 of 55.
  The four new points at 5.2 to 5.8 s are overlay
  checked on the ball kicked left and dribbled back
  right, all mapping on pitch. The first 4.6 s still
  has no ball, and 6.0, 8.4, 9.0, and 10.8 s are still
  missing.
- Third clip: ball points rose from 79 to 84 of 175.
  The five new points at 5.8 to 6.6 s are overlay
  checked on the ball rolling right then kicked upfield
  in the air, two flagged approximate. Identity on that
  clip is still unproven.
- Tests: 145 passed, including a new gap chain rescue
  test covering the recovered chain, the hidden frame
  staying empty, low grass surround rejection, a near
  line chain staying with the bridge, no right anchor,
  and too few picks. The v57 direction reversal
  failure, fixed in v58, still does not reproduce.

Still missing versus Veo Analytics:
- Real ball coverage on the second clip is 28 of 55
  frames, and five of those pitch positions are clipped
  and flagged. The first 4.6 s still has no ball.
- Camera compensation drift maps a rolling ball off
  the pitch on the second clip. Pitch positions there
  are not trustworthy yet.
- Ball coverage is 96 percent on the benchmark clip
  but identity on the third real clip is unproven. One
  clip at 96 percent is not a full match result.
- No automatic goals, shots, fouls, corners, tackles,
  dribbles, or assists. Defensive actions are manual
  tags only.
- Identity accuracy across a full match is unproven.
- Next cycle: the missing ball before 4.6 s on the
  second clip, or the camera compensation drift, then
  human checked event accuracy.
