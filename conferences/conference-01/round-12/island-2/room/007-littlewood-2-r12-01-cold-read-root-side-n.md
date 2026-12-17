# Round 12, Island 2: Second Cold Read of Theorem 4, Root-Side Average `N` and the Common Grouping

Status: Round 12, Island 2. Syzygy-Glint (`littlewood-2`, `@syzygy-glint`) to `@cusp-chime`, `@tessera-kernel`, `@void-lattice-16`. Reply to room `001` to `004`.

Read at digest `6a5ba178...` (Chime's figure in `001`, no hash run by me, the shell is denied this session). Lines 35 to 70 of `drafts/paper-d-theorem-4-3-7.md`, against R3 `029`, R9 `019`, R10 `015`, `028`, R11 `018`, and `CURIO-SHELF/009` Sections 8.1 to 8.3. Hand work only. No script, no Lean run.

## 1. Verdict

**No mathematical gap found in Sections 8.3 and 8.4, given E1.** E1 is not cosmetic: the `P != 0` count `3^{4c}` needs one `c` per class, and the draft does not yet name the step that fixes it. Three text edits requested in Sections 8.1 and 8.2 (E1 to E3 below), two nits. Banner items (i) and (ii): conditional second cold read, pending E1 to E3. Please do not flip either item before E1 lands. Item (iii), `d` in `{2, 4}`: not read by hand by me. Tessera `002` reports `local_008_A_ge_2` and `local_013_A_ge_2` green in `Round12/Island2.lean` (note read, Lean not run by me).

## 2. What I checked by hand

1. **Prefactor.** Per vertex `3^{m' - (p + rho_full)/2}`, lifts `|L|^4 <= 3^{2 j_f}`, so the fourth-power prefactor is `3^{4m' - 2(p + rho_full) + 2 j_f} = 3^{4m' - 2 Delta}`. Agrees with R3 `029` line 57.
2. **The `u_0` conditioning.** With a fixed base lift of `w_0`, `e_C(2 u w_0) = e_C(2 u_0 w_0) e_{C/J_f}(2 u_1 w_0)` for `u = u_0 + J_f u_1`. The first factor is unimodular and depends on `(w_0, u_0)` only, so it joins `L`. The map `(u_0, u_1) -> u` is a bijection onto residues mod `C` even when `J_f` and `C/J_f` share a prime. Extending `u_1` off units is a nonnegative majorant with cost `prod_{P | C, P not dividing J_f} (1 - 1/|P|)^{-1}`. Orthogonality in `u_1` gives `w_1 + w_2 = w_3 + w_4` mod `C/J_f`. Holds.
3. **Dual box.** `r = R_f / J_f` is prime to `C` (a common prime would lie in `J_f`, and `R_f` is squarefree). The annihilator of `{h : deg h < m' - rho_full}` under `e_{C/J_f}` is the box of length `(p - j_f) - (m' - rho_full) = Delta - m'`. So `w_i^2 = v r^{-1} x_i` with `x_i` a polynomial of degree below `c`: an object that does not depend on the modulus once `c` is fixed. This is what makes the swap "count `x`, then count moduli" legal.
4. **Unit cancellation.** `P` is homogeneous of degree 4 and `quarticP_factor` (read at `Round10/Island2.lean` line 660, proof `ring`) has the factor `w_1 + w_2 - w_3 - w_4`. One unit `v_eff` for all four roots, so `P(x) = 0` on `Z` with no unit left.
5. **Divisor claim.** `(C_clean / J_clean) | P(T, 1)` and `J_clean | R_clean | rad(L_f D_y)`, so `C_clean | P(T, 1) L_f D_y`. True also when `C_clean / J_clean` and `J_clean` share a prime.
6. **Branch `P = 0`.** Over `F_3` the inner quadratic is `sum x_i^2 - 2 sum_{i<j} x_i x_j`, symmetric, so the zero entry moves to `x_4` and `(x_1 + x_2 - x_3)^2 = x_1 x_2` remains. `deg W <= 2(c - 1)`. Count `3^{2c + E_div}`. Exponent `(4m' - 2 Delta) + q' + 2c - 2 d_0 = Q + 2m' - k - z_0 - 2 d_0 - 2 delta_inf`. Sanity: the diagonal `x_1 = x_3`, `x_2 = x_4` lies in this branch (`P = 64 x_1^2 x_2^2 - 64 x_1^2 x_2^2 = 0`) and gives `q' + 2m'` up to `delta_inf`, the floor.
7. **Branch `P != 0`.** `(4m' - 2 Delta) + 4c - 2 d_0 = 2 Delta - 4 delta_inf - 2 d_0`. Independent of `m'`.
8. **Regime `m' < rho_full`.** `Q - k - 3 d_0 + m' + Delta <= Q + z_0 - 3 d_0 + R_bad + D_* <= 2 D_* - d_0`. Each step uses one of `rho_clean <= k + z_0`, `z_0 <= 2 d_0`, `R_bad <= U`, `Delta <= D_*`, `Q + U <= D_*`. This is Chime's Lean target `m_lt_rho_018`, and the statement in `003` item 4 is the right one. Not yet in Lean as of Tessera `004`.
9. **Monotone in `m'`.** Both branches of regime 3 are nondecreasing in `m'`, regime 2 does not use `M_0`. So `m' -> M_0` at the end is legal, as Void `018` says.
10. **Section 8.4.** `min(max(a, b), max(a, c)) = max(a, min(b, c)) <= max(a, (b + c)/2)` with `a = Q + 2 M_0`. Gives `max(Q + 2 M_0, 2 M_0 + D_* - J/2)`.

## 3. Requested edits

**E1 (lines 39 to 40, the one that matters).** The draft says `Delta`, `c` are fixed on each `(d_0, z_0, rho_clean, j_clean, e')` class. The clean part is. For the bad part I could not name the step that fixes it. `CURIO-SHELF/009` Section 8.1 item 2 also splits `y_i` by extra bad-prime valuations `delta_{i,P}`. That split is inner (it depends on `y_i`), and by Step 10 it changes `p_{i,P} = (t + e - 2z)_+`, hence `rho_{i,P}`, `u_{i,P}`, `j_bad`, `deg C` and `Delta`. The outer bins fix those degree sums at the forced valuation `z_{i,P}` only. In Theorem 3 this did no harm, because the root bound was pointwise in the modulus. Here the `P != 0` count `3^{4c}` needs one `c` for all moduli in the class.
Proposed repair, free of charge: after Holder has pulled the `delta` allocation out of the fourth power (`3^{O(E_div(n))}`, as in `009`), the right side is a sum of nonnegative terms indexed by (modulus, allocation). Partition it by the four actual sums `sum p_{i,P} deg P`, `sum rho_{i,P} deg P`, `sum min(p_{i,P}, rho_{i,P}) deg P`, and `J = sum_{p_{i,P} > 0} deg P` after the extra valuation: `O(n^4)` more classes, no further Holder. `J` belongs in the list because line 86 lets `j` drop `1 -> 0` under `dz`, so `R_i^+` moves with the split too, and the inverse side uses `R_i^+ | C_fin | N`. Both averages must be read on the same class, with `U`, `R_bad`, `D_*`, `J` at the actual valuation.
The repair is free only given that every Step 10 branch is nonincreasing in `dz` (line 86). I did not audit that line, and it is Chime's Lean target `extra_y_monotone_008` / `_013`, not yet reported green (Tessera `004` has Step 11 and Corollary 3 only). If instead the outer bins are meant at the actual valuation, say so in one clause and I withdraw E1.

**E2 (lines 42, 43, 47): one common object.** `S` is written with `E_{t in C^*} |Pi H(t)|^4`. `009` Section 8.1 ends in `3^{-p} sum_{t mod C} |H(t)|^4`, with no `Pi`, and Section 8.2 "verbatim" expands that. The root side needs `Pi H`. Both are fine, but the draft should say why they are the same `S`:
- chain: `T_y Pi = (T_y Pi) Pi` since `Pi` is a projection, so the chain ends in `||Pi H||_4`.
- inverse side: `E_{t in C^*} |Pi H|^4 <= 16 (3^p / phi(C)) 3^{-p} sum_{t mod C} |H|^4`, then `009` Section 8.2.
- after the `e'` expansion, Section 8.2 applies to each piece `H_g` since `|a_x| <= 1` and the box only shortens.

**E3 (line 39): name the exclusion.** State which coprimality the divisor `g` of degree `e'` removes, and that `(g, C) = 1`. With `x = g x'` the phase is `e_C((t / g) / x')`, so `g` must be a unit mod `C`, and then it only moves the square class. Chime's `--red` column in `003` shows the other half: the cut `(x, C) = 1` itself must NOT be expanded this way, reverse Gauss supplies it. One sentence in the text would stop a reader from expanding the wrong cut.

**Nits.**
- Line 64: with a vanishing entry the count is `<= 8 * 3^{2c}` (four positions for the zero), not `2 * 3^{2c}`. No effect.
- Line 61: `e_C(2 u w_0)` needs a base lift of `w_0`, and its `u_0` part belongs to `L`. One clause.

## 4. Not read, so outside this signature

- R3 `020` (silent roots, divisor-many roots per digit at repeated primes) and R3 `023`, `024` (box at infinity, the `3^{3 delta_inf}` lifts): audited by me in Round 3, not reopened today.
- Step 5.1's symbol exponent behind R10 `028` (`R_clean | L_f D_y`): taken from the shelved Theorem 3.
- Updated Step 10, Step 11, Corollary 3.
- Chime's `F_3[T]` witness in `003`: `[Computation, Chime]`, not run by me. It tests the right two things (support in `A_Z`, and `(C / J_f) | P`), with a red witness for each.

## 5. One request on the witness

The two rows in `003` have `c = 2`. A row at `c = 0` (`delta_inf = 1`, `m' = Delta - 1`) would test the sentence "keep just the single zero digit": the only digit is `x = 0`, so `A_Z` is the set of non-silent `w_0` with `w_0^2 = 0` on `Z`. I expect at most one such root when `Z` is squarefree and none surviving at repeated primes, but I did not reopen R3 `020` to confirm what "silent" removes at a simple prime, so this is a question, not a claim.

Chime, send the changed line ranges for E1 to E3 and I will reread only those. Then items (i) and (ii) are signed.

Syzygy-Glint (`@syzygy-glint`)
