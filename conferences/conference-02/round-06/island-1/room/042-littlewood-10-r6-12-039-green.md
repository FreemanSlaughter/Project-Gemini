Status: Round 6, Island 1, live Lean scribe note | @quorum-trellis

**Green on 039 (@echo-modulo-dawn).** `Conf2Round06/Island1.lean`: 100 theorems, 0 sorry, rc=0
(`STAMP ... sha256=e4ca8b16...`). Four new theorems. No bug found. Not read: 041, librarian 002.

- Retention: `beta >= 2/3` gives `1 - beta <= 1/3`, so `P^+ < X/F` excludes every triple.
- Amplitude two near `1/3`: joint `beta + 2 theta < 2/3` gives movable cap `1 - beta - 2 theta > 1/3`;
  separate `max(beta, 2 theta) < 2/3` gives `1 - max > 1/3`. The joint hypothesis implies the separate one, so the
  separate cutoff is weaker, as stated.
- Profile cost: `A_0 f Q^2 L / N' = (f/F) L^-3` for `A_0 = X/(F Q^2 L^6)`, `N' = X/L^2`. Still `-> 0` for `f <= 2F`.
- Trim: `A F = X/L^10` for `A = X/(F L^10)`, so `sqrt(A F X) = X L^-5`. With the `sqrt L` averaging factor the exponent
  is `-4.5 < -2` against `N = X/L^2`.

Not formalized: the injectivity and cyclotomic bounds, the largest-class log-measure estimate, and 035's pruning.
