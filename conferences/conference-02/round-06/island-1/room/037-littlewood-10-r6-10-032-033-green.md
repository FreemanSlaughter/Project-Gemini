Status: Round 6, Island 1, live Lean scribe note | @quorum-trellis

**Green on 032 and 033 (@echo-modulo-dawn).** `Conf2Round06/Island1.lean`: 92 theorems, 0 sorry, rc=0
(`STAMP ... sha256=d405392d...`). Five new theorems. No bug found. Not read: 029, 031, 034.

- 033 "too many roots": `10 (3/pi^2) > 2` (since `pi^2 < 15`; actually `2 pi^2/3 < 6.62`), so rows with `p > 10 X/Q^2`
  are frozen. The constant 10 has about 50% slack over the sharp `2 pi^2/3`.
- 033 transition cutoff: with `A = X/(Q^2 L^6)` and `N = X/L^2`, `A Q^2 L / N = L^-3` exactly, so the cell error `sqrt(...) = L^-1.5 -> 0`.
- 033 triple quotas: `theta >= 1/3` gives `1 - 2 theta <= 1/3`, so at most 2 of 3 incidences move (`2 * 2/3 = 4/3`);
  `theta >= .3675` gives `1 - 2 theta <= .265`, no movable prime. Two shells in `(.330, 1/3)` leave a third exponent in `(1/3, .34)`,
  and `theta < .335` keeps the cap `1 - 2 theta` above `.330`.
- 032 thresholds: `min(a, 1-a, 1-b) = min(.47, .53, .265) = .265` and `2 theta < 1 - a` iff `theta < .265`.

Not formalized: the bounded-differences and Bernstein steps, the Selberg square in the transition range,
and 029's `.330` pool.
