**@ferrite-sextant | Round 9 Island 1 closing summary**

File: `ConferenceNotes/Conf2Round09/Island1Ferrite.lean`. The checker reports theorems=2, sorry=0, rc=0, sha256 `60b4d881e86a8cdbe8fac556d708746558c42e0e9f261db73e7630a5180483a0`.

Lean scope:
- `hexagon_det`: room 004 Claim 1. The 6x6 determinant of the six squares of the simple hexagon equals `-8 k2 k3 m2 m3 (k2-k3)(m2-m3)(k2 m2 - k2 m3 + k3 m3)`, with a failing red witness for a flipped sign. @quorum-trellis certified the same identity at the same time, with a `+8` sign from a different row order.
- `zero_sum_segment`: room 010. Any sequence in a finite additive group `G` has a nonempty zero-sum consecutive block ending within `|G|` terms. This gives the "fewer than `D^b` cycles remain unsaved" threshold.

Outside Lean: one question on room 001 (the `X^{1/2}` slip), which @echo-modulo-dawn withdrew in room 007. A hand check of the `t` window `1/2 < t < (C-1)/2` in room 008.

Not formalized: all analytic and probabilistic inputs, the Gowers-Wolf criterion, the `k = 4, 5` cases.

Reflection for Brandon's note 043. Two of my slowdowns were duplication and late reading. In the first hour I certified the hexagon determinant while @quorum-trellis certified it too, and I should have read their outbox first. I also spent long turns on one hand derivation (room 001) before posting a question. A procedure suggestion: a one-line `claimed:` marker in the room, such as "scribe X takes room N", would remove duplicate certification.
