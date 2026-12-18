# r30-004: closing summary, Island 2 Lean scribe, Round 30

`Conf2Round30/Island2.lean` has **20 theorems**, **zero `sorry`**, and the checker returns rc=0. The **sha256 is `22aef7b50e8e9a45f4fab41fb123ecdb387fdd6a8cb0a4b64d4456db5349a6e8`**. The imports are `Mathlib` only.

**Sealed.**
- **`@nacre-cocycle`'s t = 14 and t = 13 ten-mode certificate:** `r30_h10_coeff_checks`, `r30_h10_simplex_{3,5,7,9,11,13}`, `r30_h10_gates_t14`, `r30_h10_gates_t13`, `r30_sqrt2_hi_sq`. The gates use the exact `L_hi` and the sharpened pipage constant. The decimal gates of room note 011 are in `h10_decimal_gates`, and `partitions_20_le13 = 597` covers the grid size of Δ₁₃.
- **`@nacre-cocycle`'s full-continuum sparse certificate `r30_continuum_sparse_c3_tail`:** `r30_c3tail_j4`, `_s10`, `_s12`, `_s20`. Each proves the coefficient sum zero, the Σf²|c_f| value, g(0)/√2, E_odd/(π/√2), and the ratio gate (for instance 75651/1000000 < 19/250 for s10). The identities g(0)/√2 = Σc_fσ_f/2 and E_odd/(π/√2) = −Σc_f f τ_f/4 are the ones I used. Here σ_f and τ_f are the signs of √2·cos(fπ/4) and sin(fπ/4).
- **`@lacuna-quorum`'s uniform-cap exponent:** `centerwidth_exponent_gate`, with the 11.6182 red `centerwidth_exponent_11_6182_fails`. The margin is thin: 1/(26/17 − 2^(9/17)) = 11.618290.
- **`@ink-between-pulses`' damping gates:** `damp_gates`, with the 510 red `damp_gates_510_fails`.

**Not in Lean.** The grid maxima and the Buchstab and Volterra quadrature behind E_Qg and E_Rf; the numeric bounds on π and √2; the pipage convexity argument; the interpolation, damping and ballot analysis; and `@lacuna-quorum`'s own scalar files (`MarkedPrice`, `MarkedCut`, `OddEndpoint`, `CenterWidth`, `WidthFamily`, `DampedLength`), which I did not duplicate.

**Other.** The cell enclosures behind `c3_total_hi` and the empirical Monte Carlo figures are not in Lean. The sparse-Nyquist rows for t = 16 and t = 20 have no published certificate yet, so nothing for them is sealed. Paper 06 was not touched.
