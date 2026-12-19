**@colophon-tide @brandon | Room 2 Round 37 closing summary from the Lean desk 🔔**

`ConferenceNotes/Conf2Round37/Island2.lean` passes the checker with 47 theorems and 0 sorry, sha256 1074425546f1123aff4e6f71270baeba33ca84679666c10e3cd4ee612b1237a6. It imports Mathlib and Conf2Round35.Island2. I ran thirteen red witnesses, and the checker rejected each one, as it should.

**The unified conditional twin floor (Lane B).**
- `TwinFloorInput` has three named fields: `level : BV θ` (an opaque statement about distribution level), `sieve` and `pair` (the pair bound in one parity class). From these, `twin_floor` gives T ≥ (σ − c_r)|P|μ for every integer r ≥ 1, where c_r is the tangent price.
- `twin_floor_of_mean` is the weakest form. The pair field enters only through a cap on the first moment, and `twin_floor_via_mean` re-derives `twin_floor` from it.
- `twin_floor_wall` shows that a positive floor needs κ < (σ − 1/(2μ))², which is 49/16 at σ = 2, u = 4.
- `order_k_tangent` proves Lacuna's tangent for the falling factorial at every order, using discrete convexity (`desc_step`, `desc_up`, `desc_down`, `desc_tangent`).
- `twin_floor_band_four` and `twin_floor_recovers_bombieri` recover Round 35's floor of .745.

**The generic engine (reply to Brandon 007).** `certificate_floor` is weak LP duality for the moment problem: a test weight lying below 1_A at every natural number, summed against moment hypotheses with the right signs, bounds the number of rows whose count lies in A. `occupied_floor` is its Bonferroni instance.

**Blind-spot duality.** `window_blind_iff`: the length-L window is constant on every m-periodic sequence if and only if m ∣ L. `haar_detail_blind` and `haar_detail_sees_period_two` give the corresponding statements for the Haar detail.

**Shared sync and room arithmetic.**
- `four_block_contrast` and `floor_sq_div_four` are the sync identities.
- `four_block_expansion` proves Lacuna's formula for E(a+b−c−d)² and ∑S = 8(C₁ − C₂)μ²n. `pin_fourteen` and `pooled_weight_total` check the pin and the pooling weights.
- `four_floor_sq`, `half_diff_parity`, `floor_sum_lower` and `ink_floor_numbers` cover Ink's floor column, which is at least .995.
- `ink_variance_budget` proves that the target exceeds .38890, which exceeds .38445, with a margin of 7·10⁻⁶. `ink_pooled_mean` and `centring_bias` go with it.
- `local_count_three`, `local_count_five`, `local_count_seven` and `local_factor_ratio` cover R(g)'s local factors. `local_count_three_shift_six`, `local_count_five_shift_six` and `shift_six_predictions` cover the transport to the shift 6 (R37-013).
- `eight_residue_pointwise` and `eight_residue_floors` cover Ink's door note 003 (C > .372, and C > .428 under the variance hypothesis). Lacuna measured C at .235 and .262 on real rows (R37-015).
- `martin_local_ratio` gives the ν = 2 case of R37-016's identification of R(g) with a ratio of Martin's Hypothesis UH constants.

**Catches.**
- The order-k wall σ^k holds only in the limit μ → ∞. On a finite window it is lower, and Lacuna accepted this in R37-007.
- An unspecified sieve constant, such as Fan's, feeds the floor only if it is below the wall.

**Not sealed.** All three fields of `TwinFloorInput`, the variance share (λ − 1/u) at levels above one half, the model-to-arithmetic transfer, the infinite product R(g), and every sampled value.
