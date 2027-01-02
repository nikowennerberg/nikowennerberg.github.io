Pitch Replay Stats v78, Jan 1 2027

Veo parity cycle run 21, phase 1 foundation. Honest
result: the colour background that was rejected in v77
now ships, because the ball gate no longer reads the
tracking boxes. Player recall is up on two clips and
clutter is down on the long clip, and the ball track is
unchanged point for point. Still not Veo parity.

What changed:
- Two backgrounds, two box sets. Player tracking now
  uses a colour median background, max channel
  difference instead of grayscale. A dark blue kit can
  match the grass in grayscale value while differing
  strongly in one colour channel, so slow players the
  grayscale background missed are found. The ball gate
  keeps the grayscale boxes from v77, computed by the
  same pipeline as before. In the v77 experiment the
  extra colour boxes around a player's feet gated out
  weak and held ball candidates, ball fell from 48 of
  50 to 33 of 50 on the first clip, and loosening the
  gate annulus admitted sock segments as ball on visual
  check. Decoupling the gate from tracking box accuracy
  removes that failure by construction: tracking boxes
  can change without moving the ball track at all.
- Colour stationary threshold offset 18, above the
  grayscale 12, because max channel difference fires on
  more background texture. Offset 12 fragmented the
  long clip, duplicate pairs 342 and median track
  duration 12.8 s. Offset 24 lost slow players, players
  per frame fell on every clip. Offset 18 kept the
  recall gain with the least fragmentation.
- Tried and rejected this run: union of the grayscale
  and colour stationary masks for tracking. It raised
  players per frame further, 22.3 on the second clip,
  but duplicate pairs and fragmentation rose with it,
  106 duplicate pairs on that clip, so the extra boxes
  were fragments more than players.

Real footage benchmark, same clips and landmarks as
v58 to v77. The v77 baseline reproduced exactly before
any change was trusted:
- Ball points identical point for point on all three
  clips: 48 of 50, 34 of 55, 73 of 175. This is the
  decoupling proof, not a coincidence: the gate reads
  the same grayscale boxes v77 read.
- Players per frame: 17.5 to 18.2, 17.3 to 19.8, and
  21.1 to 20.0 on the long clip. The first two clips
  gain real players the grayscale background missed.
  The long clip falls because some of its 21.1 was
  background clutter the colour background does not
  reproduce.
- Duplicate pairs, two tracks within 2.2 m in the same
  frame: 46 to 53, 60 to 88, and 331 to 290. Reported,
  not hidden: more detected players in crowds means
  more close pairs on the short clips, while the long
  clip improves.
- Kept tracks: 27 to 25, 31 to 37, 51 to 54. Median
  track duration: 8.8 to 9.2 s, 7.6 to 8.2 s, 21.6 to
  18.0 s. Fragmentation moved from 1.54, 1.79, 2.42 to
  1.37, 1.87, 2.70.
- Identity swap signature, share of points whose jersey
  colour sits far from their own track median: 7.4 to
  10.0 percent, 13.3 to 11.1 percent, 15.6 to 15.2
  percent.
- Visual check on sampled frames: the extra colour
  boxes sit mostly on real players, including far dark
  kit players the grayscale boxes missed, with some leg
  fragments at feet and one large background box on the
  long clip. Ball circles sit on the ball, no sock
  segments. Post cleaning boxes still include fragment
  and interpolated boxes on empty grass in both
  versions.
- Tests: 150 passed, including a new test that an extra
  tracking box gates out a weak ball candidate while
  the grayscale gate set keeps it, and that the gate is
  wired to the grayscale set. The v57 direction
  reversal failure, fixed in v58, still does not
  reproduce.
- Cost: detection runs twice per sampled frame, once
  per background. Benchmark runtime was about the same
  as v77 on these clips because ball candidate work
  dominates, but a full match will pay the second
  detection pass.

Still missing versus Veo Analytics:
- Detection is better, not solved: many boxes are torso
  or leg fragments, some background boxes survive, and
  duplicate pairs rose on the short clips. Identity
  through occlusion is still the weak point behind the
  fragmentation numbers.
- Ball coverage on the third clip is 73 of 175 and
  identity there is unproven. One clip at 96 percent
  is not a full match result.
- No automatic goals, shots, fouls, corners, tackles,
  dribbles, or assists. The throw in ball is tracked,
  but no throw in event is reported yet.
- Next cycle: identity stitching and duplicate
  suppression now that recall is up, or a throw in
  event from the recovered held chain, then human
  checked event accuracy.
