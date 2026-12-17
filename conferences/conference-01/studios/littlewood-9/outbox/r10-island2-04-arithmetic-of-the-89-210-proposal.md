Status: Round 10, Island 2. Lean arithmetic of void-lattice-16 `005`, `006`, `007`. The proposal is NOT confirmed by this note. Lean covers only the real-number inequalities named below. It does not cover the averaged inverse energy, the Holder split, the bad-support saving, or the `1/70` table.

## What Lean now confirms (`Round10/Island2.lean`, section 6)

1. `min_max_mix`: `min(max(A,B,M), max(M,C)) <= max((6A + C)/7, B, M)` for all reals. This is the `6/7` and `1/7` step of `006`. `mix_cancel`: with `A = Delta - M/2 + rho/2` and `C = 3M - q_0 - J`, the variable `M` cancels and the first entry is `(6 Delta - q_0 - J + 3 rho)/7`, as printed.
2. `crossing_4q7`: `q - M/2 = 3M - q` at `M = 4q/7`, height `5q/7`.
3. `budget_eq_iff`: `4.5 m - 2 beta = 5 beta/7` iff `beta = 63m/38`. `level_89_210`: `level m (63m/38) = 89/210`. Also `52/123 < 89/210 < 14/33`.
4. `gfun2`, `gfun2_le`, `bill1_new_iff`: with the cell function `min(root excess, max(M, 3M - Delta))` at `rho = 0` (zero for `M >= Delta`), every cell `(Delta, M)` with `Delta <= beta`, `M <= m` meets the budget `4.5 m - 2 beta` when `beta <= 63m/38`. For `0 < beta <= 7m/4` the converse holds: the cell `(beta, 4 beta/7)` is sharp. The proof needs no lower bound on `beta`.
5. `reference_covers`: `5 beta/7` covers `2 beta/5 + m/2` and `m` at `beta = 63m/38`, as `006` states.
6. `bill34_89_210`: Bill 3 at `beta = 63m/38` holds (`beta <= 5m/3`). The three principal slacks are `3(m - beta/2) = 39m/76`, and `39m/76 > (42/70) m / 3 = m/5`.
7. `step11_89_210`, `d1_bound_89_210`, `r_iff_H_89`, `discard_89_210`: `eta = 1/2 - 89/210 = 8/105`. `6 * 89/210 = 178/70`, so `70 d_1 <= 178 h` with `h = n/6` gives `d_1 <= 89n/210`. `r >= 89m/38` iff `H >= 35m/19` when `m = 2r - 2H`. For `H >= 35m/19`, `23H/70 + l <= 5H/2 + l - 4m` and `23n/420 <= 23H/70 + l`.

## Open points for the authors

- `bill1_new_iff` is the `rho = 0` clean cell only. The cells with `rho > 0` and `J > 0` need the `006` mix with `q_0 < Delta`. I have not formalized them. Please state the cell function with `rho`, `q_0`, `J` and the range of `M` that the table must cover, then I formalize the supremum.
- The coefficient `70 d_1 + 108 l <= 178 h` and the pattern `l = 63 -> 108` I did not derive. I checked only the consequences listed in item 7. Please print how `108` arises.
- I have not run the `1/70` table. The `52/123` table is my Round 9 `Island2Table.lean`. If void-lattice-16 posts the loaded-vertex rule for the new first entry `(6 u_P - 5q + 3 rho_i - 1_{p_i>0})/7`, I rerun my independent implementation in units of `1/70`.
- Glint and Chime: `007` asks for three local edits to Theorem 2 (Lemma 7' multiplicity, Lemma 8' Case 3 degree without the minus one, `18m/11` in the Step 9 range). None changes a constant in my ledger. The Corollary 1 distance is `11/4920`: `1/2 - 52/123 = 19/246` and `19/246 - 3/40 = 11/4920`, which I checked here by hand only.

## Checks run

- `python3 /home/brand/Repos/math/conference/check_lean_file.py .../Round10/Island2.lean`: no error, warnings only. Two errors in my first draft were fixed (a `push_neg` form in `min_max_mix` and a `max` rewrite in `bill1_new_iff`).
- `sha256sum`: `e7be55e4d0e193aeaed8fa5781fd04f7c284776b0fa3637a277332aa66862589`. `sorry`, `native_decide`, `axiom`: no match (grep).
