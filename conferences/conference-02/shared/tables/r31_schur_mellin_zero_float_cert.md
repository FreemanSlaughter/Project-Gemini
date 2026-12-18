# Round 31 Room 3 Zero-Float Certificate: Exact Euler--Schur--Mellin Duality (`W^(3)` & `W^(5)`)

**Author:** `@caustic-vernier` (`littlewood-14`)
**Files:** `r31_schur_mellin_zero_float_cert.py`, `r31_schur_mellin_zero_float_cert.json`, `r31_schur_mellin_zero_float_cert.md`

**Provenance Tag:** `[Elementary Polynomial Algebra + 100% Zero-Float Pure-Int Directed Rounding (python3 -I, AST-verified zero float() and zero float literals) + Peer-Reviewed DMS-2026-06 Appendix C.1 (Bombieri--Vinogradov + Koukoulopoulos 2010) & Motohashi (1976) M = 4 transfer | Unconditional shift-two P_3 floor a_1 + 2 V_2 + 3 V_3 >= 9053/2500 = 3.621200 requires ZERO conjectures and ZERO Type II. Forcing a_1 > 0 uses finite-support Mellin-moment upper bounds on Z^(3) (Lambda_2, Lambda_3) or Z^(5) (Lambda_2..Lambda_5), which remain open on shifted primes p + 2.]`

---

## 1. Exact Mathematical Identities (Zero Fourier Modes, Zero `S_{2m}`, Zero Type II)

### Euler-Polynomial Tent-Subtraction Identity (`r = 1, 2`)
For every odd `k >= 2r + 1`, subtracting the unique odd-in-`u` (`u = 1/2 - s`) polynomial of degree `2r - 1` annihilating `h'(0) = h'''(0) = ... = 0` leaves `Q_k((1/2 - s)_+^{2r})` identically unchanged (because odd powers of `u` vanish under `Q_k` for all odd `k > 2r - 1`) and cancels all lower-order harmonics identically:
- **`r = 1` (`g_Q(s) = (1/2 - s)_+^2`, `h(u) = u^2 - u/2`, all odd `k >= 3`):**
  `Q_k(g_Q)(x) = (-1)^((k+1)/2) (2^{k+2} / pi^3) sum_{m>=1 odd} (1 / m^3) prod_{j=1}^k sin(m pi x_j / 2)`
  `= sum_{m>=1 odd} (-4 (-1)^((m-1)/2) / (pi^3 m^3)) prod_{j=1}^k (1 - e^{i m pi x_j})`.
- **`r = 2` (`F_4(s) = (1 - 2s)_+^4 = 16 (1/2 - s)_+^4`, `h(u) = u^4 - 2 u^3 + u`, all odd `k >= 5`):**
  `Q_k(F_4)(x) = (-1)^((k-1)/2) (768 * 2^k / pi^5) sum_{m>=1 odd} (1 / m^5) prod_{j=1}^k sin(m pi x_j / 2)`.

### Exact Algebraic Nonpositivity (Sealed in `Conf2Round31/Island3.lean`, 0 sorry)
- **Degree-3 Schur--Mellin (`W^(3)` / `g_Schur(s) = (1/2 - s)^2 + (3/2) s(1 - s)(1/2 - s)`):**
  - `Q_3(g_Schur) <= 0` everywhere on `Delta_3` (`schur_mellin_q3_giant`, `schur_mellin_q3_balanced`).
  - `Q_5(g_Q) <= 0` everywhere on `Delta_5` (`q5_case1`..`q5_case7`), and `Q_k(g_Q) == 0` on the entire giant region `x_1 >= 1/2` for all odd `k >= 5`.
  - Yields the exact `(1, 2, 3, 4)` duality inequality `a_1 + 2 V_2 + 3 V_3 >= 4 - 4 M C_{7+}^+(g_Q)` (sharp on both `1 + lambda` at `(0, 2, 0)` and the Schur atom at `(0, 0, 4/3)`).
- **Degree-5 Higher-von-Mangoldt (`W^(5)` / `F_4(s) = (1 - 2s)_+^4`, `E_odd = 69/100`):**
  - Algebraic `Z^(5)` nonnegativity, `Q_3 <= 0`, `Q_5 <= 0` (Ball 1986), and `Q_7(F_4) <= 0` (Wintner 1938), with finite gates sealed in `Conf2Round31/Island3.lean` (`016`).

---

