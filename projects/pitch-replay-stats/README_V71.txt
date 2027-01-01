Pitch Replay Stats v71, Jan 1 2027

Veo parity cycle run 14. Honest result: a fast ball
segment on the second real Veo clip that the linker lost
is now recovered, three real ball points at 4.6, 4.8, and
5.0 s. Still not Veo parity.

What changed:
- Fast segment rescue after linking, bridging, and
  extension. On the second clip the ball showed at
  531,228 then 490,232 then 459,246 in consecutive
  sampled frames, steps of 42 and 33 px, mean grass
  surround 0.83, before it reached a crowd and settled
  at 6.2 s. The linker lost it twice over: its dynamic
  programming keeps only the best state per incoming
  candidate, so the path through the weak middle
  candidate (score 2.28) was pruned by a shorter path,
  and a later segment needs four candidates, which a
  ball in flight for three sampled frames cannot supply.
- Widening the dynamic programming to keep length
  buckets was simulated first and rejected. It surfaced
  smooth shoe chains on the benchmark clip (a shoe at
  342,317 then 341,322, and a chain at 412,329 to
  493,325, both averaging grass surround about 0.70)
  and changed segment selection on the third clip,
  trading proven points for unproven ones.
- The rescue is narrow: it fills only frames with no
  accepted point, and accepts a triple only when frames
  are consecutive, every step is 20 to 70 px,
  displacement is at least 60 px, mean grass surround
  is at least 0.80, and velocity change is at most
  25 px per sampled frame. Dim, weak, and held
  candidates do not rescue.
- Rescued frames get the airborne treatment in the
  merge. Two of the three rescued points map beyond the
  far line under the ground homography because the ball
  was above the ground plane, and they were dropped
  after the rescue accepted them until rescued frames
  joined the air frames. Their pitch positions are
  clipped and flagged approximate.

Real footage benchmark, same clips and landmarks as v58
to v70:
- Benchmark clip: ball coverage unchanged at 96
  percent, 48 of 50 frames, point for point identical
  to v70. Gaps at 8.0 and 9.8 s remain.
- Second clip: ball points rose from 13 to 16 of 55.
  The three new points are the fast segment at 4.6,
  4.8, and 5.0 s, overlay checked on the ball in flight
  and then on the ground. Real ball points there are
  now 16 of 55 with no false points in the frames
  reported. The earlier throw in flight before 6.2 s
  description was wrong in detail: the recovered
  segment is the ball coming in from the far side at
  4.6 s, and most of the first 4.6 s still has no ball.
- Third clip: ball points unchanged at 79 of 175,
  point for point identical to v70. Identity on that
  clip is still unproven.
- Tests: 143 passed, including a new fast segment
  rescue test covering the recovered triple, no
  overwrite of accepted points, the shoe chain grass
  surround rejection, slow triples, and sharp direction
  change. The v57 direction reversal failure, fixed in
  v58, still does not reproduce.

Still missing versus Veo Analytics:
- Real ball coverage on the second clip is 16 of 55
  frames. The first 4.6 s and the play after 8.8 s
  still have no ball.
- Ball coverage is 96 percent on the benchmark clip
  but identity on the third real clip is unproven. One
  clip at 96 percent is not a full match result.
- No automatic goals, shots, fouls, corners, tackles,
  dribbles, or assists. Defensive actions are manual
  tags only.
- Identity accuracy across a full match is unproven.
- Next cycle: the missing ball before 4.6 s and after
  8.8 s on the second clip, then human checked event
  accuracy.
