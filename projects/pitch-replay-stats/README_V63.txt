Pitch Replay Stats v63, Dec 31 2026

Veo parity cycle run 6. Honest result: the ball bouncing into
a crowd after the throw is now tracked through the crowd on
the benchmark Veo clip, still not Veo parity.

What changed:
- Dim ball candidates. A ball bouncing out of a crowd into
  shadow is mostly dark patterned panels, so at the normal
  brightness floor only fragments pass and the extent check
  rejects them (extent 0.17 to 0.29 in the crowd gap). A
  lower brightness floor recovers the whole blob (extent
  0.33 to 0.53), but it also recovers beige jerseys and
  socks, so a dim candidate is emitted only with almost all
  grass around it (grass surround at least 0.80), a wide flat
  ball shape, and no normal candidate already at that spot.
- Trajectory gap bridging. Dim candidates carry a low score
  on purpose and never build or join a linked segment: in the
  linker pool they changed segment selection on another real
  clip and cost accepted points, so the linker ignores them.
  Instead, after linking, a bracketed gap of at most five
  missing sampled frames between accepted ball points is
  filled from raw candidates that sit near the interpolated
  path (tolerance grows toward the middle of the gap, since
  a bounce arc deviates from the straight line), have a
  mostly grass surround, and are wide enough to be the ball
  blob. Raw candidates are used because a ball at head height
  inside a player box fails the proximity gate, and the
  trajectory check is the evidence that replaces it. The
  bridge is accepted only when at least half the missing
  frames fill, the mean deviation from the line is small,
  every step stays plausible, and the bracket itself moves:
  a quasi static bracket is a repeating fragment, and that
  guard removed a bridged point on a player at the frame
  edge on another real clip. No position is invented for a
  frame with no qualifying candidate.

Real footage benchmark, same clips and landmarks as v58 to v62:
- 10 second Veo clip, 50 sampled frames at 5 fps.
- Before: ball coverage 56 percent, 28 of 50 frames. The
  gap from 5.0 to 5.6 s, ball bouncing into a crowd and
  back out, was missing.
- After: ball coverage 64 percent, 32 of 50 frames. The
  four new points are exactly that gap: 5.0 and 5.2 s dim
  candidates as the ball drops into the crowd, 5.4 s at
  head height inside a player box, 5.6 s dim at the feet
  coming back out. All four sit on the ball in the overlay
  check, and all 32 points were overlay checked.
- Two more real Veo clips from the same match, coverage only
  and identity unproven: no change at all, point for point.
  Ball frames stayed 34 of 55 and 46 of 175. An early
  version of this change lost points on the long clip when
  dim candidates sat in the linker pool, and bridged a false
  point on a player at the frame edge; both guards above
  removed those, verified by point for point diff.
- Tests: 132 passed, including two new dim candidate and
  gap bridge tests. The v57 direction reversal failure,
  fixed in v58, still does not reproduce.

Still missing versus Veo Analytics:
- Ball coverage is 64 percent on the benchmark clip. Gaps
  remain at 0 to 0.6 s, 1.8 to 2.0 s, 2.6 s, 3.0 to 3.4 s,
  6.4 to 6.6 s, 8.0 s, 8.4 to 8.6 s, 9.0 to 9.2 s, and
  9.8 s. Pass and possession stats still need higher ball
  coverage before they mean anything on Veo footage.
- Gap bridging needs accepted points on both sides, so a
  ball lost into a crowd with no reappearance segment, or
  occluded for more than five sampled frames, still fails.
- No automatic goals, shots, fouls, corners, tackles,
  dribbles, or assists. Defensive actions are manual tags
  only.
- Identity accuracy across a full match is unproven.
- Next cycle: the held ball gaps at 3.0 to 3.4 s and the
  rolling gaps at 6.4 to 6.6 s, then human checked event
  accuracy.
