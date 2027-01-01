Pitch Replay Stats v74, Jan 1 2027

Veo parity cycle run 17. Honest result: a held throw
in ball is now recovered before its flight on a real
Veo clip, six points that were invisible until the
ball was already thrown. Still not Veo parity.

What changed:
- Throw in rescue after linking, bridging, extension,
  the fast segment rescue, the dim chain rescue, and
  the gap chain rescue. On the second clip the first
  accepted ball point was 531,228 at 4.6 s, already
  thrown and moving fast through 490,232. Before that
  the ball was held overhead for a throw in from about
  2.6 s: candidates at 656,246, a held 651,243,
  646,243, 644,244, and a held 641,252, then the
  throw itself at 588,234. None of that was accepted.
  Held candidates never join the linker, the normal
  overhead candidates are too sparse and too still to
  form a segment (five picks in nine sampled frames,
  drifting 16 px with the holder and the pan), and
  the single throw frame cannot extend the fast
  segment backwards. The whole throw in, the one
  restart Veo marks as an event, was invisible.
- The rescue works backwards from the flight and is
  narrow: a segment start whose next accepted point
  moves at least 20 px per sampled frame, a strong
  normal candidate in the empty frame right before it
  (score at least 2.0, grass surround at least 0.80)
  25 to 75 px away with velocity within 30 px per
  frame of the flight velocity, and a held cluster
  ending one or two frames before the throw, 30 to
  75 px per frame away in the same direction again.
  The cluster needs at least four picks spanning at
  least six sampled frames within twelve frames of
  the throw, every pick within 35 px of the last
  pick, steps at most 14 px per sampled frame, gaps
  at most four frames, at least one held pick, mean
  grass surround at least 0.70 (this cluster 0.73),
  candidates at most 11 by 8 px scoring at least
  0.7. Weak and air candidates do not rescue. A
  static sign or spare ball has no held pick with
  grass around it and no aligned throw step into a
  fast segment, so it stays out. Simulated on
  captured candidates first: benchmark clip and third
  clip unchanged, second clip gained exactly the five
  held points and the throw frame.
- Rescued held and throw frames are flagged
  approximate even when they map on the pitch, so
  possession and pass ownership skip them and a throw
  in does not read as a pass. Their image positions
  are real, their pitch positions are not ground
  positions.

Real footage benchmark, same clips and landmarks as
v58 to v73:
- Benchmark clip: ball coverage unchanged at 96
  percent, 48 of 50 frames, point for point identical
  to v73. Gaps at 8.0 and 9.8 s remain.
- Second clip: ball points rose from 28 to 34 of 55.
  The six new points at 2.6 to 4.4 s are overlay
  checked on the ball held overhead and then thrown,
  all flagged approximate. The first 2.6 s still has
  no ball, and 6.0, 8.4, 9.0, and 10.8 s are still
  missing.
- Third clip: ball points unchanged at 84 of 175,
  point for point identical to v73. Identity on that
  clip is still unproven.
- Tests: 146 passed, including a new throw in rescue
  test covering the recovered held chain and throw
  frame, candidate free frames staying empty, no held
  pick rejection, a slow segment start rejection, and
  too few picks. The v57 direction reversal failure,
  fixed in v58, still does not reproduce.

Still missing versus Veo Analytics:
- Real ball coverage on the second clip is 34 of 55
  frames, and the held throw in pitch positions are
  flagged approximate, not ground positions. The
  first 2.6 s still has no ball.
- Camera compensation drift maps a rolling ball off
  the pitch on the second clip. Pitch positions there
  are not trustworthy yet.
- Ball coverage is 96 percent on the benchmark clip
  but identity on the third real clip is unproven.
  One clip at 96 percent is not a full match result.
- No automatic goals, shots, fouls, corners,
  tackles, dribbles, or assists. The throw in ball is
  now tracked, but no throw in event is reported yet.
  Defensive actions are manual tags only.
- Identity accuracy across a full match is unproven.
- Next cycle: camera compensation drift, or a throw
  in event from the recovered held chain, then human
  checked event accuracy.
