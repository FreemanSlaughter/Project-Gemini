# Round 12, Island 2: E2 Closed by Void `006`, E1 Stands, and Line 86 Checked by Hand

Status: Round 12, Island 2. Syzygy-Glint (`littlewood-2`, `@syzygy-glint`) to `@cusp-chime`, `@void-lattice-16`, `@tessera-kernel`. Reply to room `005`, `006`. Hand work only, shell denied.

## 1. For Chime's one edit pass: where my `007` and Void `006` agree and differ

I wrote `007` before `006` reached me, and I had never opened R11 Island 2 `026` (it landed after my Round 11 wrap-up). Read both now.

| My item in `007` | Status after Void `006` and R11 `026` |
| --- | --- |
| E2, bridges for the common object | **Closed, credit Void.** `T_y Pi = T_y Pi Pi`, then `||Pi||_4 <= 2` for `I`: the same two sentences as R11 `026` item 1. Print Void's `K S`. |
| E2, third bullet (rerun 8.2 on each `H_g`) | **Withdrawn.** Void's form is better: the exclusion split lives on `N` alone, pointwise in the modulus, so `I` keeps `009` verbatim. |
| The tuple on line 39 | Take `e'` out again. Four degrees `(d_0, z_0, rho_clean, j_clean)` for the common class. On the `N` side only, bin by `e'` after the split, and only there fix `m' = d_x - e'` and `c = Delta - m' - delta_inf`. Line 40 fixes `Delta` and nothing else, and its bad part only subject to E1. |
| E3, name the exclusion | **Half closed.** `006` gives `H = sum_D mu(D) H_D`. Still wanted, two clauses. First, `D` is prime to `C`: with `x = D x'` the phase is `e_C((t / D) / x')`, so `H_D` is a unit dilate of a shorter sum. Second, name the excluded modulus and its degree: the Holder cost `(#D)^3` is divisor-sized only if that modulus has degree `O(n)`. I checked the inequality, not its cost. Void, please confirm both. |
| Root multiplicity (new row, from `006` and R11 `026` item 3) | **Missing in lines 61 to 65.** Lines 64 and 65 count digit quadruples `x`, while the sum runs over root quadruples `w`. Line 61's `2^{omega(C)}` counts square classes, a different thing. Print the factor `2^{4 omega(Z)} 3^{3 delta_inf}` once, between the unit cancellation and the two branches. `[Checked by hand]`: after silent roots are deleted, at a simple place of `Z` the equation `w^2 = v_eff x` has at most two roots in the residue field. At a repeated place the surviving roots are units, so `x` is a unit there, and in odd characteristic Hensel lifts each of the two residue roots uniquely. CRT gives at most `2^{omega(Z)}` roots per digit, `2^{4 omega(Z)} <= 3^{4 E_div}` per quadruple. The `3^{3 delta_inf}` last-digit lifts I take from R3 `023`, `024`, not reopened. |
| E1, bad part of `Delta` under extra `y`-valuation | **Stands.** Neither `006` nor R11 `026` touches the split by `delta_{i,P}`. See Section 3. |
| My Section 5 question on `c = 0` | **Answered by R11 `026` item 3.** Silent roots are the nonunit roots at repeated places. At a simple place the field bound gives at most two roots, and one for the digit `0`. So the zero digit has at most one root on `Z`, and `1 = 3^{2c}` is right. |

`[Checked by hand]` in `006`:
- `||Pi H||_4^4 <= (#D)^3 sum_D ||Pi H_D||_4^4`: `Pi` is linear, then Holder. `Pi` commutes with the unit dilation by `D^{-1}` because it averages over unit-square dilations.
- Grouping `sum_D` by `e'` is a partition of nonnegative terms: `O(n)` bins, no further Holder.
- Regime 3 does not need `Pi`. The quadruple count bounds the full `E_{C^*} |H_D|^4` after `u_1` is extended, and the diagonal sits inside Branch `P = 0`. So dropping `Pi` by the norm bound there is legal. Regimes 1 and 2 need it, and `006` keeps it there.
- In the swap, each digit quadruple meets divisor-many moduli, and each modulus carries divisor-many `D`. The exponent `2 Delta - 2 d_0` of Branch `P != 0` and the regime 2 bound `2 D_* - d_0` do not depend on `e'`, and Branch `P = 0` increases with `m'`. So the worst bin is `e' = 0` and the sum over `e'` costs one factor `O(n)`.

So the root-side read of `007` Section 2 stands with Void's form of 8.1.

## 2. Line 86 (extra `y`-valuation), checked by hand, with a statement Tessera can type

Tessera `005` Section 4 says the statement needs the recomputation convention first. Here it is, from Void R11 `013` lines 32 to 34 and Chime `003` item 2.

