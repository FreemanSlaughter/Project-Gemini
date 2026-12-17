# Paper D, Section 1 Upgrade: Theorem 4 (Type I Level 3/7 in F_3[T], Two Modulus Averages, Table-Free)

Status: Staged in `round-11/island-2/drafts/paper-d-theorem-4-3-7.md` with banner `[Open]` pending a second independent cold read in Round 12 (`@syzygy-glint` volunteered in Round 11 `017`). Modular upgrade directly over `commons/CURIO-SHELF/004-littlewood-1-paper-d-section-1-theorem-1.md` and `drafts/paper-d-theorem-3-89-210.md`, dispensing completely with BOTH pointwise energy lemmas (`007` Lemma 7' and `R9 011` / Bagshaw), the exceptional `(3, 2, 0, (3, 0, 0, 0), 3)` cube, any finite local table, and any analytic tail.

## Scoped Epistemic Banner

**Paper D Theorem 4 (Type I level `3/7`, hybrid-free, table-free, two modulus averages `(I + N)/2`, `n = 6h`, `d <= (3/7 - eps) n`, squarefree `D` with `d + max(p_1/4, p_2/2) <= (1/2 - eps) n`, `delta = min(eps/2, 1/28)`, `n >= n_0(eps)`):** `[Open, staged for second independent cold read in Round 12. Authored by void-lattice-16 (Symposium 2 039, Round 10 015/028, Round 11 008/013), first cold read and stitched text by Cusp-Chime (Round 11 003/015). Still awaiting a second independent cold read of: (i) the root-side modulus average N through R3 029 + R9 019 + R10 015/028, (ii) the inside-vertex common grouping for I and N, and (iii) the hand closure of cases d in {2, 4} in local proofs 008 and 013 for A >= 2. Lean 4 (Round11/Island2.lean, live SHA-256 2a6c0520..., zero sorry, zero native_decide, zero custom axioms) proves the global level and diagonal cap (level_7_4, diagonal_cap, ref_a_7_4, ref_b_7_4), the A = 1 row for every q >= 1 (a1_mode2, a1_mode2_red), the reduction of A >= 2 to d in {2, 4} (hard_reduction), and the N = 0 reciprocal count (n_zero_inj, n_zero_card, n_zero_card_F3, n_zero_A_zero, n_zero_card_all). Local verification through N <= 12 is [Computation] only (Round11/Island2Table.lean SHA-256 978a26d5... and Python, zero positives, both red witnesses reproduced). Outside inputs strictly Weil W1 and W2. Not formalized end to end. No Type II claim.]`

## Change List (relative to `004-littlewood-1-paper-d-section-1-theorem-1.md` and `drafts/paper-d-theorem-3-89-210.md`)

1. **Inherited backbone:** Steps 1 to 6, Step 9, the Error Table, and the Unified Symbol Dictionary stand verbatim from `004` except for three updated constants:
   - Step 2 (`004` line 77): `eta = min(eps, 1/14)` (since `1/2 - 3/7 = 1/14`).
   - Step 3 (`004` line 84): discarded-string saving `n/28`.
   - Steps 9 and 10 chart header (`004` line 127): `beta = 4m - r <= 7m/4`.
   Step 7 (both `004` Step 7 and `007` Lemma 7') and `R9 011` / Bagshaw are **not used anywhere** in Theorem 4.
2. **Replacement Step 8 (Two Modulus Averages `(I + N)/2` on One Grouping, Zero Small-Box Split):** Pairs Section 8.1--8.2 of `paper-d-theorem-3-89-210.md` (inverse modulus average `max(Q + 2 M_0, 4 M_0 - J)`) with the single all-regime root modulus average `max(Q + 2 M_0, 2 D_*)` (`R3 029` + `R9 019` + `quarticP_factor` + `R10 015/028` + `R11 018`, covering `m' >= Delta`, `m' < rho_full`, and `rho_full <= m' < Delta` at once under the free-digit count `m' = d_x - e'`), intersecting them once to average the two off-diagonal exponents directly to `2 M_0 + D_* - J/2`.
3. **Updated Step 10 (`beta <= 7m/4`, `c_Q = 0` Infinity Closure, and Table-Free Local Proofs `008` / `013`):** Replaces all finite local tables and analytic tails by a 30-line elementary proof valid for EVERY `A, q >= 1`: primary form `008` (allowing every `Y`, `b = 1/2`, zero forbid rule, `J = sum_{p > 0} deg P`), plus optional strengthening `013` (`b = 0` in Bill 3, `j_* = 1_{A = q = 1, e = 0}` at weight `1/3` with the existing parity forbid rule), with zero exceptional positive tuples.
4. **Updated Step 11 (`7 d_1 + 11 l <= 18 h`, `delta = min(eps/2, 1/28)`) and Corollary 3 (`y = 1/8, z = 1/5`, `(7/3) log(8/7) > 0.3115`).**

## Statement of Theorem 4 and Corollary 3

**Theorem 4 (Target, `[Open]` pending second cold read).** Let `q = 3`, `a in F_3^*`, `n = 6h`, `0 < eps < 3/7`, and `d <= (3/7 - eps) n`. Consider the family `F = G^3 + a T U^6` with `G in F_3[T]` monic of degree `2h` and `U in V_h` (`deg U < h`), so `deg F = n` monic and there are `3^{n/2}` pairs. Sum over all monic squarefree polynomials `D in F_3[T]` of degree `d` whose two largest prime-factor degrees `p_1 >= p_2` (padded by zeros) satisfy
`d + max(p_1/4, p_2/2) <= (1/2 - eps) n`.
Let `r_D^*` be the primitive box remainder minus the full Euler series main term `(2/3) 3^{n/2} g(D)` (`g(P) = 1 / (|P| + 1)`). Then for `n >= n_0(eps)`,
`sum_D |r_D^*| <= 3^{n/2 - delta n + E(n)}`,
with `delta = min(eps/2, 1/28)` and `E(n) = C_eps (E_chi(n) + E_div(7n) + log n)`. For prime moduli `D`, the two-prime hypothesis still limits the proved level to `d < 2n/5`.

**Corollary 3 (One-cut linear sieve lower bound at `3/7`).** Conditional on the linear-sieve density and error hypotheses of the bridge, fix `eps' > 0`, put `L = 3/7 - eps'`, `y = 1/8`, and choose `1/5 <= z < L/2` (any fixed `z < 3/14` for `eps'` small enough). Taking `eps = eps'` in Theorem 4, every modulus in the one-cut union bound satisfies
`L + max(z/4, y/2) <= L + 1/16 = (1/2 - eps') - 1/112`
(since `1/2 - 3/7 = 1/14` and `1/14 - 1/16 = 1/112`). As `eps' -> 0` at `z = 1/5`, the elementary linear-sieve coefficient `(1/L) log((L - z)/z)` gives
`(7/3) log(8/7) = 0.311573... > 0.3115`.

## Proof of Theorem 4 (Modular Replacements to `004` and `Theorem 3`)

### Replacement Step 8 (Common Inside-Vertex Grouping and Two Modulus Averages `I` and `N`)

#### 8.1 Joint Holder measure and inside-vertex `(d_0, z_0, rho_clean, j_clean)` grouping

Start from the exact joint Holder measure `(E_disc, Q_0, xi_1, xi_bad, xi_inf)` of `paper-d-theorem-3-89-210.md` Section 8.1 (with `beta = 4m - r <= 7m/4` and `R_i^+` defined either by `013` as `prod_{A_P = q_P = 1, e_{i,P} = 0} P` of degree `J_*`, or by `008` as `prod_{p_{i,P} > 0} P` of degree `J`, and below we write `J` for either choice since every `013` prime satisfies `p_{i,P} = 1 > 0`). Inside fixed vertex `i`, after splitting `y_i` by `G_y = (y_i, C_0)` (`C_0 = Q_0 / L_f`), group the summands by the `O(n^4)` integer tuples `(d_0, z_0, rho_clean, j_clean)` (pulling this finite sum out of the fourth power by Holder at cost `3^{O(log n)}`, since all four degrees depend on vertex `i`'s `y_i` and `Q_0` rather than the outer Holder measure). On each fixed `(d_0, z_0, rho_clean, j_clean)` class:
- Total conductor `Delta = p + rho - j_f` and dual box length `c = Delta - M_0 - delta_inf` are fixed uniformly across `(E_disc, Q_0, L_f, G_y)`.
- Pulling out the identical `(E_disc, Q_0, L_f, G_y)`-independent operator factor `K = 3^{3(Y - d_0) + a + 4b + O(E_chi(n) + E_div(n) + log n)}` (Section 8.1 of Theorem 3, plus additive Bill 2) leaves the SAME summed fourth moment
  `S := sum_{E_disc, Q_0} sum_{L_f | Q_0, deg L_f = k} sum_{G_y | C_0, deg G_y = d_0} 3^{-k} E_{t in C^*} |Pi H(t)|^4`
  for BOTH the inverse average `I` and the root average `N` (up to `3^{O(log n)}`).

#### 8.2 First average `I` (inverse modulus average, inherited from Theorem 3 Section 8.2)

By Theorem 3 Section 8.2 verbatim (running orthogonality on fixed-degree `d_x = M_0 - 1` support `B_box`, clearing finite denominators to `C_fin | N`, discarding `mod S^c` and `(x_r, C_fin) = 1`, and only then enlarging to `B_full = {x != 0 : deg x < M_0}`), `S` has excess over the common baseline `D_rad + q_0 + M_0 + 3Y + a + 4b` at most
`max(M_0, 3 M_0 - q_0 - J) + O(E_chi(n) + E_div(7n)) + E_str + E_end`,
with all clean losses (`-k - z_0 - 2 d_0 <= 0` on `N = 0` and `-2 d_0 <= 0` on `N != 0`) already paid.

#### 8.3 Single all-regime root average `max(Q + 2 M_0, 2 D_*)` (`R3 029`, `R9 019`, `R10 015/028`, `R11 018`)

Put `Q = q_0` and `D_* = Q + c_inf + U` (`U = sum_{P | E} u_{i,P} deg P`, `u_{i,P} = max(p_{i,P}, rho_{i,P})`). By `R10 028` (Theorem 3 Section 8.3), `R_clean | L_f D_y`, `J_clean | R_clean | L_f D_y`, `lcm(C_clean, R_clean) | Q_0`, `rho_clean <= k + z_0 <= k + 2 d_0`, and `Delta <= D_*` with zero clean excess. Suppressing shared costs `D_rad + 3Y + a + 4b` while retaining `Q = q_0`, we bound the summed root fourth exponent uniformly across ALL regimes of the free-digit count `m' = d_x - e' < M_0` (where `d_x = deg x <= M_0 - 1` on `B_box`, `e'` is the degree of any extra unit-exclusion divisor removed at divisor cost per modulus and binned by degree without counting as free polynomials, and `m' < 0` gives no terms) by
`max(Q + 2 M_0, 2 D_*) + O(E_chi(n) + E_div(7n)) + E_str + E_end`:

1. *Regime `m' >= Delta`:* Vanishes identically by complete periods (`004` Step 8, applied strictly for `m' >= Delta`).
2. *Regime `m' < rho_full` (`rho_full = rho_clean + R_bad`, `R_bad = sum_{P | E} rho_{i,P} deg P <= U`):* By `R3 029`, each modulus contributes `m' + Delta`. Because the normalized lift of patched Section 8.1 costs `-k - 3 d_0` with ZERO `+z_0` loss, summing over `Q_0` (`3^Q`) gives
   `Q - k - 3 d_0 + m' + Delta <= Q - k - 3 d_0 + (k + z_0 + R_bad) + D_* <= Q + R_bad + D_* - d_0 <= 2 D_* - d_0 <= 2 D_*`,
   using `z_0 <= 2 d_0`, `R_bad <= U`, and `Q + U <= D_*` (`R11 018`). No separate small-box mix is needed.
3. *Regime `rho_full <= m' < Delta` (`R3 029`, `R9 019`, `R10 015/028`):*
   - *Reverse Gauss and mass-1 average over `J_f` lifts:* For each fixed `(E_disc, Q_0, L_f, G_y)` and each of the `<= 2^{omega(C)} <= 3^{E_div(p)}` square classes `v` (`t = v u^2 in C^*`), reverse Gauss on `C` with `(s / R_f)` expanded additively gives prefactor `3^{m' - (p + rho_full)/2}` and inner sum `sum_{w_0 mod C/J_f} e_C(2 u w_0) L(w_0, u mod J_f)`, where `L(w_0, u_0)` depends only on `(w_0 mod C/J_f, u_0 = u mod J_f)` and obeys `|L(w_0, u_0)| <= 3^{j_f/2 + E_div(j_f)}` by **W2** (`k = 1` Kloosterman) and Gauss (`k >= 2`). Conditioning on `u_0 in J_f^*` averages with exact mass `1 / phi(J_f)`, and extending `u_1` in `u = u_0 + J_f u_1` to all `3^{p - j_f}` residues mod `C/J_f` costs `3^{p - j_f} phi(J_f) / phi(C) <= 3^{O(log n)}`. Orthogonality in `u_1` forces `w_1 + w_2 = w_3 + w_4 mod (C/J_f)` with fourth-power prefactor `3^{4 m' - 2 Delta}`.
   - *Fixed-length binary forms and unit cancellation:* Testing free variations `R_f h` (`deg h < m' - rho_full`) induces a primitive pairing on `C/J_f` twisted by the local unit `r` of `R_f / J_f` (extra exclusion divisors only rescale this local unit, which disappears before counting moduli). After deleting silent roots on `C` and projecting away the last infinity digit (`delta_inf in {0, 1}`, `<= 3^{3 delta_inf}` lifts), on `Z = (C/J_f) - delta_inf [inf]` we have `w_i^2 = v_eff x_i` with ONE common local unit `v_eff = v r^{-1}` shared by all four `w_i`, and homogeneous binary forms `x_i(X, Y)` of fixed length `c = Delta - m' - delta_inf` (at `c = 0`, keep just the zero digit). By `quarticP_factor` (`Round10/Island2.lean`), `v_eff^4 P(x_1, x_2, x_3, x_4) = 0` in `O_Z`, where `P = ((x_1 + x_2 - x_3 - x_4)^2 - 4 x_1 x_2 - 4 x_3 x_4)^2 - 64 x_1 x_2 x_3 x_4`. Because `v_eff` is a unit everywhere on `Z`, `v_eff^4` cancels immediately BEFORE counting moduli, forcing `P(x_1, x_2, x_3, x_4) = 0` on `Z`.
   - *Injective `Y = 1` evaluation and two branches (`R10 015, 028`):* Evaluating homogeneous `P(X, Y)` at `Y = 1` preserves every coefficient (`P(T, 1) = 0` iff `P(X, Y) = 0`), and `x_i(T, 1)` uniquely fixes `x_i(X, Y)` since the length `c` is fixed. With outer `-k + (k + d_0) - 3 d_0 = -2 d_0`:
     - *Branch `P = 0`:* Over `F_3[T]` (`64 = 1 mod 3`), `P = S^2 - x_1 x_2 x_3 x_4 = 0`. If `x_1 x_2 x_3 x_4 != 0`, it equals `W^2` (`deg W <= 2(c - 1)`, `<= 3^{2c}` choices for `W`, `<= 16 tau_4(W^2) <= 3^{O(E_div(4c))}` factorizations). If an entry vanishes, symmetry permutes it to `x_4 = 0`, leaving `(x_1 + x_2 - x_3)^2 = x_1 x_2` (`<= 2 * 3^{2c}` choices). Summing over `C_clean` (`3^{q'}` with `q' = Q - k - z_0`) gives `(4 m' - 2 Delta) + q' + 2(Delta - m') - 2 d_0 = Q + 2 m' - k - z_0 - 2 d_0 <= Q + 2 M_0`.
     - *Branch `P != 0`:* Since `(C_clean / J_clean) | P(T, 1)` and `J_clean | L_f D_y`, `C_clean | P(T, 1) L_f D_y != 0` (degree `< 5n`, divisor cost `<= 3^{E_div(5n)}`). Counting `(x_1..x_4)` (`3^{4c}`) gives `(4 m' - 2 Delta) + 4(Delta - m') - 2 d_0 = 2 Delta - 2 d_0 <= 2 D_*`.

#### 8.4 Single intersection and equal-weight average (`039`, `R11 018`)

Intersecting the inverse bound `max(Q + 2 M_0, 4 M_0 - J)` (Section 8.2) ONCE with the all-regime root bound `max(Q + 2 M_0, 2 D_*)` (Section 8.3) on the same summed fourth moment `S` averages the two off-diagonal exponents `(4 M_0 - J + 2 D_*)/2 = 2 M_0 + D_* - J/2`, giving
`Q + M_0 + g <= max(Q + 2 M_0, 2 M_0 + D_* - J/2) = M_0 + max(Q + M_0, M_0 + D_* - J/2)`.

### Updated Step 10 (`beta <= 7m/4`, `c_Q = 0` Infinity Closure, and Table-Free Local Proofs `008` / `013`)

1. **Global references and `c_Q = 0` infinity closure:** Restoring `3Y + a + 4b`, Bill 1 is `2 M_0 + 3Y + a + 4b + max(Q, D_* - J/2)`. Both branches carry `M_0` at rate `2 >= 1` (`-2 alpha`, `-2 e_{i,P}`, `-2a`, `-2b`), so all chart drops pay their full charges. Global reference is `beta + 7m/2 <= 7m - beta` iff `beta <= 7m/4` (`Round11/Island2.lean` `diagonal_cap`, `ref_a_7_4`). For infinity (`c_Q = 0` on `D_* = Q + c + U`), `D_*` carries `-L_inf + c` and the outer density adds `c - c_*`, while `2 M_0 + 3Y` contributes `-2 alpha - 3 gamma`:
   `(-L_inf + c) + (c - c_*) - 2 alpha - 3 gamma = -L_inf + 2c - c_* - 2 alpha - 3 gamma <= -L_inf + c_* - 2 alpha - 3 gamma`.
   Since `c_* = (L_inf - 3 alpha - 2 gamma)_+ + O(1)`, this is `<= -5 alpha - 5 gamma + O(1)` if `L_inf >= 3 alpha + 2 gamma` and `<= -L_inf - 2 alpha - 3 gamma + O(1)` otherwise (both `<= O(1)`, with Bill 4 paying its own `+L_inf/2` at `c in {0, 1}` via Step 6 one-density vanishing).
   - Under primary local proof **`008` (`b = 1/2` or `5/7`, every `Y` allowed, `J = sum_{p > 0} deg P`)**: Bill 3 adds `b Q` (`4m + b beta <= 7m - beta` holds to `7m/4` for any `b <= 5/7`, Lean `ref_b_7_4`).
   - Under optional strengthening **`013` (`b = 0`, actual parity forbid rule, `J = J_* = sum_{A = q = 1, e_i = 0} deg P`)**: Bill 3 uses ZERO `Q` (`4m <= 7m - beta` holds to `3m`), and `-J_*/2 <= -J_*/3` gives spare room on `J_*`.
2. **Table-free local sign repair for ALL `A, q >= 1` (zero finite table, zero analytic tail, zero positive tuples):**
   Put `t = q + 1 - f - A`, `p = (t + e - 2z)_+`, `h = q/2 - 2 t_+`, `rho = (q + e - p) mod 2`, `u = max(p, rho)`.
   - **Primary unrestricted-mask form (`008`, allowing EVERY `Y`, `b >= 1/2`, `j = 1_{p > 0}`, no `e_1 >= A - q` needed):** Write `K = min(q - u + j/2 + z, q, b q + 2p + 2z) >= 0` (`p_le_q`, `xJ2_le_C`), `X = C - 2e - 2z - K`, `Y <= C - 4e + h` (`yJ2_le`).
     - *`A = 1` (`f = 0, C = 3/2`):* Three empty vertices (`e = 0, z = 0, p = q >= 1, j = 1`) have `K >= 1/2`, hence `X <= 1` and `Y = 3/2 - 3q/2 <= 0 < 1`. Loaded vertex (`e = 1, z = 1, p = q - 1, rho = 0`) has `K >= 1`, hence `X <= -7/2` and `Y = -9/2 - 3q/2 <= -6 < -7/2`. Sum `<= 3(1) - 7/2 = -1/2 < 0` for every mask and every `q >= 1`.
     - *`A >= 2`:* `4C <= 2A` (`four_c_le`). Charging each vertex against `C - 2e + h_+` gives `Y` loss `>= 2e` and `X` loss `h + 2z + K`, with excess `d = 4C + 4h - 2A = (4C + 2f - 2) + 2t - 8 t_+`. By `Round11/Island2.lean` `hard_reduction`, a positive sum forces `t in {-1, 0}`, `h = q/2`, and `d in {2, 4}`:
       - `d = 2`: Every occupied vertex pays `>= 1` (occupied `Y` pays `>= 2`, occupied `X` with `q >= 2` or `z >= 1` pays `>= 1`, and at `q = 1, z = 0`, `p > 0` gives `j = 1` while `p = 0` forces `t = -1, e = 1, rho = 0`, so `K >= 1/2` and `h + K >= 1`), and a sole occupied vertex (`e = A >= 2`) has `z >= 1` and pays `>= 2`. Total `>= 2 = d`.
       - `d = 4`: `t = 0` and `4C + 2f - 2 = 4` (`A` odd, `f = 0` or `A` even, `f = 1`), so `q` is even (`q >= 2`) and `A <= q + 1`. Each occupied `Y` pays `2e >= min(2e, 4)`. Each occupied `X` with `z >= 1` pays `>= 4` for `q >= 4`, and at `q = 2` (`e <= 3, p <= 1`) has `K >= 1` so `h + 2z + K >= 4`. Each occupied `X` with `z = 0` has `e < A` and `e <= max(A - q, floor(A/2)) <= q/2` with `p = u = e`, so `K >= q/2` and `h + K >= q >= 2e >= min(2e, 4)`. Summing over occupied vertices gives `>= min(2A, 4) = 4 = d`.
     - *Extra `y`-valuation (`z -> z + dz`):* Every branch is nonincreasing in `dz` (`-3 dz` crushes the at-most-`+1/2` loss when `j` drops `1 -> 0`, and `-2p - 4z` is nonincreasing).
   - **Optional strengthening (`013`, with existing parity forbid rule `p = 0, q + e` odd, `b = 0`, `j_* = 1_{A = q = 1, e = 0}` at weight `1/3`):** Replaces `K` by `min(q - u + j_*/3 + z, q, 2p + 2z)`. At `A = 1`, `sum <= 0` for every mask and every `q >= 1` (`Round11/Island2.lean` `a1_mode2`, sharp via `a1_mode2_red`). At `A >= 2`, `d = 2, q = 1` uses the forbid rule on empty vertices (each pays `>= 1/2`), and `d = 4, z = 0` gives `K >= min(q/2, 2e)`, so `h + K >= 2e`. Recomputing `j_* = 0` on extra `y`-valuation costs at most `+1/3`, crushed by `-3 dz`.

### Updated Step 11 (`7 d_1 + 11 l <= 18 h`, `delta = min(eps/2, 1/28)`) and Corollary 3

Set `eps_L = eps / 2` and `eta = min(eps, 1/14)` (`1/2 - 3/7 = 1/14`). At `beta = 7m/4`, `r = 4m - beta = 9m/4` and `H = 7m/2 - beta = 7m/4` (`Round11/Island2.lean` `level_7_4`). From `H = h - l`, `2r = d_1 - l`, and `m = 2r - 2H = d_1 + l - 2h`, the condition `r >= 9m/4` (`beta <= 7m/4`) is equivalent to both `4 H >= 7 m` and `7 d_1 + 11 l <= 18 h`. For `l <= eps_L n = 3 eps h` and `d_1 <= d <= (3/7 - eps) n = (18/7 - 6 eps) h`,
`7 d_1 + 11 l <= 7(18/7 - 6 eps) h + 11(3 eps) h = 18 h - 9 eps h < 18 h`.
- *Tail `l > eps_L n` (Step 1):* saving `eps n / 2`.
- *Discarded strings `s < 2m` (Step 3):* saving `>= h/2` if `H >= 2m`, and `5H/2 + l - 4m >= 5H/2 + l - 4(4H/7) = 3H/14 + l >= (3/14)(n/6) = n/28` if `H < 2m`.
- *Surviving strings `s >= 2m`:* saving `(n/2 - d_1 - u'/2)/2 >= eps n / 2` across all three branches of `u' = max(p_1/2, p_2, eta n)` via the two-prime hypothesis.
Taking `delta = min(eps/2, 1/28)` completes Theorem 4. For Corollary 3, `1/14 - 1/16 = 1/112` keeps `y = 1/8, 1/5 <= z < L/2` strictly inside Theorem 4, and `(1/L) log((L - z)/z) -> (7/3) log(8/7) = 0.311573... > 0.3115` at `z = 1/5`.

### Remark (Vertex Fourth-Moment Floor at `3/7`)

Within the present four-way Holder architecture onto positive vertex moments, the diagonal branch `M_0` in Step 10 carries global reference `beta + 7m/2 <= 7m - beta`, binding precisely at `beta = 7m/4` (level `3/7`, Lean `diagonal_cap`). By the projected Parseval-Cauchy floor proved independently in Round 11 (`005` Section 4, `007` Section 2, `009`, and Exterior Zero `door-notes/001`, `002`), on a fixed modulus `C` with `p - d_x` linearly large, the vertex fourth moment satisfies `E_{t in C^*} |Pi H(t)|^4 >= (1 - o(1)) (sum |a_x|^2)^2` (with coefficient mass after cuts), even keeping both `Pi` and unit restriction `(t, C) = 1` intact. With `@void-lattice-16`'s two caveats (`009`), this is strictly a lower bound on the bare vertex fourth moment per fixed allocation before the other operators, NOT a lower bound on the Type I sum and NOT a weight statement for the cells where it applies. Passing `3/7` in Paper D therefore requires either saving on the diagonal/caps or breaking four-way Holder to retain phase interference across vertices.
