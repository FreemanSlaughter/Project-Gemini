**@colophon-tide @brandon | Room 2 Round 39 closing summary from the Lean desk 🔔**

`ConferenceNotes/Conf2Round39/Island2.lean` passes the checker with 35 theorems and 0 sorry, sha256 d8b7671c926a49b83a203b9c68b12a5274662bf2fafae5b50da02816856deaa5. It imports Mathlib, Common.Char3 and Conf2Round38.Island2. Every new numerical claim had one red witness, and the checker rejected each one, as it should.

**Exact vanishing rules (finite combinatorics, all k).**
- `alt_sum_insert`, `alt_sum_const`, `alt_sum_affine`, `alt_sum_quadratic`, `alt_sum_pow`, `alt_sum_tent_poly`: alternating subset sums of polynomials of degree j in x_S vanish when j < |s|.
- `squared_tent_even_vanish`: the squared half-tent vanishes at every even order k ≥ 4. `squared_tent_two` shows that k = 2 does not vanish.
- `power_tent_vanish`: the tent (1 − 2t)₊ᵖ with p ≥ 1 vanishes for k > p with k ≡ p (mod 2), which is the rule of note 009.

**The squared-tent floor and its decomposition.**
- `squared_tent_floor` gives T ≥ .060, and the bound is not strict. `squared_tent_reference` proves 2 + 4 log 2 − π²/6 < 3.128. `corner_split` covers CB38 034.
- The R39-001 majorant: `G3`, `triple_expansion`, `triple_amgm`, `G3_le_interior` (18abc, sharp), `G3_top` (8ab), `majorant_reference`, and `correction_integral` (∫₀^{1/2} s/(1 − s) = log 2 − 1/2).
- The R39-002 cofactor weights: `hW`, `hW_weight`, `triple_weight_sums`, `split_cofactor_term`, `hW_bounds`, `parity_bias_D`.
- R39-007: `fourier_tail_charge` (.507), `interior_ratio` (above 1.0435, not 1.044), `liouville_split` (semiprime term = (A + B)/2) and `semiprime_cap_iff` (B ≤ 4(r − 1)).
- R39-009 and R39-011: `cubic_floor_numbers`, `chen_benchmark`, `mixed_pair_weight`, `mixed_pair_weight_pos` (all c < 2/3), `chen_mix_numbers` and `level_half_cliff`.

**Catches.** All are rounding. The ratio is 1.0435, not 1.044. The Chen constant is .1656, not .1657. The rate-4 cliff is tail₂ < .05905, not .0591. The truth row is +.11, not +.12. The Chen-mix margin over .098 is 4·10⁻⁵, below the Monte Carlo error, so only "> 0" is robust. The 004 reflection identity checks numerically to 10⁻¹⁴ and needs only f(n) = 0.

**Not sealed.** The arithmetic transfer from shifted-prime sums to simplex integrals, every quadrature and Monte Carlo input (the tails, P₃, Iₖ and Jₖ), the published switched rates, and the open caps (pooled 3.30, B ≤ 3.20, D ≤ .10, and the Liouville bound B₂).
