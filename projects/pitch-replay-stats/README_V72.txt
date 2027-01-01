Pitch Replay Stats v72, Jan 1 2027

Veo parity cycle run 15. Honest result: a dim ball chain
after a segment end on the second real Veo clip is now
recovered, eight real ball points from 9.2 to 10.6 s.
Still not Veo parity.

What changed:
- Dim chain rescue after linking, bridging, extension,
  and the fast segment rescue. On the second clip the
  accepted segment ended at 531,268 at 8.8 s. The ball
  then rolled left mostly as dim candidates (504,282,
  466,288, 432,294) to 409,301, was kicked back right,
  and rolled on as dim candidates (442,300, 472,299,
  501,299). Six of eight candidates are dim, and dim
  candidates never join the linker, so the two normal
  candidates were isolated singles. Segment end
  extension cannot take it either: it only walks from
  the first and last accepted points, its size caps
  reject the fuller dim blob (about 9 by 7 px), its
  30 px step cap rejects the 31 to 38 px rolling steps,
  and its predicted position walk cannot survive the
  kick reversal.
- The rescue is anchored and narrow: from each accepted
  segment end, the best chain in the next eleven empty
  frames, at least six picks with at least three dim,
  mean grass surround at least 0.85 (this chain 0.86),
  path at least 150 px (this chain 240 px), steps 12 to
  45 px per sampled frame, mean velocity change at most
  20 with no single change over 65, so one kick reversal
  (56 here) is allowed but a zigzag chain is not.
  Simulated on captured candidates first: benchmark and
  third clips unchanged, second clip gained exactly the
  eight ball points.
- Five of the eight rescued points map off the pitch
  under the tracked homography (mapped pitch x falls
  from 9.1 to 0.9 over the preceding second as the
  camera pans), so they keep their real image positions
  with pitch position clipped and flagged approximate,
  like airborne points. Their pitch positions are not
  proven. That mapping drift is a camera compensation
  failure still to fix.

Real footage benchmark, same clips and landmarks as v58
to v71:
- Benchmark clip: ball coverage unchanged at 96
  percent, 48 of 50 frames, point for point identical
  to v71. Gaps at 8.0 and 9.8 s remain.
- Second clip: ball points rose from 16 to 24 of 55.
  The eight new points at 9.2 to 10.6 s are overlay
  checked on the ball rolling left, kicked back right,
  and rolling on. Five are flagged approximate because
  they map off pitch. The first 4.6 s still has no
  ball, and 9.0 and 10.8 s are still missing.
- Third clip: ball points unchanged at 79 of 175,
  point for point identical to v71. Identity on that
  clip is still unproven.
- Tests: 144 passed, including a new dim chain rescue
  test covering the recovered chain, the skipped frame
  staying empty, low grass surround rejection, a short
  chain, and no anchor. The v57 direction reversal
  failure, fixed in v58, still does not reproduce.

Still missing versus Veo Analytics:
- Real ball coverage on the second clip is 24 of 55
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
