Pitch Replay Stats v75, Jan 1 2027

Veo parity cycle run 18, phase 1 foundation. Honest
result: camera compensation no longer explodes when
the Veo camera pans and zooms out past the range the
old sanity check was written for. Still not Veo
parity.

What changed:
- Found the drift mechanism on the third real clip.
  The composed camera homography was checked with the
  per step sanity rule: corner shift at most 1.6 frame
  widths and mapped area ratio between 0.5 and 2. A
  real pan plus zoom out breaks both legitimately, so
  from about 8.4 s every full camera update was
  rejected and only translation only phase correlation
  ran, 126 of 175 frames. Composing translations onto
  a perspective transform walked its denominator to
  zero: by the end, mapping a frame corner through
  the camera transform landed over one million pixels
  away, scale and rotation were frozen, and pitch
  positions were clipped at the pitch edge instead of
  measured.
- Pure similarity camera steps from the first frame
  were tried and rejected on the benchmark: they
  changed player boxes enough that ball gating lost
  the late segment on the benchmark clip, 48 to 39
  of 50. The shipped version is a hybrid. Homography
  steps run exactly as v74 while they stay in range.
  When the composed homography leaves that range, the
  tracker switches to similarity steps, uniform scale,
  rotation, and translation with no perspective term
  to explode, re-anchored directly to the calibration
  frame while that match is still strong, at least 40
  inliers and rough agreement with the rejected
  candidate, or projected from the last homography
  when it is not. In similarity mode a direct
  calibration match with at least 80 inliers blends
  halfway in as a drift correction, and phase
  correlation only runs in similarity mode, never on
  top of a perspective transform.
- Camera tracked frame counting is honest now: only
  frames where the camera transform actually updated
  count, not every frame after the first success.
- New cumulative sanity check for the composed
  transform: finite, orientation kept, zoom scale
  between 0.12 and 7, perspective denominator away
  from zero across the frame. A real pan plus zoom
  out passes it, flips and denominator crossings do
  not.

Real footage benchmark, same clips and landmarks as
v58 to v74:
- Benchmark clip: unchanged point for point, ball
  coverage 96 percent, 48 of 50 frames. The camera
  never left homography range on this clip, so v74
  behaviour is preserved exactly.
- Second clip: ball points unchanged at 34 of 55.
  Similarity mode starts at 9.21 s for the last 9
  frames. Late ball pitch positions no longer clip
  at y 57 to 61, they read y 38 to 45, and player
  positions clipped at the pitch edge fell from 111
  of 1098 to 103 of 1087. Max mapped corner shift
  fell from 1556 px to 834 px.
- Third clip: similarity mode starts at 8.41 s for
  133 of 175 frames, replacing 126 translation only
  frames. Max mapped corner shift fell from
  1,069,492 px to 1,569 px. Ball points fell from
  84 to 73 of 175: points that only existed because
  the exploded homography clipped them onto the pitch
  edge at y 62 to 67 are gone, and right half play
  now maps to pitch x around 70 instead of x around
  42. Identity on that clip is still unproven, and
  the lower count is reported, not hidden. Players
  per frame fell from 27.1 to 21.5 and clipped player
  positions from 470 of 4751 to 290 of 3771, because
  detections that only mapped on pitch through the
  exploded transform no longer count.
- Tests: 147 passed, including a new camera
  cumulative sanity and blend test. The v57 direction
  reversal failure, fixed in v58, still does not
  reproduce.

Still missing versus Veo Analytics:
- Pitch positions after a long pan are similarity
  tracked, not surveyed. Scale drift over a full
  match is still unmeasured, and the landmark
  calibration itself is only as good as the clicked
  points.
- Ball coverage on the third clip is 73 of 175 and
  identity there is unproven. One clip at 96 percent
  is not a full match result.
- No automatic goals, shots, fouls, corners,
  tackles, dribbles, or assists. The throw in ball
  is tracked, but no throw in event is reported yet.
- Identity accuracy across a full match is unproven.
- Next cycle: identity stitching through occlusion,
  or a throw in event from the recovered held chain,
  then human checked event accuracy.
