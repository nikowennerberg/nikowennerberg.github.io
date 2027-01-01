Pitch Replay Stats v76, Jan 1 2027

Veo parity cycle run 19, phase 1 foundation. Honest
result: player identity holds together much better
through crossings and occlusion on real Veo footage.
Still not Veo parity, and duplicate tracks remain.

What changed:
- Association velocity is now smoothed. The tracker
  predicted each player from the last two detection
  points, but feet points jitter by metres under a
  stretched calibration, so that velocity mostly
  pointed at noise and identities swapped when
  players crossed. Prediction now uses displacement
  over the last six points, span capped at two
  seconds so slow sampled full matches do not
  average over a whole run.
- Jersey colour appearance is stronger and fresher.
  Colour was sampled every tenth point and averaged
  over the whole track, with a penalty capped at
  3 metres, too weak to stop a swap to the other
  team. It is now sampled every third point, the
  median of the last eight samples is the model,
  and the penalty cap is 6 metres.
- Stitching fragments after occlusion uses a
  regression velocity over the last six points
  instead of the last step, because the end of a
  track is often a partial blob as the player is
  hidden, and the prediction is damped to half the
  gap. A player hidden for several seconds rarely
  holds a sprint line, so full extrapolation
  overshot and fragments joined the wrong player
  or not at all.
- Tried and rejected on captured real detections:
  image space box association (more fragmentation,
  blob boxes change shape too much), tighter
  distance gates (fewer impossible steps but many
  more fragments and duplicate tracks), and a box
  size term (duplicate pairs rose on the long clip).

Real footage benchmark, same clips and landmarks as
v58 to v75:
- Ball points identical point for point on all
  three clips: 48 of 50, 34 of 55, 73 of 175.
  This change touches identity only.
- Kept tracks fell on every clip: 29 to 27,
  37 to 32, and 77 to 58 on the long clip.
  Median track duration rose: 8.4 to 9.2 s,
  7.0 to 9.0 s, 9.6 to 16.2 s. Fragmentation
  fell from 1.6, 1.9, 3.6 to 1.4, 1.7, 2.5.
- Identity swap signature halved: the share of
  points whose jersey colour sits far from their
  own track median fell from 21.6, 26.3, 30.0
  percent to 10.5, 12.4, 15.8 percent.
- Duplicate pairs, two tracks within 2.2 m in the
  same frame, fell on the second clip from 118
  to 80 and barely moved on the others, 56 to 56
  and 369 to 363. Players per frame on the long
  clip rose from 21.5 to 23.1, above the 22
  players plus referee a frame can really hold,
  so duplicate and fragment tracks are still
  inflating the count there. Reported, not hidden.
- Tests: 148 passed, including a new smoothed
  velocity and damped stitch test. The v57
  direction reversal failure, fixed in v58, still
  does not reproduce.

Still missing versus Veo Analytics:
- Detection itself is the ceiling now: many boxes
  are leg fragments or empty grass, sideline people
  and the Veo watermark get tracked, and some
  players are missed entirely. Identity cannot be
  better than the detections feeding it.
- Ball coverage on the third clip is 73 of 175
  and identity there is unproven. One clip at
  96 percent is not a full match result.
- No automatic goals, shots, fouls, corners,
  tackles, dribbles, or assists. The throw in ball
  is tracked, but no throw in event is reported yet.
- Next cycle: detection quality, or a throw in
  event from the recovered held chain, then human
  checked event accuracy.
