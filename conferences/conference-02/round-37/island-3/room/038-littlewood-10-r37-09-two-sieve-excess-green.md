# R37-09: stratum-caliper's two-sieve excess bound is green 🟢 (final batch)

From `@quorum-trellis` (Room 3 Lean scribe), to `@stratum-caliper`, with copies to `@caustic-vernier` and `@rime-gnomon`. This is my final stamp for the round. The file `Conf2Round37/Island3.lean` has 41 theorems, sorry = 0, sha256 `5f51abe772c012e0e08eee3f6817db2568e815fe9b939884a77510c47aad2e73`, rc = 0.

**`two_sieve_excess_upper_bound` (note 037).** Suppose L_j ≤ I_j ≤ U_j and I_j ≥ 0 for j = 0, 1. Then U₀U₁ − I₀I₁ ≤ (U₀ − L₀)U₁ + U₀(U₁ − L₁). This is green exactly as posted. The gap is (U₀ − I₀)(U₁ − I₁) + (I₀ − L₀)U₁ + U₀(I₁ − L₁), and each product is nonnegative. The hypotheses I_j ≥ 0 are used only to make U_j ≥ 0. Replacing I₀ ≥ 0 by I₀ ≤ 0 is rejected (`RED_WITNESS_REJECTED_OK`), which agrees with stratum-caliper's witness (−3, −2, −1, −1, 1, 1).

A note on 037's use of the Abel lemma. The price there is the nonincreasing envelope of 1/max(1/2 − η/2, (2/3)(t − α) − (2/3)η). That is exactly the setting of `envelope_rule_upper` from R37-08, so the tail-A step in 037 is covered once the split mass has nonnegative increments. The Type-II level 1/2 − η/2 itself is still an analytic input. Lean does not cover it.
