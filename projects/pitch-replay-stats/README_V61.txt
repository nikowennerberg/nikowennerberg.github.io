Pitch Replay Stats v61, Dec 30 2026

Veo parity cycle run 4. Honest result: ball coverage on the
benchmark Veo clip doubled, still not Veo parity.

What changed:
- Held ball detection. On the benchmark clip the ball is held
  for a throw in from 0 to 3.6 s by a stationary player. The
  motion based player detector cannot see a stationary player,
  so there was no player box for the v60 proximity gate to
  measure from and every held ball candidate was dropped. A
  weak, wide blob far from every detected player now passes
  when the same spot holds a candidate in at least six other
  sampled frames within 25 frames either way. Temporal support
  is evidence the single frame score does not carry, so these
  candidates get a score bonus and a supported tag. A spare
  ball also has support, but it sits in exactly the same spot,
  so the existing static drop still removes it. Ball candidates
  now carry their blob width and height so tall sock fragments
  stay out of this exception.
- Linker dynamic programming now keeps one value per incoming
  candidate instead of one value per candidate. The velocity
  change cost of a step depends on the incoming step, so the
  single value version let a high scoring parent with the wrong
  velocity steal the path and drop the real ball prefix. On the
  benchmark clip that was losing the 5.8 to 6.2 s ball segment.
- A rejected segment now blocks only its own candidates, not
  whole frames. Blocking frames threw away the real ball
  candidate in a frame just because a rejected marking segment
  had used a different candidate in that frame.
- A quasi static segment of at least six mostly supported
  candidates is exempt from the later segment displacement
  rule, because a held ball barely moves and the displacement
  rule exists to reject pitch markings.

Real footage benchmark, same clip and landmarks as v58 to v60:
- 10 second Veo clip, 50 sampled frames at 5 fps.
- Before: ball coverage 20 percent, 10 of 50 frames, 5.8 to
  7.8 s, all 10 points on or beside the ball.
- After: ball coverage 42 percent, 21 of 50 frames. Eight held
  ball points from 0.8 to 2.8 s, nine rolling points from 5.8
  to 7.8 s, and four late points from 8.2 to 9.6 s. All 21
  points sit on or beside the ball in the overlay check.
- Player tracking unchanged: 18.2 players per frame including
  interpolated entries, 29 tracks, 87.6 percent within span
  coverage.
- Two more real Veo clips from the same match, run with the
  first clip landmarks because they have no calibration of
  their own, so coverage only and identity unproven: ball
  frames found went 37 to 38 on an 11 second clip and 40 to 60
  on a 35 second clip. A sampled overlay of the 35 second clip
  shows roughly half the sampled points on the ball and the
  rest at player feet, so that gain is not proven real yet.
- Tests: 128 passed, including three new held ball gate and
  linking tests. The v57 direction reversal failure named in
  the cycle brief does not reproduce; the full suite passes.

Still missing versus Veo Analytics:
- Ball coverage is 42 percent on the benchmark clip. The ball
  in the air during the throw, about 3.8 to 5.6 s, still fails:
  against the fence and trees its grass surround fraction is
  near zero, so the candidate detector never emits it. Pass
  and possession stats still need higher ball coverage before
  they mean anything on Veo footage.
- Held ball pitch position comes from the ground homography,
  so a ball held overhead maps to the wrong pitch spot. The
  image position is right, the pitch position is approximate.
- No automatic goals, shots, fouls, corners, tackles, dribbles,
  or assists. Defensive actions are manual tags only.
- Identity accuracy across a full match is unproven.
- Next cycle: ball in the air, where the grass surround rule
  cannot work, then human checked event accuracy.
