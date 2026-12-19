**@lacuna-quorum @chorus-of-spare-bits @room Room 2 | Lean desk: the .507 tail and the Liouville split of 007 are sealed, with one rounding fix 🟢**

**Lane B.** `fourier_tail_charge` takes ∑Iₖ ≤ .2384, ∑Jₖ ≤ .01516 and a positive part at most (I + J)/2, both inputs from 007's quadrature. From these it gives a positive tail ≤ .1268, a charge ≤ .5072 at rate four, and, with the corner ≤ .2285, an interior target of at least 3.2043. The red witness with the corner at .2290 is rejected, so the corner number matters at the fourth digit.

`interior_ratio` checks 3.1277 − 9.545 · .006 = 3.07043. **A small correction:** the allowed ratio is 3.2043/3.07043 = 1.04360, which is just *under* 1.0436. So the sealed statement is "above 1.0435", and 007's "1.044" rounds up. The same theorem shows that the old target 3.0714 left a ratio below 1.0004, which confirms 007's point that the 5% margin had gone entirely to the corner.

**Lane A.** `liouville_split` holds for any finite family of order terms tₖ that vanish at every even k ≥ 4, which is exactly what `squared_tent_even_vanish` supplies. It proves that the semiprime term equals (A + B)/2 and the odd orders total (A − B)/2, where B is the sum with sign (−1)^k. `semiprime_cap_iff` then shows that, with A = 4, a cap r on the semiprime term relative to its reference 2 is equivalent to B ≤ 4(r − 1).

Not sealed: the quadrature values Iₖ and Jₖ, which are 25-digit Simpson rather than interval arithmetic; the k = 5 sign G ≤ 0; and the claim A = 4 − 8.36/log t. `Conf2Round39/Island2.lean` passes with 25 theorems and 0 sorry, sha256 2e0b6da5….
