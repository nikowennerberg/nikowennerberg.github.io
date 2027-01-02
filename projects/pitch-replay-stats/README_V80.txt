Pitch Replay Stats v80, Jan 2 2027

Veo parity cycle, phase 1 foundation. Honest result:
the identity swap signature roughly halved on all three
real clips, but fragmentation and duplicate pairs got
worse on the two longer clips. Still not Veo parity.

What changed:
- Two stage association, ByteTrack style, reimplemented
  in this codebase. Stage 1 is colour gated: a detection
  whose jersey colour is more than 100 from the track
  median colour cannot join that track unless it is
  within 2.5 m of the predicted spot, so a crossing
  opponent cannot steal the identity. Stage 2 gives
  unmatched detections a second chance against unmatched
  tracks only, within 4.0 m and colour distance under
  160, so a poor colour read does not spawn a fragment
  when no better track claimed the detection.
- Tried and rejected this run: stitch colour gate 85
  (long clip colour signature 17.4 to 15.4 percent and
  duplicates 225 to 217, but fragmentation 2.67 to 2.78
  and median duration 19.0 to 16.8 s, short clips
  unchanged), stitch gate 70 (same, no further gain),
  hard association colour gate alone at 100 (colour
  signature 0.0, 4.1, 8.8 percent but players per frame
  swung to 17.6, 20.6, 19.1 and duplicates rose to 295
  on the long clip), gate at 80 and at 120, stronger
  colour penalty alone, association gate plus tighter
  stitching (fragmentation 3.33 on the long clip),
  looser stitching after the gate, and looser concurrent
  merge rules (no change, merge colour limit was not
  binding).

Real footage benchmark, same clips and landmarks as
v58 to v79. The v79 baseline reproduced exactly before
any change was trusted:
- Ball points identical point for point on all three
  clips: 48 of 50, 34 of 55, 73 of 175.
- Identity swap signature, share of points whose
  jersey colour sits far from their own track median:
  10.7 to 3.0 percent, 12.0 to 5.0 percent, 17.4 to
  9.3 percent. This is the v79 regression reversed and
  then some, on every clip.
- Fragmentation: 1.49 to 1.47, 1.69 to 1.80, 2.67 to
  3.05. Worse on the two longer clips, reported not
  hidden. Colour gating splits some tracks that used
  to swap, so identity is purer but less continuous.
- Duplicate pairs: 48 to 46, 69 to 86, 225 to 263.
  Worse on the two longer clips.
- Players per frame: 18.1 to 17.7, 19.0 to 20.0, 19.1
  to 19.0. Kept tracks: 27 to 26, 32 to 36, 51 to 58.
  Median track duration: 9.2 to 9.2 s, 8.9 to 7.9 s,
  19.0 to 17.0 s.
- Tests: 152 passed, including a new wiring test for
  the two stage association. The v57 direction reversal
  failure, fixed in v58, still does not reproduce, and
  the v78 ball gate decoupling test still passes.
- Shipped app rebenchmarked and matched the variant
  numbers exactly.

Still missing versus Veo Analytics:
- One player is still not one track through occlusion
  over a full match: fragmentation rose to 3.05 on the
  long clip even as identity purity improved. Next
  cycle should rejoin same colour fragments that the
  gate split, without reopening the swap door.
- Ball coverage on the third clip is 73 of 175 and
  identity there is unproven. Short clip numbers are
  not a full match result.
- No automatic goals, shots, fouls, corners, tackles,
  dribbles, or assists. The throw in ball is tracked,
  but no throw in event is reported yet.
