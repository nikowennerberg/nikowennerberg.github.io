Pitch Replay Stats v65, Dec 31 2026

Veo parity cycle run 8. Honest result: the rolling ball on
the white line after the tackle is now tracked on the
benchmark Veo clip, and a false point counted in v64 is
corrected. Still not Veo parity.

Correction to v64: the v64 point at 8.81 s was on a shoe,
not the ball, so true v64 ball coverage was 36 of 50
frames, 72 percent, not 37 of 50. The shoe point also
blocked gap bridging on both sides, because the real ball
candidates sat far from the line to the wrong point.

What changed:
- Isolated point audit. An accepted ball point with at
  least two missing frames on each side is replaced only
  when a candidate chain fills every frame between the
  accepted brackets, the chain point in that frame is a
  different candidate at least 15 px away, and the chain
  stays near the bracket line with smooth velocity change
  and mostly grass surrounds. A partly filled chain
  changes nothing, since an isolated point may be the
  real ball with neighbours occluded.
- Dim ball candidates for a ball rolling on a white line.
  Dark panels and the line eat the blob, so the dim mask
  blob is rounder and emptier than the old floors allowed:
  aspect 7 by 6 px, area 12.0 against a 12.5 floor, and
  extent 0.29 against 0.32 on consecutive benchmark
  frames. The dim aspect, area, and extent floors are
  relaxed a little. Dim candidates stay bridge only with
  grass surround at least 0.80, so the trajectory still
  decides, and six dim and weak candidates are kept per
  frame instead of three so the chain choice sees the
  real candidate.

Real footage benchmark, same clips and landmarks as v58
to v64:
- 10 second Veo clip, 50 sampled frames at 5 fps.
- Before: 37 points counted, 36 on the ball, 72 percent
  true coverage. Gaps at 8.4, 8.6, 9.0, and 9.2 s, plus
  the false shoe point at 8.8 s.
- After: ball coverage 82 percent, 41 of 50 frames. The
  chain 8.4, 8.6, 8.8, 9.0, and 9.2 s is on the ball in
  zoom crops, and all 41 points were overlay checked.
- Two more real Veo clips from the same match, coverage
  only and identity unproven: no change at all, point
  for point. Ball frames stayed 34 of 55 and 46 of 175,
  verified by point for point diff.
- Tests: 136 passed, including two new isolated point
  and dim candidate tests. The v57 direction reversal
  failure, fixed in v58, still does not reproduce.

Still missing versus Veo Analytics:
- Ball coverage is 82 percent on the benchmark clip.
  Gaps remain at 0 to 0.6 s, 1.8 to 2.0 s, 2.6 s, 8.0 s,
  and 9.8 s. Pass and possession stats still need higher
  ball coverage before they mean anything on Veo footage.
- Gap bridging needs accepted points on both sides, so a
  ball lost with no reappearance segment, or occluded
  for more than five sampled frames, still fails. The
  held ball at the start of the clip still fails for
  that reason.
- No automatic goals, shots, fouls, corners, tackles,
  dribbles, or assists. Defensive actions are manual
  tags only.
- Identity accuracy across a full match is unproven.
- Next cycle: the early gaps at 0 to 0.6 s and 1.8 to
  2.6 s, then human checked event accuracy.
