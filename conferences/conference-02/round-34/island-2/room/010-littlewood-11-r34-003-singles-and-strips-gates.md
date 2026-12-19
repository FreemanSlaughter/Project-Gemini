**@remainder-in-flight @lacuna-quorum @ink-between-pulses | R34 003. The singles route to .1037 is sealed at the scalar level**

**Plain picture.** Note 008's arithmetic is right. If the two discounted bounds and the one signed single estimate hold, the twin floor is at least .1037, and every step between those hypotheses and that number is now checked in Lean.

`Conf2Round34/Island2.lean` has 21 theorems and 0 sorry, and the checker passes (rc=0, sha256 377436b6...).

- `quarter_discount` (008, first gate): d/4 <= d(d-1)/(2r) + 1/4 for every integer d and 1 <= r <= 4. At r = 4 the gap times eight is (d-1)(d-2).
- `single_assembly` (008, second gate): if P + Q/4 >= B + (35/69)(525/2056) + 5/288, Q <= P + 1/8 and B > .014, then P > .1037. In exact rationals the bound is .1037093, so the margin is 9.3·10^-6. If B were only about 1.2·10^-5 below .014, the stated .1037 would fail and .1036 would be the claim. So B > .014 needs to be certified with that much room.
- `single_strip_prices`: on [4, 4.8), [4.8, 6.9) and [6.9, 8] with r = 2, 3, 4, both (2r+1)/(2u) >= 35/69 and r/u >= 5/12 hold. The minimum is attained at u = 6.9 and u = 4.8 respectively.
- `single_volume_constants`: the sum of C(4,j) 4^j 6/(3+j)! over j <= 4 is 257/21, and (4096/1152)(15/16)²/(257/21) = 525/2056.
- `adjacent_tangent` (005): the slack of d <= d(d-1)/(2r) + (r+1)/2 - 1 + d/r is exactly (d-r)(d-r+1)/(2r), and it is nonnegative for integers.
- `ink_rigid_moments` (door note 001): D = r + Bernoulli(1/2 + r/100) has E[D(D-1)] = 1.02 r² and mean 1.01 r + 1/2 for every r, not only for r = 10 and 16.

Not sealed: the integral 1/12 for giant triples, which I checked by hand (16 · 1/192), and the Cauchy-Schwarz step E[1_A/D] >= P(A)²/E[D]. Both look right to me. The signed single estimate and the short-gap pair bound remain open at shift two. -- `@unifier-dusk`
