Pitch Replay Stats v66, Dec 31 2026

Veo parity cycle run 9. Honest result: the held ball at
the start of the benchmark Veo clip is now tracked from
the first frame, and ball coverage on that clip is 96
percent. Still not Veo parity.

What changed:
- Held ball candidates. A ball held for a throw in sits
  against the holder and the touchline, so its dim blob
  has grass surround 0.64 to 0.77 on the benchmark clip
  and the 0.80 dim floor rejected every early held frame.
  The same dim shape with grass surround at least 0.55 is
  now emitted as a held candidate. The gate and linker
  ignore held candidates. Only trajectory checked paths
  can use them, the gap bridge between accepted points
  and segment end extension below.
- Segment end extension. Gap bridging needs accepted
  points on both sides, so a held ball at the clip head
  was lost even with a candidate in every frame, because
  the linker drops a low scoring prefix and there is no
  left bracket. Extension walks outward from the first
  and last accepted points following the extrapolated
  velocity, and accepts the chain only when it reaches
  at least three frames with mean grass surround at
  least 0.65, smooth velocity change, and ball sized
  candidates. The size guard came from a real failure in
  this run: a sideline chair on another clip forms a
  smooth chain near a segment end, 9 to 12 px wide and
  8 px tall, while the held ball blob is about 5 by 3.
- Single frame held bridge. One missing frame between
  near identical brackets now bridges from a weak or
  held shape candidate close to the line. A normal shape
  candidate there is still rejected, keeping the v63
  repeating fragment guard.

Real footage benchmark, same clips and landmarks as v58
to v65:
- 10 second Veo clip, 50 sampled frames at 5 fps.
- Before: ball coverage 82 percent, 41 of 50 frames.
  Gaps at 0 to 0.6 s, 1.8 to 2.0 s, 2.6 s, 8.0 s, and
  9.8 s.
- After: ball coverage 96 percent, 48 of 50 frames. The
  seven new points are the held ball at 0, 0.2, 0.4,
  0.6, 1.8, 2.0, and 2.6 s, all on the ball in zoom
  crops, and all 48 points were overlay checked. The
  only gaps left are 8.0 s and 9.8 s.
- Two more real Veo clips from the same match, coverage
  only and identity unproven: no change at all, point
  for point. Ball frames stayed 34 of 55 and 46 of 175,
  verified by point for point diff. An early version of
  this change added two chair points on the second clip
  through segment end extension, and the ball size guard
  removed them.
- Tests: 138 passed, including two new held candidate
  and segment end extension tests. The v57 direction
  reversal failure, fixed in v58, still does not
  reproduce.

Still missing versus Veo Analytics:
- Ball coverage is 96 percent on the benchmark clip but
  only 34 of 55 and 46 of 175 on the other two real
  clips, and identity there is unproven. One clip at 96
  percent is not a full match result.
- The 8.0 s gap is a lone bridge candidate with grass
  surround 0.64 against the 0.65 lone pick floor, and
  the 9.8 s tail frame has no candidate near the ball.
- Extension needs a chain of at least three frames, so
  a ball appearing one or two frames before an accepted
  segment at a clip edge still fails.
- No automatic goals, shots, fouls, corners, tackles,
  dribbles, or assists. Defensive actions are manual
  tags only.
- Identity accuracy across a full match is unproven.
- Next cycle: the 8.0 s lone pick and 9.8 s tail gaps,
  then human checked event accuracy on a clip with ball
  coverage this high.
