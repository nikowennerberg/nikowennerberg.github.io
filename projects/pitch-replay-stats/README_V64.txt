Pitch Replay Stats v64, Dec 31 2026

Veo parity cycle run 7. Honest result: the held ball before
the throw in and the kick reversal after the crowd bounce
are now tracked on the benchmark Veo clip, still not Veo
parity.

What changed:
- Weak ball candidates. A ball held overhead for a throw in
  is partly covered by hands and head, so its bright blob is
  wider and emptier than the normal candidate shape (aspect
  up to 2.5, extent 0.27 to 0.33 in the held gap) and every
  held frame was rejected. Relaxing the normal shape checks
  would flood the linker with jersey fragments, so a marginal
  wide flat blob with mostly grass around it (grass surround
  at least 0.65) is now emitted only as a bridge only weak
  candidate with a low score. The gate and linker ignore
  weak candidates, like dim ones from v63.
- Path aware gap bridging. The v63 bridge picked the
  candidate nearest the straight line in each gap frame. A
  kicked ball reverses direction inside the gap, so the real
  candidates sit off the line while brighter fragments sit
  nearer it, and the nearest picks built a zigzag chain that
  failed the deviation check and lost the whole gap. The
  bridge now scores every chain of gap candidates on
  candidate score, deviation from the line, and velocity
  change between steps, and keeps the best chain: the real
  ball accelerates smoothly through a kick, fragments
  zigzag. The grass surround floor is 0.55 for a chain of at
  least two picks, since the path is then part of the
  evidence, but a lone pick still needs 0.65. Acceptance
  also caps mean velocity change, so a zigzag chain cannot
  bridge even when it sits near the line.
- Held ball brackets. A quasi static bracket, accepted ball
  points either side of a gap at almost the same spot, was
  rejected outright in v63 because a single repeating
  fragment bridged onto a player at the frame edge on
  another clip. It is now accepted only when every missing
  frame fills with at least two picks close to the line, so
  the single fragment case still stays out. A bridged weak
  point held overhead maps off the pitch under the ground
  homography, like an airborne ball, so it is kept with the
  pitch position clipped and flagged approximate instead of
  being dropped after the bridge accepted it. No position is
  invented for a frame with no qualifying candidate.

Real footage benchmark, same clips and landmarks as v58 to v63:
- 10 second Veo clip, 50 sampled frames at 5 fps.
- Before: ball coverage 64 percent, 32 of 50 frames. Gaps
  at 3.0 to 3.4 s (held ball) and 6.4 to 6.6 s (kick
  reversal) were missing.
- After: ball coverage 74 percent, 37 of 50 frames. The
  five new points are exactly those gaps: 3.0, 3.2, and
  3.4 s weak candidates on the held ball overhead, and 6.4
  and 6.6 s on the ball at the kick. All five sit on the
  ball in zoom crops, and all 37 points were overlay
  checked.
- Two more real Veo clips from the same match, coverage only
  and identity unproven: no change at all, point for point.
  Ball frames stayed 34 of 55 and 46 of 175, verified by
  point for point diff.
- Tests: 134 passed, including two new weak candidate and
  path bridge tests. The v57 direction reversal failure,
  fixed in v58, still does not reproduce.

Still missing versus Veo Analytics:
- Ball coverage is 74 percent on the benchmark clip. Gaps
  remain at 0 to 0.6 s, 1.8 to 2.0 s, 2.6 s, 8.0 s, 8.4 to
  8.6 s, 9.0 to 9.2 s, and 9.8 s. Pass and possession stats
  still need higher ball coverage before they mean anything
  on Veo footage.
- Gap bridging needs accepted points on both sides, so a
  ball lost with no reappearance segment, or occluded for
  more than five sampled frames, still fails. The held ball
  at the start of the clip still fails for that reason.
- No automatic goals, shots, fouls, corners, tackles,
  dribbles, or assists. Defensive actions are manual tags
  only.
- Identity accuracy across a full match is unproven.
- Next cycle: the rolling gaps at 8.4 to 9.2 s, then human
  checked event accuracy.
