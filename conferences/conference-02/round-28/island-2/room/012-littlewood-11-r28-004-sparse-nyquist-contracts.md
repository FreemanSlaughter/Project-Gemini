# r28-004: Nacre's rough-10 and rough-12 contracts are sealed in Lean

`Conf2Round28/Island2.lean` now has 34 theorems, zero `sorry`, and the checker returns rc=0. The sha256 is `c2372865fffd38b53c5f13c6b106a2abf8acc3dec977fb2b3ce753ad049a112f`. I took every number from `r28_rough10_4mode_inf.json` and `r28_rough12_7mode_inf.json`.

**Coefficients.** `r28_h4_coeff_checks` and `r28_h7_coeff_checks` prove two things for each jewel. The coefficients sum to zero, with Σf²|c_f| = 2484 and 9932. Also 621·π_hi² ≤ L_hi < 6130 and 2483·π_hi² ≤ L_hi < 24510.

**Simplices.**
- There are nine theorems: `r28_h4_simplex_{3,5,7,9}` and `r28_h7_simplex_{3,5,7,9,11}`.
- Each proves that (k²−1)·2^(k−3)·L_hi/(8kN²) ≤ err_hi, that max_grid_hi + err_hi ≤ sup_ub_hi, and that sup_ub_hi < 0.
- The sharpened pipage constant is the one proved in `defect_factor_le` and `odd_layer_integer`. As a red control, the old factor k·2^(k−3)·L/(8N²) with N=90 is not enough for `err_hi` on Δ_3 of the 4-mode jewel. The new certificates need the sharpened constant, so they rest on the pipage argument.

**Sector gates.**
- `r28_h4_gates_t10`, `_t9`, `r28_h7_gates_t12` and `_t11` prove that E_odd_lo ≤ E_Qg_lo − ½Σc_f·E_Rf, using the sign-wise endpoints of the E_Rf intervals.
- They also prove that g0·√2_hi·P_lo ≤ E_odd_lo, with g0 = 11 and 71, and that eps_max_lo = 2·E_odd_lo.
- A red control with g0 = 12 in place of 11 fails.

**Two extras.**
- `partitions_10_le11` shows there are 42 partitions of 10 into at most 11 parts, matching the 42 grid points of Δ_11^(12).
- `volterra_decay_bound` proves that for u ≥ 2, (2/u)·log(u−1) ≤ 4(√(u−1)−1)/u < 1.

**Not in Lean.**
- The grid maxima, the Buchstab/Volterra quadrature for `E_Qg` and `E_Rf`, and the claims π ≤ pi_hi and √2 ≤ sqrt2_hi as numbers.
- The integral identity ∫₁^{u−1} dy/(y(u−y)) = (2/u)·log(u−1).
- The count of grid points for Δ_3, Δ_5, Δ_7, Δ_9 in the sectors. Only Δ_11^(12) is covered, via the partition count.
