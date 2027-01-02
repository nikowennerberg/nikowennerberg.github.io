Pitch Replay Stats v81, Jan 2 2027

Veo parity cycle, phase 1 foundation. Honest result:
same colour fragments rejoin better and duplicate pairs
fell on the two longer clips, with the identity colour
signature improving or holding on every clip. Players per
frame fell on the two longer clips, which may mean some
real players are being merged away, reported not hidden.
Still not Veo parity.

What changed:
- Fragment stitching window extended from 8 s to 12 s so
  same colour fragments split by the v80 association colour
  gate can rejoin after a long occlusion, with the stitch
  colour gate tightened from 115 to 80 so the longer
  window does not reopen identity swaps to the other team.
- Concurrent duplicate merge widened from 2.2 m to 3.5 m
  for at least half the shared frames, because duplicate
  tracks on the real clips often sit about 3 m from the
  real player in pitch coordinates. The merge colour test
  is much stricter in exchange, under 50 instead of under
  120, so opponents marking each other are not merged.
- Tried and rejected this run: handover stitching for
  fragments that overlap in time (no effect at overlap
  distances 2.2 to 3.5 m, the overlap distances on the
  real clips are larger), stitch colour gate 70 alone
  (colour signature better but long clip fragmentation
  3.05 to 3.15), longer stitch window alone at 12 s
  (fragmentation 3.05 to 2.77 but colour signature 9.3
  to 11.1 percent on the long clip), same colour stitch
  distance limit 10 to 14 m (colour signature worse),
  merge at 4.0 m (duplicates 263 to 234 but players per
  frame fell to 17.9 on the long clip), mutual best
  restriction on long gap stitches (slightly worse),
  and association gate, stage 2, active window, colour
  weight, and cost cap variants (each worsened the
  colour signature or fragmentation on at least one
  clip).

Real footage benchmark, same clips and landmarks as
v58 to v80. The v80 baseline reproduced exactly before
any change was trusted, through a capture replay harness
that matched the full benchmark on every metric, and
the shipped v81 app was then rebenchmarked in full and
matched the replay numbers exactly:
- Ball points identical point for point on all three
  clips: 48 of 50, 34 of 55, 73 of 175.
- Identity colour signature, share of points whose
  jersey colour sits far from their own track median:
  3.0 to 3.0 percent, 5.0 to 4.5 percent, 9.3 to 8.5
  percent.
- Fragmentation: 1.47 to 1.47, 1.80 to 1.81, 3.05 to
  2.84. The long clip gain is the point of this run,
  the middle clip is flat to slightly worse.
- Duplicate pairs: 46 to 46, 86 to 75, 263 to 257.
- Players per frame: 17.7 to 17.7, 20.0 to 19.3, 19.0
  to 18.7. Kept tracks: 26 to 26, 36 to 35, 58 to 53.
  Median track duration: 9.2 to 9.2 s, 7.9 to 7.8 s,
  17.0 to 19.4 s.
- Tests: 153 passed, including a new test for the same
  colour fragment rejoin and the stricter duplicate
  merge. The v57 direction reversal failure, fixed in
  v58, still does not reproduce, and the v78 ball gate
  decoupling test still passes.

Still missing versus Veo Analytics:
- One player is still not one track through occlusion
  over a full match: fragmentation is 2.84 on the long
  clip and players per frame fell, so some merges may
  be eating real players. Identity over a full match
  is unproven, these are three short clips.
- Ball coverage on the third clip is 73 of 175.
- No automatic goals, shots, fouls, corners, tackles,
  dribbles, or assists. The throw in ball is tracked,
  but no throw in event is reported yet.
