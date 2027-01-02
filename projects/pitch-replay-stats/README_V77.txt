Pitch Replay Stats v77, Jan 1 2027

Veo parity cycle run 20, phase 1 foundation. Honest
result: detection precision is better on real Veo
footage. The watermark and off pitch clutter are no
longer tracked as players, and the ball track is
unchanged point for point. Still not Veo parity.

What changed:
- Overlay corner exclusion. Veo exports carry a white
  watermark in the bottom right corner. Camera alignment
  warps the previous frame, so the fixed watermark read
  as a moving non green blob and was tracked as a
  stationary player on the touchline in every benchmark
  clip. Detections centred in that corner are now
  dropped before duplicate suppression. A real player
  whose box centre enters the corner is dropped while
  there, usually only a leg fragment of a foreground
  player whose torso box centre stays above it, and
  stitching rejoins the track after. Broadcast score
  bugs sit in the same corner and are covered too.
- Tighter pitch slack. A detection feet point could map
  up to 18 m past the goal lines and 12 m past the
  touchlines and still be kept, clipped onto the pitch
  edge. That admitted sideline coaches, background
  people beyond the far touchline, trees, signs, and
  goal frames as fake edge players. Slack is now 6 m on
  every side, which still covers a player taking a
  throw in and calibration error at the lines.
- Tried and rejected this run: a colour median
  background, max channel difference instead of
  grayscale. It found more dark blue kit players the
  grayscale background missed, which is a real recall
  gain, but the extra player boxes gated out weak ball
  candidates at feet and held ball candidates, and ball
  coverage on the first clip fell from 48 of 50 to 33
  of 50. Loosening the ball gate annulus recovered
  counts but admitted sock segments as ball on visual
  check. Colour background stays out until the ball
  gate is decoupled from player box accuracy.

Real footage benchmark, same clips and landmarks as
v58 to v76:
- Ball points identical point for point on all three
  clips: 48 of 50, 34 of 55, 73 of 175. This change
  touches player detection only.
- Players per frame fell toward what a frame can
  really hold: 18.7 to 17.5, 19.1 to 17.3, and 23.1 to
  21.1 on the long clip, which was above the 22
  players plus referee a frame can contain.
- Duplicate pairs, two tracks within 2.2 m in the same
  frame, fell on every clip: 56 to 46, 80 to 60, and
  363 to 331.
- Kept tracks: 27 to 27, 32 to 31, 58 to 51. Median
  track duration on the long clip rose from 16.2 to
  21.6 s, and fell on the short clips, 9.2 to 8.8 s and
  9.0 to 7.6 s, because edge tracks that used to pad
  duration by clipping to the touchline are gone.
  Fragmentation moved from 1.4, 1.7, 2.5 to 1.5, 1.8,
  2.4. Reported, not hidden.
- Identity swap signature, share of points whose jersey
  colour sits far from their own track median: 10.5 to
  7.4 percent, 12.4 to 13.3 percent, 15.8 to 15.6
  percent.
- Visual check on sampled frames: watermark boxes are
  gone on every clip, the foreground player in the
  bottom right of the first clip keeps his torso box,
  and some background tree and sign boxes on the long
  clip still survive inside the 6 m slack.
- Tests: 149 passed, including a new overlay corner
  test. The v57 direction reversal failure, fixed in
  v58, still does not reproduce.

Still missing versus Veo Analytics:
- Detection recall is the ceiling now: slow players in
  a dark kit are missed by the grayscale background,
  many boxes are torso or leg fragments, and some
  background boxes survive. The colour background fix
  is known but blocked on ball gate coupling.
- Ball coverage on the third clip is 73 of 175 and
  identity there is unproven. One clip at 96 percent
  is not a full match result.
- No automatic goals, shots, fouls, corners, tackles,
  dribbles, or assists. The throw in ball is tracked,
  but no throw in event is reported yet.
- Next cycle: decouple the ball gate from player box
  accuracy so the colour background can ship, or a
  throw in event from the recovered held chain, then
  human checked event accuracy.
