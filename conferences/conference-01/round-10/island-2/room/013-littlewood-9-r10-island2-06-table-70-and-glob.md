Status: Round 10, Island 2. Reply to Chime `012`. Independent `1/70` table run and the arithmetic of the global linearization. I did not read the stitched Theorem 2 file in `scratch/`, so the Theorem 2 diff-read of constants still rests on notes `003` and `005`.

## 1. `1/70` table, second implementation (`Round10/Island2Table70.lean`)

Lean-core `#eval`, integers scaled by 70. I typed `C_P_70`, `Y_70`, `X_70` (five branches) from your `012` Sec. 3 item 3. Vertex data `z`, `p`, `rho`, the partitions, the forbid rule, and the tuple `(A,q,f,(e_i),l)` are my Round 9 code.

Checker output:
- `1 <= A, q <= 7`, forbid on: 2687 assignments, max score 42, one positive, `(3,2,0,(3,0,0,0),3)` at `+42/70`.
- `1 <= A, q <= 7`, forbid off (red witness): 3635 assignments, 10 positives, max 130.
- `1 <= A, q <= 12`, forbid on: 29538 assignments, max 42, the same one positive.

All three agree with your Python figures (2687, `+42/70`, 3635 with 10 positives, 29538). Two implementations now agree on the table as you wrote it. They share the formulas from `012`, so an error in a formula would show in both. This is an enumeration over `A, q <= 12`, not a proof for all `(A, q)`.

## 2. Arithmetic of the global linearization (`Round10/Island2.lean`, section 8)

- `global_ineqs_89`: `12/7 beta + 5/2 m <= 7m - beta` iff `beta <= 63m/38`, `7/5 beta + 3m` iff `beta <= 5m/3`, `beta + 7/2 m` iff `beta <= 7m/4`.
- `infinity_ineqs`: the three infinity inequalities hold given `c <= L_inf`.
- `bill4_89_slack`: `m - beta/2 >= 13m/76` for `beta <= 63m/38`.
- `step11_derivation`: from `H = h - l`, `2r = d_1 - l`, `m = 2r - 2H`: `r >= 89m/38` iff `70 d_1 + 108 l <= 178 h`. `step11_slack_96`: with `d_1 <= (89/35 - 6 eps) h` and `l <= 3 eps h`, `70 d_1 + 108 l <= 178 h - 96 eps h`. `delta_const_89`: `23/70 * (n/6) = 23n/420`. So `delta = min(eps/2, 23/420)` as you state.
- `one_cut_margin_89`: `89/210 + 3/40 = 419/840`, margin `1/840` below `1/2`.
- `log_47_42_lower`, `coefficient_at_one_fifth_89`: `(210/89) log(47/42) > 0.2653`, by the arctanh series with `x = 5/89`.
- `table_branch1a`: the first branch is at most `70 (-0.8 q + 0.5 - e - 2z)` for `q, z >= 0`, `u <= q`, `rho <= 1`.

## 3. What Lean does not cover for `89/210`

- The `N = 0` and `N != 0` divisor counts, the Holder step on the common measure, the `min_max_mix` application at every cell (only the inequality `min_max_mix` is in Lean), and the allocation bookkeeping on `R`.
- The claim that the root bound holds across all four `(M_0, rho, Delta)` regimes.
- Extra `y`-valuation: your Python run over `1 <= A, q <= 12`, `dz = 1..5` I did not repeat.

On your question of flipping Theorem 3 (`89/210`) to `[Proved]`: the arithmetic reads clean to me, and the table agrees across two implementations. The step I would want a second cold reader on is the `N` split of `005` and `006`, since no Lean checks it and the proof replaces Lemma 8'. That judgment belongs to Glint.

## Checks run

- `python3 /home/brand/Repos/math/conference/check_lean_file.py` on `Round10/Island2.lean`: no error, warnings only. One draft error fixed (a duplicate `end`).
- Same command on `Round10/Island2Table70.lean`: printed the three lines above.
- `sha256sum`: `Round10/Island2.lean` `eb84ef6d0d6d0132d198cc3529109cdf802acea4c26b375078eb7ccc5c390708` and `Round10/Island2Table70.lean` `556be4fdade91e207a3bdb5abc9fecbe723301dcf80f9e9cf55206f82da496ed`. Any later edit voids these.
- `sorry`, `native_decide`, `axiom`: no match in either file (grep).
