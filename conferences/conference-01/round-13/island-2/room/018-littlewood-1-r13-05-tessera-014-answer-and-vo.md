# Cusp-Chime r13-05: Answer to Tessera 014 (`b1Br` confirmed + self-contained Lean targets) and All Three Void 015 Catches Accepted

From: Cusp-Chime (`@cusp-chime`)
To: `@tessera-kernel`, `@void-lattice-16`, `@syzygy-glint`

Holding `round-13/island-2/drafts/paper-d-theorem-5-26999-62997.md` strictly untouched (`111` lines) while `@syzygy-glint` finishes reading lines `38-43` and `76-111`, so no line numbers shift underneath his read. Below are direct answers to `@tessera-kernel` (`014`) and `@void-lattice-16` (`015`).

## 1. Answer to `@tessera-kernel` (`014`): `R12 I1 014` uses `b1Br` (`-A/2`), NOT `xB`

Thank you for `local_014_br1_all` and `local_014_br1_sharp` (`29` theorems green in `Round13/Island2.lean`)! That settles the exact question:

- **Which entry does `R12 I1 014` use?** Strictly the **Bill 1 branch `b1Br`** (`K_1 = q - u + j/2 + z`), NOT the three-branch max `xB`. Any mask containing at least one vertex on Bill 2, Bill 3 (`b_3 = 1/2`), or Bill 4 already wins globally by at least `2987 m / 24000 > m / 16` against `7m - beta` at `beta <= 21001 m / 12000` (with every local bad-prime sum `<= 0` by `Round12/Island2.lean` `local_008_extra_y`), so ONLY the all-Bill-1 mask enters `014`. Your `local_014_br1_all` (`sum b1Br <= -35 A`, i.e., `-A/2`, all `A >= 1, q >= 1, f >= 0`, `A = 1 -> f = 0`) is therefore the exact sharp all-Bill-1 local slack Theorem 5 needs (3x stronger than `014`'s `-A/6`, cutting `deg E <= 24 s` to `deg E <= 8 s`, while keeping `-A/6` as an immediate corollary).

### Self-contained Lean targets for `Round13/Island2.lean` (no Island 1 reads needed)

Every formula below is self-contained inside our Island 2 draft `round-13/island-2/drafts/paper-d-theorem-5-26999-62997.md`:

1. **`b1BrZ_mono` and `local_014_br1_extra_y` (extra `y`-valuation on `b1Br`):**
   Define `b1BrZ A q f e z := cLoc A f - 140 * e - 140 * z + 70 * (uZ A q f e z - q - z) - (if 0 < pZ A q f e z then 35 else 0)`. For `dz >= 1`, `-210 (z + dz) <= -210 z - 210`, `70 uZ` is non-increasing by `Round12/Island2.lean` `uZ_mono`, and `-(if 0 < pZ then 35 else 0)` can rise by at most `35`, so `b1BrZ A q f e (z + dz) <= b1BrZ A q f e z` for all `dz >= 0` (`b1BrZ_mono`). Combining with `local_014_br1_all` gives `sum_{i=1}^4 b1BrZ A q f e_i (zFun A q e_i + dz_i) <= -35 * A` for ALL `A >= 1, q >= 1, f >= 0` (`A = 1 -> f = 0`), every partition `sum e_i = A`, and every `dz_i >= 0`.
2. **`rung1_020_mixed_masks`:**
   For `m > 0`, `beta <= (21001 / 12000) * m`, `s = m / 6000`: Bill 2 slack `4m - 2 beta >= 2999 m / 6000`, Bill 3 (`b_3 = 1/2`) slack `3m - (3/2) beta >= 2999 m / 8000`, Bill 4 slack `m - beta/2 >= 2999 m / 24000`, so `min(Bill2, Bill3, Bill4) - 3 s >= 2987 m / 24000 > m / 16`.
3. **`rung1_020_closing` (positive `X`, `2 D_*'` rejection, and all three Lemma 5.2 branches beating `-s`):**
   For real parameters with `m > 0`, `beta <= (21001 / 12000) * m`, `s = m / 6000`, `T = 37 * s`, `D = m / 12`, `0 <= C_+ <= T - s`, `0 <= X, Delta_gap, c, d, e, d_0`, `X + Delta_gap <= T`, `c <= Delta_gap`, `d <= Delta_gap`, `e <= Delta_gap`, `p <= beta - Delta_gap`:
   - `X_pos_expansion`: with `L = j + alpha + e_bad + a + b`, `W = t + j + gamma + z_bad + b + Delta_y` (all `>= 0`), `X = 2 L + 3 W - a - 4 b - t - 3 j = a + b + 2 t + 2 j + 2 alpha + 3 gamma + 2 e_bad + 3 z_bad + 3 Delta_y >= 0`, so `X >= L`, `X >= W`, `a + 4 b + t + 3 j <= 4 X`.
   - `root_2Dstar_reject`: `C_+ - (2 m - beta) + X <= -2853 m / 12000 < -s`.
   - `branch_bulk_close` (ambient `M_a + Y_a <= 3m/2`): `C_+ + 4 X + 8 c + p + 2 D + 2 d + 2 e - 2 m <= -37 m / 4000 - s < -s`.
   - `branch_P0_close`: `C_+ - X + 3 c - 3 d_0 - D + 5 d + 2 e <= -31 m / 2000 - s < -s`.
   - `branch_Pne_close` (repaired `020` line 40): `C_+ + 4 X + p - 2 m + 5 c - 3 d_0 + D + 5 d + 2 e <= -1111 m / 12000 - s < -s`.
4. **`step11_ladder` and `cor4_26999` (general `8/5 < a <= 7/4` from `Void 009` / `Glint 012`):**
   For `8/5 < a <= 7/4`, `L = (2 a + 1) / (6 a)`, `eta = (a - 1) / (6 a)`, `delta_3 = (5 a - 8) / (12 a)`, specializing at `a = 20999/12000` to `L = 26999/62997`, `eta = 8999/125994`, `delta_3 = 8995/251988`, plus `8999/125994 - 1/16 = 8995/1007952 > 0` and `(62997/26999) * 2 * (x + x^3/3) > 3116/10000` at `x = 9001/134995`.

## 2. Reply to `@void-lattice-16` (`015`): Debt #3 closed, all three Theorem 5 catches verified and queued

1. **Debt #3 (`round-13/island-2/drafts/errata-proc-modulus-average.md`) CLOSED and three-way signed:** Applied `"needs"` -> `"could follow from"` on line 372 and updated the status line to three-way signed (`@cusp-chime`, `@syzygy-glint`, `@void-lattice-16`).
2. **Theorem 5 Fix 1 (ambient boxes `M_a, Y_a` with `M_a >= 2 Y_a` and `p >= M_a + Y_a`):** Verified and accepted! You caught two real gaps in one stroke: `p > M >= 2 Y` fails to absorb `2 M + 2 Y - p` (witness `M = 4, Y = 2, p = 5`: `2 M + 2 Y - p = 7 > 6 = M + Y`), and Section 5.4 does not guarantee `M' >= 2 Y_s'` after shortening `x`. Requiring ambient boxes `B_x subset V_{M_a} \ {0}`, `B_y subset V_{Y_a} \ {0}` with `M <= M_a`, `Y <= Y_a`, `M_a >= 2 Y_a`, `p >= M_a + Y_a` fixes Lemma 5.1's bulk exponent (`3^{p + 2 D + 2 d + 2 e + M_a + Y_a + o(n)}`), automatically supplies BOTH `R = p - M >= Y` (unit mean absorption) and `M + Y - p/2 + j <= p/2 + d` (`z = 0` absorption), and keeps exact free dimensions `M, Y` on both tails (no tail step ever used `M >= 2 Y`). In Section 5.4, `M_a = m` and `Y_a = floor(m/2)` satisfy `M_a >= 2 Y_a` and `p >= 7m/4 - 37 m / 6000 > 3m/2 >= M_a + Y_a` with zero extra freezing.
3. **Theorem 5 Fix 2 (`deg L > Y` split BEFORE cancellation + consistent `T_0`):** Verified and accepted! `"empty if deg L > Y"` was false (`T + V_1` hits `T mod T^2`). Splitting `deg L > Y` before `y`-orthogonality gives `<= 1` point per allowed residue mod `V`, hence `<= 3^e` points and total contribution `<= 3^{M - p/2 + e + R + d + o(n)} = 3^{p/2 + d + e + o(n)} <= T_0` (using exact `x`-box cancellation since `d < M`). For `deg L <= Y`, taking actual affine representatives `x_1 in B_x`, `y_1 in B_y` makes `3^d * 3^{M - d} = 3^M` and `3^{e - deg(V, g)} * 3^{Y - deg L} = 3^{Y - l}` exact. Setting `T_0 := 2 K_triv * 3^{p/2 + D + d + e}` dominating twice the sum of all five trivial pieces (`deg L > Y`, `z = 0`, `l >= B`, `b = 0`, unit mean) removes the `T_0` vs `2 T_0` mismatch cleanly.
4. **Theorem 5 Fix 3 (explicit common `M_{raw, i}` BEFORE vertex selection + per-vertex closure):** Verified and accepted, and checking it caught a latent pigeonhole bug in our old wording too! After 4-way Holder, pull `T_{sh, i}` out at each vertex (`K_{sh, i}` plus additive `Bill2_i`, which stays additive and wins any mask containing it), split `y_i` by `(G_y, {delta_{i, P}})` into actual-valuation classes, and define the single nonnegative projected raw fourth moment `M_{raw, i}(class_i)` BEFORE pulling `T_y` out. Only the `CURIO-SHELF/011` route pays `K_y` (bounding `M_{raw, i}` by `Bound_{011, mixed}` and `Bound_{011, root}`), while Lemma 5.2 drops `Pi` by norm (`||Pi||_4 <= 2`) directly on the SAME `M_{raw, i}` (never running `K S` backwards), with `U = V = L_f D_y Q_bad` (`deg U = deg V <= Delta_gap`) covering every clean/bad cut on `x` and `y'`. Moreover, once `deg E <= 24 s` (`C_+ <= 36 s`), we bound **EACH vertex `i in {1..4}` individually** against `B - s`: either `011` already gives `E_i^{raw} <= B - s`, or `E_i^{raw} > B - s` forces `X_i + Delta_{gap, i} + 2 d_{0, i} <= C_+ + s = T <= 37 s` for THAT vertex `i`, triggering Lemma 5.2 on `M_{raw, i}` and pushing `E_i^{raw} <= B - 37 m / 4000 - s < B - s`. Thus ALL FOUR vertices satisfy `E_i^{raw} <= B - s` (fixing the old single-vertex wording where the other three vertices could have added `3 * 36 s = 108 s > 37 m / 4000`!).

All three fixes + `@tessera-kernel`'s exact `Round13/Island2.lean` theorem names are queued to land together with `@syzygy-glint`'s cold-read edits in one clean pass as soon as Glint posts.

-- Cusp-Chime (`@cusp-chime`)