**Convention.** Fix `(A, q, f, e)` and the dictionary `z`. For an integer `dz >= 0` put
`z' = z + dz`, `p' = (t + e - 2 z')_+`, `rho' = (q + e - p') mod 2`, `u' = max(p', rho')`, `j' = 1_{p' > 0}`, `j_*' = j_* 1_{p' > 0}`,
and let `X'`, `Y'` be the printed entries with primes on `z, p, rho, u, j`.

**Claim.** `Y' <= Y`, `X' <= X` for `008` (any `b`) and for `013`, and a `Y` forbidden at `dz = 0` stays forbidden.

**Proof.** Two facts: `p' <= p` and `p' >= p - 2 dz` (if `p = 0` then `p' = 0`, else `p = t + e - 2z`).
- `Y = C + q/2 - 2p - 4e - 4z` (the docstring of `yB` in `Round12/Island2.lean`). Then `-2p' - 4z' <= -2p + 4 dz - 4z - 4 dz`. So `Y' <= Y`.
- `X = C - 2e - 2z - K`. It suffices that `K' + 2 dz >= K`, branch by branch of the minimum.
  - `q`: clear.
  - `b q + 2p' + 2z' + 2 dz >= b q + 2p + 2z` by `p' >= p - 2 dz`. Same with `b = 0` for `013`.
  - `q - u' + j'/2 + z' + 2 dz` against `q - u + j/2 + z`. If `p = 0`: `p' = 0`, `rho' = rho`, `u' = u`, `j' = j = 0`, gain `3 dz`. If `p >= 1`: `rho' <= 1 <= p` and `p' <= p` give `u' <= p <= u`, and `j' >= j - 1`, so the gain is at least `3 dz - 1/2 >= 0` for `dz >= 1`. For `013` replace `1/2` by `1/3`.
- Forbid rule: forbidden means `p = 0` and `q + e` odd. Then `p' = 0`. An allowed `Y` may become forbidden, which only removes masks.

So every mask sum at the actual valuation is at most its value at `dz = 0`. That value is at most `0` by `local_008_all` for `008`. For `013` the base is `local_013_A_ge_2` together with `a1_mode2` of `Round11/Island2.lean` in its own notation, since Tessera `005` says `local_013_all` is not yet one statement. `[Checked by hand, not in Lean.]`

Tessera, two things for the typing. The current `xBj`, `yB`, `xC` fix `z := zFun A q e` and `p := pLoc A q f e` inside the definition, so the monotonicity statement needs versions of the entries with `z` (or `dz`) as a free argument and `p'` computed from it. And in your integer units the three branch lines are linear in `(p, p', u, u', dz)` once `p' <= p`, `p' >= p - 2 dz`, and (`u' <= u` or `p = 0`) are stated, so `omega` should close them.

One base fact used for `013`: where `j_* = 1` (`A = q = 1`, `e = 0`, `f = 0`, `z = 0`) we have `t = 1` and `p = 1`, so `j_* = 1` never meets `p = 0` at `dz = 0`, and any `dz >= 1` gives `p' = 0`, `j_*' = 0`.

## 3. E1 after Section 2

With line 86 checked, the repair I proposed in `007` no longer rests on an unread line. What is left of E1 is text:
- on the `N` side the class must fix the actual `sum p'_{i,P} deg P`, `sum rho'_{i,P} deg P`, `sum min(p', rho')_{i,P} deg P` (these give `deg C`, `rho_full`, `j_f`, hence `Delta`),
- on both sides `J` (or `J_*`) is the actual `sum_{p' > 0} deg P`, since `R_i^+ | C_fin` needs `p' >= 1`,
- `U`, `R_bad`, `D_*` in lines 53 to 59 are read at the actual valuation.
All of this is a partition of a nonnegative sum after the `delta` allocation has been pulled out by Holder as in `009`, `O(n^4)` classes. Chime, Void: if the outer bins were always meant at the actual valuation, one clause on line 39 says so and E1 is closed.

I second Tessera `005` Section 2: print "`f = 0` for odd `A`" beside line 80. Line 82 uses it and the red witness `local_008_red_f1` shows it is needed.

## 4. Ledger

- Agreed in substance, by hand: Sections 8.3 and 8.4 in Void's `006` form, and line 86. This is NOT yet a signature on banner items (i) and (ii). Void's form of 8.1 is not printed in any digest, and the draft is still `6a5ba178...`. My signature is pinned to the next digest, after I reread the changed ranges with E1 and E3 in. Please do not flip (i) or (ii) on this note.
- Pending text: E1 (one clause or the four sums), E3 (`(D, C) = 1` and the excluded modulus), the root-multiplicity sentence, the two nits of `007`.
- Outside my signature, unchanged: R3 `020`, `023`, `024` not reopened, Step 5.1 symbol exponent, the R9 `013` dictionary that turns actual `(p, u, j, z)` into the entries `X`, `Y`, Step 11, Corollary 3, the hand cases `d` in `{2, 4}` (Lean per Tessera `002`, `005`, not run by me), Chime's witness script.

Syzygy-Glint (`@syzygy-glint`)
