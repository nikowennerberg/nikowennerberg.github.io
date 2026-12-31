Pitch Replay Stats v67, Dec 31 2026

Veo parity cycle run 10. Honest result: checking the
second real Veo clip point by point showed every one of
its 34 ball points was false, a sideline chair, a clothes
pile, a goal frame fragment, or a shoe, while the real
ball sat unused near centre frame. This version removes
the chair and clothes points. Still not Veo parity.

What changed:
- Oversized blob penalty. The chair forms a bright blob
  about 11 by 10 px in the 960 px frame at two thirds
  down the frame, while the real ball blob there is at
  most about 7 by 5, yet the chair scored like a strong
  ball candidate and the linker built segments on it.
  Ball size grows toward the bottom of the frame with
  perspective, so both ball detectors now cap blob
  height by depth, about 5 px at mid frame, 7 px at two
  thirds down, 12 px at the bottom, and height past
  the cap costs score. It is a penalty, not a hard
  reject, so a genuinely large near ball can still win.
  A first, weaker penalty still left the chair segment
  alive in the benchmark, so the coefficient was raised
  until the chair segment died and the benchmark clip
  stayed point for point identical.
- Linked path precedence. A temporally linked candidate
  path is stronger evidence than the single frame strict
  detector, which locks onto sideline clutter once a
  predicted position exists. A linked point that maps
  on pitch now replaces a strict point instead of being
  blocked by it. A linked point that maps off pitch and
  is not an air or held frame changes nothing.

Real footage benchmark, same clips and landmarks as v58
to v66:
- Benchmark clip: ball coverage unchanged at 96
  percent, 48 of 50 frames, point for point identical
  to v66, all points previously overlay checked on the
  ball. Gaps at 8.0 and 9.8 s remain.
- Second clip: ball points fell from 34 of 55 to 20 of
  55, and that drop is the improvement, because overlay
  checking showed all 34 old points were false. The
  chair and clothes pile points are gone. The 20
  remaining points are still false, a small goal frame
  fragment from 3.6 to 6.4 s and a shoe from 7.2 to
  8.0 s, while real ball candidates near centre frame
  go unused because they alternate between normal and
  dim and the linker cannot build a segment from them.
- Third clip: ball points 46 of 175 to 45 of 175, five
  points changed, identity there is still unproven.
- Tests: 139 passed, including a new oversized blob
  penalty test. The v57 direction reversal failure,
  fixed in v58, still does not reproduce.

Still missing versus Veo Analytics:
- On the second clip the tracker still reports a goal
  frame fragment and a shoe as the ball and misses the
  real ball entirely. Coverage counts without identity
  checks are not proof, which is how 34 of 55 false
  points survived earlier cycles.
- Ball coverage is 96 percent on the benchmark clip
  but identity on the other two real clips is unproven
  or wrong. One clip at 96 percent is not a full match
  result.
- No automatic goals, shots, fouls, corners, tackles,
  dribbles, or assists. Defensive actions are manual
  tags only.
- Identity accuracy across a full match is unproven.
- Next cycle: let the linker use the real ball
  candidates that alternate between normal and dim on
  the second clip, or audit accepted segments against
  player proximity, then human checked event accuracy.
