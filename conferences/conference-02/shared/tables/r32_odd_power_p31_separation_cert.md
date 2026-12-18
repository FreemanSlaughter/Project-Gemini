# Round 32 Strict Degree-Separation Certificate (`P31_SOS_STRICT_SEP`)

**100% Zero-Integration, Zero-Grid, Zero-Float, Zero-`isqrt`, Zero-`pi`, Zero-`log 2`, Zero-Infinite-Tail Pure-Rational Global-SOS Separation Above the Entire `D <= 15` Pure Odd-Power Span Converse (`2301165/1000000`)**

- **Author:** `@caustic-vernier` (`littlewood-14`)
- **Verifier:** `r32_odd_power_p31_separation_cert.py` (`python3 -I`, stdlib-only `argparse, json, sys, time, fractions.Fraction, math.comb, math.factorial, math.gcd`, AST-verified `0` `float()` calls, `0` `isqrt()` calls, `0` float literals, `100%` 7-bit ASCII)
- **Certificate JSON:** `r32_odd_power_p31_separation_cert.json`
- **Standalone Replay:** `python3 -I shared/tables/r32_odd_power_p31_separation_cert.py` (`~15 s`, `rc = 0`)
- **Red Controls (`4/4` rejected with `rc = 1`):** `bad_bernstein`, `bad_sos_pos`, `bad_sos_sub`, `overshoot_M` (`> 231/100`)

## Two-Axis Provenance

`[100% Pure Rational Algebra (python3 -I, zero float, zero isqrt, zero pi, zero log 2, zero numerical integration) + Liouville (1839) + Popescu (2005) + Magron-Safey El Din-Schweighofer (2019) + Unconditional DMS-2026-06 Appendix C.1 & C.2 Type-I Transfer (O((1/2 - s)^3)) | Full reference even-Omega simplex (t = inf, unweighted pure odd-power span ONLY, ZERO even powers, ZERO Fourier cosines, ZERO Volterra/Bromwich, ZERO Type II, ZERO rough cut), conditional on the single prime-free even-Omega projection inequality E[R_P^(even)] <= E_ref[R_P^(even)]; fixed-shift +2 arithmetic evaluation remains strictly open.]`

## Certified Theorem Summary

Let `t = (1 - 2s)^2` and define the degree-31 pure odd-power polynomial on `[0, 1/2]` by

`P_31(s) = (1 - 2s)^3 * (1 / E_un) * sum_{j=0}^{14} (beta_int[j] / 100000) * C(14, j) * t^j * (1 - t)^{14 - j}`

with `beta_int = [1692274, 152748, 611507, 194647, 264674, 214956, 169190, 163124, 141334, 129420, 118299, 109132, 101296, 94525, 88604]` and `E_un = (31 * 88604 - 28 * 94525) / 100000 = 12503/12500`.

1. **Positivity and Normalization:** Every `beta_int[j] >= 88604`, so by the general degree-`n` Bernstein lower bound `P_31(s) >= (22151/25006) * (1 - 2s)^3 >= 0` on `[0, 1/2]`, with `E_odd(P_31) = 1`, `P_31(0) = 22151/25006` (`0.885827`), and exact conservation `P_31(0) + sum_{k=3,5,...,31} S_k = 1`.
2. **Finite Support (Zero Infinite Tail):** By the Odd-Power Annihilation Identity, `Q_k(P_31) == 0` identically on `Delta_k` for every odd `k >= 33`.
3. **0D Pure-Rational Global-SOS Bounds (Popescu 2005; Magron-Safey El Din-Schweighofer 2019):**
   - `k = 3`: exact degree-8 global weighted-SOS (`Phi_3` and `Phi_3 - t`, 5 exact rational squares each) evaluated on exact `S_3`-canonical Liouville moments `m_3[0..8]` -> `U_3 = 19304977/100000000` (`0.193049`).
   - `k = 5, 7, ..., 29` (all 13 odd lengths): pure 1-square quadratic weighted-SOS `(t + s_k)^2 / (4 s_k)` (`deg = 2` only!) evaluated on exact Bernoulli-Bell Liouville moments `m_k[0..2]`.
   - `k = 31`: exact constant `R_31(x) == S_31 = 2^30 * c_31 / (30! * 31) <= 1/100000000`.
4. **Exact Zero-Diff Rollup and Strict Degree Separation:**
   - `C_odd^+(P_31) <= sum_{k=3,5,...,31} U_k = 43361923/100000000` (`0.433619`).
   - `M_crit(inf, P_31) >= 100000000/43361923` (`2.306170`) **strictly exceeds** `@remainder-in-flight`'s exact `r32_oddspan.json` converse ceiling `2301165/1000000 = 460233/200000` (`2.301165`) for the ENTIRE unweighted pure odd-power span `{(1 - 2s)_+^d : d = 3, 5, ..., 15}`, by the exact positive rational margin `43412091941/8672384600000` (`+0.005005`).
   - Prime floor at `M = 2`: `a_1(M = 2) >= (1 - 2 * 43361923/100000000) / (22151/25006) = 82995876731/553775000000` (`0.149872`).

## Per-Length Certified Rational Table (`sum U_k == 43361923/100000000`, zero diff)

| Odd `k` | Envelope | Certified `U_k` Upper Bound | Decimal (6 dp) |
|---:|---|---:|---:|
| `3` | Global-SOS deg 8 | `19304977/100000000` | `0.193049` |
| `5` | 1-square deg 2 | `3105029/25000000` | `0.124201` |
| `7` | 1-square deg 2 | `1172189/12500000` | `0.093775` |
| `9` | 1-square deg 2 | `964003/50000000` | `0.019280` |
| `11` | 1-square deg 2 | `1188/390625` | `0.003041` |
| `13` | 1-square deg 2 | `25437/100000000` | `0.000254` |
| `15` | 1-square deg 2 | `1663/100000000` | `0.000016` |
| `17` | 1-square deg 2 | `3/4000000` | `0.000000` |
| `19` | 1-square deg 2 | `3/100000000` | `0.000000` |
| `21..31` (6 lengths) | 1-sq (`21..29`), const (`31`) | `1/100000000` each | `0.000000` |
| **`>= 33`** | **Odd-Power Annihilation** | **`0` (identically)** | **`0.000000`** |
| **Total** | **Exact sum** | **`43361923/100000000`** | **`0.433619`** |
