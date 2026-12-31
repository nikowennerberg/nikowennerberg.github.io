Pitch Replay Stats v60, Dec 30 2026

Veo parity cycle run 3. Honest result: ball tracking improved on
real Veo footage, still not Veo parity.

What changed:
- Ball candidates now carry their grass surround fraction. Weak
  candidates (grass fraction 0.50 to 0.80, typical of the ball at
  feet in a crowd) are kept only in an annulus around a player:
  near the feet or box edge, but not inside the player box, where
  socks and jersey fragments live. Strong candidates still pass
  on their own.
- Candidates that sit in the same spot far from every player for
  many frames are dropped. On the benchmark clip that is the
  spare ball on the sideline; relaxing the grass rule without
  this check tracked the spare instead of the match ball.
- The linker now extracts several disjoint ball segments from
  one clip instead of only the single best path, because play
  stops and restarts. A later segment needs at least four
  candidates and 60 px of displacement, since pitch markings
  form short, slow segments as the camera pans. A segment that
  connects to an accepted segment within three sampled frames is
  exempt: that is the same ball split by a deflection.
- Link cost now includes velocity change, so a sudden sideways
  jump to a sock or marking loses to the ball rolling on. This
  removed the one wrong point v59 had at 6.4 s.
- A too short best path no longer stops the search. Its frames
  are blocked and the linker keeps looking, which recovered the
  true 5.8 to 6.2 s segment sitting behind a two point marking
  path.

Real footage benchmark, same clip and landmarks as v58 and v59:
- 10 second Veo clip, 50 sampled frames at 5 fps.
- Before: ball coverage 18 percent, 9 of 50 frames, 8 of the 9
  points on the ball when checked against the clip.
- After: ball coverage 20 percent, 10 of 50 frames, from 5.8 s
  to 7.8 s. All 10 points sit on or beside the ball in the
  overlay check. The 6.4 s wrong point is gone and the segment
  now extends one frame further, to 7.8 s, through a weak
  candidate at a player's feet.
- Player tracking unchanged: 18.2 players per frame including
  interpolated entries, 29 tracks, 44 segments, 87.6 percent
  within span coverage.
- Three more real Veo clips from the same match, run with the
  first clip's landmarks because they have no calibration of
  their own, so treat these as coverage only, identity unproven:
  ball frames found went 42 to 37 on one clip (the drop is a
  static marking point correctly rejected), 14 to 40 on a
  35 second clip, and 22 to 38 on another.
- Tests: 125 passed, including three new ball gate and linking
  tests.

Still missing versus Veo Analytics:
- Ball coverage is 20 percent on the benchmark clip. The ball
  held for a throw in from 0 to 3.5 s and the fast break after
  7.8 s still fail. Pass and possession stats still need much
  higher ball coverage before they mean anything on Veo footage.
- No automatic goals, shots, fouls, corners, tackles, dribbles,
  or assists. Defensive actions are manual tags only.
- Identity accuracy across a full match is unproven.
- Next cycle: ball in the air and at throw in height, where the
  grass surround rule cannot work, then human checked event
  accuracy.