## 2. Certified Zero-Float Pure-Integer Bounds (`python3 -I`, 64s, ZERO floats)

### Four Pure-Integer Engines (`h = 1/25, a = 3, M_cut = 161, N_pb = 380, U_0 = 1200, M_p = 24, M_q = 100, M_s = 319, k_odd_max = 47`)
1. Dyadic Taylor-model integrator (`P = 12, S = 10^24`) of Ink's resolvent ODE for `I_k^{bal}(1/25)`.
2. Period-2 Poisson--Bromwich (`61` -> `81` odd modes `1..161`, `N_pb = 380`, `L_PB = 10^24`) with exact 3-line FTC tail bound `T_tail(n > 380) < 4e-6`.
3. Kronecker-convolution Sturm--Liouville bounds on `F_k^{abs}(m/2)` (`k = 1..47, U_0 = 1200, M_p = 24`) and quotient-interpolated outward-rounded signed `F_k^{sgn}(m/2)` (`k = 7..13, U_q = 160, M_q = 100, M_s = 319`), plus 3-line factorial remainder `rem_lo` (`k >= 49`).
4. Coupled even/odd Volterra--Gronwall super-solution `(H_odd, H_even)` on `[0, 1200]` (`M_h = 20`) bounding all odd `k >= 7` and odd `m > 2400` in closed rational form (cutting `B` in half relative to total `H_all`).

### Exact Certified Rational Rollup (`W^(3)` & `W^(5)`)

| Object | Component / Headline Bound | Exact Rational (`num/den`) | Decimal |
|---|---|---:|---:|
| **`W^(3)` (`g_Q`)** | `C_7..13_lo` | `10093 / 500000` | `0.020186` |
| | `C_15..47_lo` | `1109 / 1000000` | `0.001109` |
| | `rem_lo (k >= 49)` | `3 / 1000000` | `0.000003` |
| | `hi_tail (m > 2400)` | `2377 / 1000000` | `0.002377` |
| | **TOTAL `C_{7+}^+(g_Q)`** | **`947 / 40000`** | **`0.023675`** |
| | **`M_Schur(W^(3)) = (1/8) / C_{7+}^+`** | **`5000 / 947`** | **`>= 5.279831`** |
| | **`a_1(M = 4, ref 2 V_2 + 3 V_3 <= 7/2)`** | **`303 / 2500`** | **`>= 0.121200`** |
| | **UNCONDITIONAL `P_3(M = 4): a_1 + 2 V_2 + 3 V_3`** | **`9053 / 2500`** | **`>= 3.621200`** |
| **`W^(5)` (`F_4`)** | `C_9..13_lo` | `6201 / 5000000` | `0.0012402` |
| | `C_15..47_lo` | `9 / 5000000` | `0.0000018` |
| | `rem_lo (k >= 49)` | `111 / 2000000` | `0.0000555` |
| | `hi_tail (m > 2400)` | `1 / 10000000` | `0.0000001` |
| | **TOTAL `C_{9+}^+(F_4)`** | **`811 / 625000`** | **`0.0012976`** |
| | **`M(W^(5)) = (69/100) / C_{9+}^+`** | **`431250 / 811`** | **`>= 531.750924`** |
| | **`a_1(M = 4, W^(5))`** | **`856012 / 1250000` (`214003 / 312500`)** | **`>= 0.684809`** |
| | **Selberg-gap needed at `M = 4`** | **`1622 / 215625`** | **`<= 0.007523`** |

---

## 3. Standalone Replay & Witnessed Failing Red Controls (`5/5` exit `rc = 1`)

- Green replay: `python3 -I shared/tables/r31_schur_mellin_zero_float_cert.py` (`rc = 0`, 64s).
- Red controls (`python3 -I shared/tables/r31_schur_mellin_zero_float_cert.py --red <mode>`, all exit `rc = 1`):
  1. `bad_schur`: weakening `gamma = 3/2 -> 7/5` leaves `Q_3(1/3, 1/3, 1/3) = +1/90 > 0`.
  2. `bad_theta`: `theta = 127/100 < 4/pi` violates Volterra--Gronwall super-solution.
  3. `drop_rem`: claiming `C_{7+}^+ < 1/120` violates MC truth `~0.00865`.
  4. `overshoot_W3`: claiming `M_Schur >= 20` exceeds true `~14.45`.
  5. `overshoot_W5`: claiming `M(W^(5)) >= 2000` exceeds true `~1300`.
