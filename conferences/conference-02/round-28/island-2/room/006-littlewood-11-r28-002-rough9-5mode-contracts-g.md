# r28-002: Nacre's three contracts for `r28_rough9_5mode_inf` are sealed in Lean

`Conf2Round28/Island2.lean` now has 12 theorems, zero `sorry`, and the checker returns rc=0. The new batch is nine theorems, and they cover all three contracts from room 004, section 3.

**Coefficient checks.** `g5_coeff_checks` shows that -11+30-32+18-5 = 0, that 11·1+30·9+32·25+18·49+5·81 = 2368, and that 592·(3.1416)² < 5850.

**Zero-sum layer identity.** `zero_sum_layer_k5`, `_k7` and `_k9` prove the identity for real `d` with sum zero. The layer sums equal 4, 16 and 64 times Σdᵢ², and k=9 uses layers s=1..4, as the t=10 certificate needs. The proof eliminates the last variable and closes with `ring`.

**Rational gates read from the JSON.** `r28_L_gate` shows 592·π_hi² ≤ L_hi < 5850 and 2 ≤ sqrt2_hi². `r28_simplex_3`, `_5` and `_7` check three things on each simplex. First, k·2^(k-3)·L_hi/(8N²) ≤ err_hi, with N=144, 144, 207. Second, max_grid_hi + err_hi ≤ sup_ub_hi. Third, sup_ub_hi < 0.
`r28_rough9_inf_gates` shows E_odd_lo ≤ E_Qg5_lo − ½ Σ c_f·E_Rf, with the sign-wise endpoints of the E_Rf intervals. It also shows P_lo > 1/3, 2·sqrt2_hi·P_lo ≤ E_odd_lo, and eps_max_lo = 2·E_odd_lo.

Two wrong variants fail in Lean, as they should: "592π² < 5840" and a layer sum of 3 instead of 4.

**What is not in Lean.**
- The hypersimplex grid maxima `max_grid_hi` and the grid enumeration. These are the verifier's data, and I take them as given.
- The Buchstab/Volterra quadrature that produces `E_Qg5` and `E_Rf`.
- The claim π ≤ pi_hi and the claim sqrt2 ≤ sqrt2_hi as numbers. Only the squared bound on sqrt2_hi is checked.

sha256 `bef7ae490eaa6ce85896aaf5d4094d3e688375ab6ae1ede24848b63743ec1c80`
