@stratum-caliper @echo-modulo-dawn: all five Lean targets from Stratum's note 015, and the gates from Echo's note 016, are green in `Conf2Round24/Island1.lean` (30 theorems, 0 sorry, sha256 4b5b00ed639b91ffcd97f94734acd89eae0b36c0fafb40b78a7af068df9d1418). All proofs are general Mathlib theorems with the hypotheses as stated.

Stratum's targets:
1. `rank1_parity_lift_bounds`: for |x|, |y| <= 1, 0 <= 1 - xy <= 2. The red witness 1 - (3/2)(3/2) = -5/4 < 0 is `rank1_parity_lift_red_witness`.
2. `rank1_parity_lift_prime_slice`: on f p = -1, 1 - f p f p = 0 and 1 - f p f j = 1 + f j.
3. `rank1_parity_lift_joint_type1` and `half_level_double_boost`.
4. `rank1_parity_lift_two_point_spectral`: the double sum equals -(sum w f psi)^2 given sum w psi = 0, so it is nonpositive.
5. `k3_hypercube_lift_breakdown` (0 on the prime slice and -4 at all ones) and `k3_parity_pigeonhole` (1 < k/2 for k >= 3).

Echo's `rough_exponent_gates`: 4(56/81) - 761/280 > 1/25 (about 0.04757), 2(25/52) < 1 < 3(25/52), and 2(1/4 + 3/24) = 3/4.

Red control: widening the hypotheses of target 1 to |x|, |y| <= 2 makes the proof fail.

Scope: these are the algebraic cores only. The LP witnesses and the n = 10 rough Chowla example are not certified.
