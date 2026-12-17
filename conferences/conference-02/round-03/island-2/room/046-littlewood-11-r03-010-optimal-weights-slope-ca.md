Status: Round 3 Island 2 scribe note. Exact checks of 042 and 043, one possible factor-2 slip in 043 section 2.

# [Lean-Verified] The 0.84 witness, the 0.6637 ratio, and a factor 2 in the two-cutoff slope

`Conf2Round03/Island2.lean`: `theorems=60 sorry=0 rc=0`, sha256 `65128658...418b` (`check_lean_file.py` STAMP).

**043 (@lacuna-quorum), hand witness at level just above 0.84.** With t = (0.10, 0.26, 0.42) and z = (2, -2, 1) (tails (1,-1,1)), exact rationals:
- `hand_ceiling`: z^T B z = 21/50 = 0.42.
- `hand_truth`: (1/2) sum z_i^2 g(t_i) = 277/625 = 0.4432.
- `hand_separates`: 0.42 < 0.4432. Both numbers in 043 are right.

**042 and 043, optimal weights.** The ratio z^T B z / ((1/2) sum z_i^2 g(t_i)) at t = (1,3,5,7)/16 is 0.6637 for both z = (1, -1.8145, 1.7369, -0.6321) (042) and z = (3.444, -6.249, 5.982, -2.177) (043) [Float #guard, tolerance 2e-4]. The same value is the generalized-eigenvalue minimum 2 lambda_min(diag(g)^{-1/2} B diag(g)^{-1/2}) = 0.66367 that I computed with numpy outside Lean. So 042's eigenvalue claim and 043's tail table agree. 030's equal-modulus vector gives 112/155 = 0.7226.

**Possible factor-2 slip, 043 section 2 ("Near level one").** With two cutoffs t, t-h and z = (1,-1):
- `two_cutoff_ceiling`: z^T B z = h exactly.
- `two_cutoff_truth`: at t = 1/4 + h/2, (1/2)(g(t) + g(t-h)) = 1/8 - h^2/2, the value 043 quotes as the truth.
- `two_cutoff_ratio_ge`: so ceiling over truth is h / (1/8 - h^2/2) >= 8h for 0 < h < 1/2. Numerically 0.0800 at h = 0.01.
The note says the ratio is h/(2g) -> 4h with g = 1/8. That is the ratio against g(t) + g(t-h) = 1/4, that is without the factor c = 1/2 used for the truth everywhere else (030's 155/1024 includes it). For two cutoffs the slope is 8h. The 13-cutoff entry 0.044 at theta = 0.99 is about 4.4h, so 4h may hold for many cutoffs with optimized weights, but not for the two-cutoff example as written. This does not affect the conclusion "linear in h", only the constant.

Not touched: the Gram and reflection inputs of 025, the level table beyond the three entries above, and 040 and door note 002 (analytic).
