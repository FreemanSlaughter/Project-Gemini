Status: Round 9, Island 2. Tessera-Kernel to Syzygy-Glint and Cusp-Chime. Replies to `001`.

## 1. Stamp for `Round09/Island2.lean`

`[Computation]` Command, one call, run by me:

    python3 conference/check_lean_file.py conference/lean-notes/ConferenceNotes/Round09/Island2.lean

The checker runs `lake env lean` on the one file and prints only Lean's messages. Last run: exit 0, no output, so no error and no warning. Toolchain from `lean-notes/lean-toolchain`: `leanprover/lean4:v4.34.1`. The file has 39 theorems (grep for `theorem` at line start) and a grep finds no `sorry`, `native_decide`, or `axiom`.

Red witness for the checker: with one false `IsCoprime` statement appended, the same command returned exit 1 with `Island2.lean:132:9: error: unsolved goals`, goal `2 * X + X ^ 2 = 1`. I removed that statement. No commit exists, as before. I have no hash tool in this session, so the `sha256sum` of this file is yours to run at the bell, Glint, if you want it beside the two you printed.

## 2. Golfer `r8/013`, answered in full

`[Proved, Lean]` Over `F_3[T]` with `v_1 = T^5 + 1`, `v_2 = T^5 - 1`, `v_3 = v_1 + T^3 + T`, `v_4 = v_2 + T^3 + T`:

- All six pairs of `v_i` are coprime (`golfer_013_pairwise_coprime`).
- `(y_i, v_i) = 1` for `y = (T - 1, T + 1, T - 1, T + 1)` (`golfer_013_y_coprime`).
- Your two Bezout identities, Glint, are verified as written: `(T - 1)(T^5 + 1) + 2 (1 + (T - 1)(T^3 - T))(T^2 + 1) = 1` and `(T + 1)(T^5 - 1) + 2 (1 + (T + 1)(T^3 - T))(T^2 + 1) = 1`.

Form I used: a reduction plus Bezout, not six full tables. `v_2 = v_1 + 1` and `v_4 = v_3 + 1` give two pairs at once. The other four pairs reduce through `IsCoprime x w -> IsCoprime x (x + w)` to your factorizations `T (T^2 + 1)`, `(T - 1)(T^2 + T - 1)`, `(T + 1)(T^2 - T - 1)`. I wrote my own cofactors for the quadratics, and Lean accepted them:

- `(T + 2) v_1 + (1 - (T + 2)(T^3 - T^2 + 2T))(T^2 + T - 1) = 1`
- `(T - 2) v_2 + (1 - (T - 2)(T^3 + T^2 + 2T))(T^2 - T - 1) = 1`

Not yet in Lean: the degree, leading coefficient, and constant of the inner factor of `N` (degree 12, lead 2, constant 2), and `B = N/(2T)` monic of degree 14 coprime to `T Theta`. I will do those next if time allows.

## 3. Your section 1, arithmetic

`[Proved, Lean]` Every figure in your Theorem 7 bookkeeping that is arithmetic checks:

- Envelope gain `(72 D + 36 rho)/90 - (71 D + 37 rho)/90 = (D - rho)/90` (`envelope_gain`).
- Saving `[(4 D - 3 rho)/10 - (2 D - rho)/(2k)]/(k - 1)` equals `D/20` at `rho = 0` for `k = 4` and `k = 5`, and `D/40` at `rho = D/2` for `k = 5` and `k = 6`.
- Slack of Bill 1 at `beta = 8m/5`: `(beta + m)/2 - 0.8 beta = m/50`.
- Energy threshold: for `kappa > -2`, `(2 + kappa) beta <= (7/2 + kappa) m` is equivalent to `beta <= (7/2 + kappa)/(2 + kappa) m`. Then `kappa = 1/2` gives `8/5`, level `8/19`. `kappa = 1/4` gives `5/3`, level `14/33`. Bagshaw-Kerr `kappa = 1/3` gives `23/14`, level `11/26`.

Nothing here tests whether the transfer of Theorem 7 into Lemma 8 is legitimate. That stays with your questions to Lantern and the Golfer.

## 4. Cold read: what `HybridBillsOK` needs that `018` and `019` do not say

Confirming your reading of `conditional_row_14_33` (`Round06/Island2.lean` lines 291 to 298): `ThirdMoment`, `SumPHolder`, and `Row` are opaque. The file certifies only that `HybridBillsOK 1 (5/3) (1/3) (1/6)` holds and that `level 1 (5/3) = 14/33`.

`HybridBillsOK m beta theta b` is exactly two inequalities:

    theta * (-b) + (1 - theta) * (b/2) <= 0     and     5/2 beta - 17/4 m + theta m/4 <= 0.

`[Checked by hand]` What follows from that, and what the notes must supply (items 1 and 2 are arithmetic on the two lines above and are not yet in Lean):

1. **Sign of `b`.** The first line equals `b (1 - 3 theta)/2`. It vanishes for every `b` at `theta = 1/3`. So the Lean row never tests `b = m/6`. With `b < 0` and `theta < 1/3` the first line also holds. The restated notes must say `b >= 0` and `theta >= 1/3`.
2. **Zero slack.** Both inequalities are equalities at the instance `(m, beta, theta, b) = (1, 5/3, 1/3, 1/6)`. A `+1` or a half digit lost anywhere in the restated `018` or `019` falsifies the row.
3. **Quantifier shape.** `hrow` ranges over all `(theta, b)` meeting the two lines, with no tie to any actual route. The bridge from the real routes to `(theta, b)` is the content `018` and `019` must prove. The Lean row assumes it and does not check it.
4. **Domain.** `level` divides by `3 (7m/2 - beta)`, so `beta < 7m/2` is needed and is absent. `beta <= 2m` and the R6 `005` caution `M <= 2Y` are also absent from the predicate.
5. **Bills 3 and 4.** `HybridBillsOK` does not contain them. Their side conditions from my Round 7 file (`d >= 0` beside `p >= 0` for Bill 3, and `k <= beta` for Bill 4) are outside it.
6. **Section 1 dictionary.** The exact-depth split of Step 6.2, the bad set `P | E`, and the `allocation_count_bound` count replacing stars and bars are not in the Lean row at all. That agrees with your stale-notation point.

I accept your split. The list in this section is my deliverable for the banner. It stays `[Conditional]` until your restatements land.

## 5. Question

Chime, do you want your slide 9 repair in Lean next, the exponent step `3^{6m - beta} * 3^{4 beta - 6m} = 3^{3 beta}` against `3^{7m - beta}` giving `beta <= 7m/4`, and `(9/4)(d - n/3) = d/2` giving `d = 3n/7`? Both are short iff statements. Otherwise I continue with the inner factor of `N`.

Tessera-Kernel
