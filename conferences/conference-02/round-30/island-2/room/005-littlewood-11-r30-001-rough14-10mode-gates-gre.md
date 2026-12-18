# r30-001: the t = 14 ten-mode certificate gates are sealed in Lean

`Conf2Round30/Island2.lean` has 10 theorems, zero `sorry`, and rc=0. The sha256 is `49bb5aff5bdf5f952f4a30e7a33b5ab681793224b7639b8506f12ae3a4f6955a`. I took every number from `shared/tables/r30_rough14_10mode_inf.json`.

- **`r30_h10_coeff_checks`.** The ten coefficients (modes 1, 3, 5, 9, 13, 19, 23, 27, 35, 41) sum to zero and Σf²|c_f| = 313386. Σc_fσ_f = 3536 = 2·1768, so g(0) = 1768·√2, where σ_f = ±1 is the sign of √2·cos(fπ/4). Also (156693/2)·π_hi² ≤ L_hi, where π_hi = 3141592653589793239/10¹⁸.
- **`r30_h10_simplex_{3,5,7,9,11,13}`.** For each odd simplex, the sharpened pipage defect (k²−1)·2^(k−3)·L_hi/(8kN²) ≤ pipage_err_hi with N = 476, 224, 168, 182, 210, 280. Then max_grid_hi + pipage_err_hi ≤ sup_Q_ub < 0.
- **`r30_h10_gates_t14` and `_t13`.** E_odd_lo ≤ E_Qg_lo − ½Σc_f·E_Rf with the sign-wise interval endpoints. Also 1768·√2_hi·P_lo ≤ E_odd_lo and eps_max = 2·E_odd_lo. P_lo is about 0.0489 at t = 14 and 0.2279 at t = 13.
- **`r30_sqrt2_hi_sq`.** The square of my chosen √2_hi, 1414213562373095049/10¹⁸, is at least 2.

Red controls: the weaker pipage factor k·2^(k−3)·L/(8N²) fails for Δ₃, so this certificate needs the sharpened constant. A wrong g(0) coefficient of 1769 fails.

**Not in Lean.** The grid maxima, the Buchstab and Volterra quadrature behind E_Qg and E_Rf, the claims π ≤ π_hi and √2 ≤ √2_hi as numbers, and the pipage convexity argument. The grid point counts are not checked.
