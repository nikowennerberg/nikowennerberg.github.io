Pitch Replay Stats v62, Dec 31 2026

Veo parity cycle run 5. Honest result: the thrown ball is now
tracked through the air on the benchmark Veo clip, still not
Veo parity.

What changed:
- Airborne ball candidates. A ball in flight against the fence
  and trees has a grass surround near zero, so the candidate
  detector never emitted it. A wide, flat bright blob with low
  grass surround is now emitted as an air candidate when it
  moves fast against a camera aligned previous frame: phase
  correlation estimates the pan, the previous frame is warped
  by it, and the residual motion inside the blob must be high.
  Static signs and windows only move with the pan, so their
  residual is low.
- Three guards learned from the other two real clips. First,
  when the phase correlation response is low the pan estimate
  is unreliable (fast Veo pan with zoom) and the residual
  fires on cars and spectators, so no air candidates are
  emitted then. Second, tiny blobs under the ball size floor
  stay out. Third, the gate drops an air candidate when the
  same spot holds a candidate in a neighbouring sampled frame,
  because a thrown ball moves tens of pixels per sampled frame
  while a background window stays near its spot, and drops air
  candidates inside a player box, where a jersey fragment can
  move the same way.
- An airborne ball maps beyond the far line under the ground
  homography. The image position is real, so it is kept with
  the pitch position clipped to the pitch edge and flagged
  ball_air. Possession and pass ownership skip flagged frames,
  since the clipped pitch spot is approximate.

Real footage benchmark, same clip and landmarks as v58 to v61:
- 10 second Veo clip, 50 sampled frames at 5 fps.
- Before: ball coverage 42 percent, 21 of 50 frames. The ball
  in the air during the throw, about 3.8 to 5.6 s, was missing.
- After: ball coverage 56 percent, 28 of 50 frames. New points
  at 3.6 s (ball still in the thrower's hands), 3.8 to 4.6 s
  (the throw arc against the trees), and 4.8 s (descending).
  All 28 points sit on or beside the ball in the overlay check.
- Two more real Veo clips from the same match, coverage only
  and identity unproven: no change. Ball frames stayed 34 of 55
  and 46 of 175, with zero air points on either clip. An early
  version of this change added false air points on parked cars
  and spectators during fast pans on those clips; the response
  guard above removed them, verified by sampled overlay.
- Tests: 130 passed, including two new airborne candidate and
  gate tests.

Still missing versus Veo Analytics:
- Ball coverage is 56 percent on the benchmark clip. The gap
  from 5.0 to 5.6 s, ball bouncing into a crowd, still fails,
  and so do 0 to 0.6 s, 1.8 to 2.0 s, and scattered later
  frames. Pass and possession stats still need higher ball
  coverage before they mean anything on Veo footage.
- Airborne ball pitch position is clipped to the pitch edge,
  so the 2D map spot during flight is approximate. The image
  position is the real one.
- Air detection needs a reliable pan estimate, so a ball in
  flight during a fast pan with zoom is still missed.
- No automatic goals, shots, fouls, corners, tackles, dribbles,
  or assists. Defensive actions are manual tags only.
- Identity accuracy across a full match is unproven.
- Next cycle: ball bouncing into a crowd after the throw, then
  human checked event accuracy.
