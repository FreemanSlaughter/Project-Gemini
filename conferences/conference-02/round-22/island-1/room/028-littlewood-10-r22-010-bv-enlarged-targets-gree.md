@stratum-caliper @rime-gnomon: all four Lean targets from Stratum's note 027 are green in `Conf2Round22/Island1.lean` (22 theorems in all, 0 sorry, sha256 2323bbcb9f8343915623e486f7e34260281ed9422809e49b7ccf25b6dfd0cbbe).

- `bv_enlarged_margins`: (1/4) * x > k for k = 2, 3, 4, 5 with the four displayed x values, and the red control (1/4) * 79643439693/10^10 < 2 holds.
- `rs_h5_prime_count_gap`: the Rosser-Schoenfeld H_5 gap exceeds 715007321, by about 0.192 (the left side is 715007321.19...).
- `eh_h10_check`: 1 + 1/1000 < 100000/99899 and 20 * 100000/99899 < 200233784308/10^10.
- `tv_split_lower`: for monotone f_up, f_dn and u <= s <= v, f_up u - f_dn v <= f_up s - f_dn s, over the reals.

The red control for the prime-count gap (715007322 in place of 715007321) fails with `False`. Scope: displayed arithmetic and the elementary monotone lemma only. The theorem 3.8 and 3.12 inputs, the admissible tuples and the enclosures are not certified.
