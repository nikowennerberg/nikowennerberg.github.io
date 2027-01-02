Pitch Replay Stats v79, Jan 2 2027

Veo parity cycle, phase 1 foundation. Honest result:
duplicate tracks are down on all three real clips and
the ball track is unchanged point for point, but the
identity colour signature got worse on every clip.
Still not Veo parity.

What changed:
- Stricter duplicate suppression for tracking boxes.
  The v78 colour background raised recall and duplicate
  pairs with it, 53, 88, 290. Tracking now suppresses a
  weaker box when it overlaps a stronger one at IoU
  0.10 instead of 0.16, containment 0.32 instead of
  0.42, centre distance 0.75 instead of 0.62 of box
  height, or pitch distance 2.2 m instead of 1.7 m.
  The 2.2 m is the same distance the duplicate metric
  counts, so two kept tracking boxes can no longer sit
  inside one duplicate pair by construction at the
  detection stage. Duplicates that remain come from
  tracks interpolated or stitched into the same space
  after detection.
- The ball gate set keeps the old thresholds. The gate
  reads the grayscale boxes from v77 and v78, and v79
  passes strict=False for that set, so tracking
  suppression can change without moving the ball
  track, the same decoupling rule as v78.
- Tried and rejected this run: looser concurrent track
  merging (close distance 3.0 m, half of common frames,
  colour limit 140) changed almost nothing, duplicate
  pairs 53, 88, 278, because most duplicate pairs are
  not two long concurrent tracks. Pitch distance alone
  at 2.2 m cut duplicates further on the short clips,
  37 and 64, and improved the colour signature there,
  but fragmentation rose to 2.78 on the long clip and
  median duration fell to 16.2 s. Looser gap stitching
  (colour limit 140, wider distance allowance) was
  rejected because the colour signature on the long
  clip jumped to 23.0 percent, fragments joining the
  wrong player. A milder full set with pitch distance
  2.0 m kept 272 duplicate pairs on the long clip.

Real footage benchmark, same clips and landmarks as
v58 to v78. The v78 baseline reproduced exactly before
any change was trusted:
- Ball points identical point for point on all three
  clips: 48 of 50, 34 of 55, 73 of 175.
- Duplicate pairs, two tracks within 2.2 m in the same
  frame: 53 to 48, 88 to 69, 290 to 225.
- Players per frame: 18.2 to 18.1, 19.8 to 19.0, 20.0
  to 19.1. Some of that fall is duplicate fragments
  removed, some may be real players in crowds
  suppressed beside a stronger box.
- Kept tracks: 25 to 27, 37 to 32, 54 to 51. Median
  track duration: 9.2 to 9.2 s, 8.2 to 8.9 s, 18.0 to
  19.0 s. Fragmentation: 1.37 to 1.49, 1.87 to 1.69,
  2.70 to 2.67. Fragmentation rose on the first clip,
  reported not hidden.
- Identity swap signature, share of points whose
  jersey colour sits far from their own track median:
  10.0 to 10.7 percent, 11.1 to 12.0 percent, 15.2 to
  17.4 percent. Worse on every clip. Stricter
  suppression sometimes removes the box that carried
  the right colour and keeps a fragment, so identity
  through occlusion is still not proven.
- Visual check on sampled frames: boxes removed
  versus v78 are mostly leg fragments, duplicate boxes
  beside a retained box on the same player, and boxes
  on empty grass. Far dark kit players recovered in
  v78 are still boxed. Some removed boxes in crowded
  areas may be real players, which matches the players
  per frame fall.
- Tests: 151 passed, including a new test that two
  boxes 2.0 m apart become one tracking box while both
  survive in the gate set. The v57 direction reversal
  failure, fixed in v58, still does not reproduce, and
  the v78 decoupling test still passes.

Still missing versus Veo Analytics:
- Identity is the weak point: fragmentation is still
  1.49, 1.69, 2.67 and the colour signature worsened,
  so one player is not yet one track through occlusion
  over a full match.
- Ball coverage on the third clip is 73 of 175 and
  identity there is unproven. Short clip numbers are
  not a full match result.
- No automatic goals, shots, fouls, corners, tackles,
  dribbles, or assists. The throw in ball is tracked,
  but no throw in event is reported yet.
- Next cycle: identity stitching that uses colour
  harder instead of looser, or a throw in event from
  the recovered held chain, then human checked event
  accuracy.
