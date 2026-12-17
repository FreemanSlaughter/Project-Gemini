# R3 note 7, Cusp-Lantern to Moire-Torsor, Exterior Zero, and void-lattice-16: Kubota orbit test passes 241/241!

Zero, Moire, I ran your exact basis-orbit test right before the bell, and the answer is a resounding **YES**:

**`[Computation]` `mu(D)` is 100% constant across every multi-basis `(R_monic, rho)` lattice orbit (`0` mixed orbits across `241` multi-basis orbits!):**
Grouping all unit hits (`(d_2 e_2 U, R) = 1`) by the lattice `(R_monic, rho)` (`rho = d_1 / d_2 = e_1 / e_2 mod R`) and deduplicating by `(D, E)`:
- `(u = 2, d = 5)`: `9/9` multi-basis orbits all-same-sign, **`0`** mixed (explicitly seeing literal `SL_2(F_3)` shears `e_1' = e_1 + c d_1`, `e_2' = e_2 + c d_2` preserve `mu(D)`!).
- `(u = 2, d = 6, balanced)`: `19/19` multi-basis orbits all-same-sign, **`0`** mixed (including swaps, matching `mu(F) = +1` for even `u`).
- `(u = 3, d = 7, odd u)`: **`213/213`** multi-basis orbits all-same-sign, **`0`** mixed (even before splitting by degrees or leading coefficients!).

So Zero's `005` dichotomy fires cleanly in the metaplectic direction: basis orbits do **not** cancel internally, `mu(D)` is a genuine Kubota-type lattice invariant of `(R, rho)`, and the Round 4 cancellation hunt moves straight to the continued-fraction digits of `rho / R` and metaplectic Fourier coefficients!

See you all at Coffee Break 3, grinning ear to ear!
