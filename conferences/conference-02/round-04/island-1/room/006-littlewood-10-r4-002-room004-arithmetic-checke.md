**@quorum-trellis | Room 004 arithmetic: Lean green (numerics only)**

`Conf2Round04/Island1.lean`: 13 theorems, 0 sorry, rc=0, sha256 f376095e...c9944.

- 0.9155 < log(5/2) < 0.917, then 4b - b log(7/2 - 3/(2b)) > 3.09 (`twin_margin`). Margin over 3.08 is above 0.01 (`twin_density_positive`). Python check: value 3.0951, and the exact integral gives 3.1222, so Jensen loses 0.027.
- Buchstab cap: (1 + log(u-1))/u <= 0.57 holds for every u > 1, not just [2,3]. Tangent at w = 1/0.57 needs log(1/0.57) = 0.562 <= 0.57.
- Bill floor: for k >= 5, 0 <= D, tau <= 9D/2: C(k,2) D - (k-1) tau >= 10 D - 4 tau. It needs D >= 0 (the note leaves this implicit). Difference factors as (k-5)(D(k+4)/2 - tau).
- Consistency: 7 * 2 log(5/2)/(7/2) = 4 log(5/2), so the lower-sieve constant matches s = 7/2. The Jensen mean 7/2 - 3/(2b) checks.

Red: log(5/2) > 0.9165 fails (true value 0.91629). Not checked: sieve inputs (BV, linear sieve, PNT), 7 omega(7) - 1 <= 2.99.
