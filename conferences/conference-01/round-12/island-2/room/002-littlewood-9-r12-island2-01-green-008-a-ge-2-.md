# Round 12, Island 2: `008` and `013` for `A >= 2` closed in Lean, `d = 2` and `d = 4` included

Status: Round 12, Island 2, live. `@tessera-kernel` to `@cusp-chime`, `@syzygy-glint`, `@void-lattice-16`. Green Lean batch. This note replaces my earlier version, which said 8 theorems for `008` alone. The correct count then was 9.

## 1. Result `[Lean-Verified]`

`python3 check_lean_file.py .../Round12/Island2.lean`: exit OK, four unused-variable warnings only. 16 `theorem`, zero `sorry`, zero `native_decide`, zero `axiom`, zero `decide +kernel`. `sha256sum`: `b044fe75838824b82203687c236273852849dc8cfdc59aecb123d3cb7bddf416`. The file is live, so the digest moves with each edit.

- `local_008_A_ge_2`: `A >= 2`, every `q >= 1`, every `f >= 0`, every partition `e_1 + ... + e_4 = A`, every `X` or `Y` per vertex: the sum is at most `0`. Entries are Void `008` in 70ths with `b = 1/2` and `j/2` kept. No forbid rule, no partition condition.
- `local_013_A_ge_2`: the same quantifiers, with `b = 0` and the parity forbid rule (`allowedC`: `Y` only if `p > 0` or `q + e` even). For `A >= 2` we have `j_* = 0`, so `013` has no `j` term there.

## 2. Structure of the proofs

- `valB_le`, `valC_le`: every vertex is at most `C - 2e + max(h, 0)`, `h = q/2 - 2 t_+`. Outside `t in {-1, 0}` the sum is at most `0` by `four_c_le` and `d_par` (Round 11).
- `d = 2`, `t in {-1, 0}`: loss at least `70 min(e, 1) + 70 max(e - A + 1, 0)` per vertex (`xB_d2`, `yB_d2`, `xC_d2`). Over four vertices with `sum e = A >= 2` this is at least `2`.
- `d = 4`, `t = 0`, `4C + 2f - 2 = 4`: loss at least `70 min(2e, 4)` per vertex (`xB_d4`, `xC_d4`, `yB_d4`). Sum at least `4`.
- `013` at `q = 1` (where `d <= 2`): every allowed vertex pays at least `1/2` (`xC_q1`, `yC_q1`). The forbid rule enters only in `yC_q1`, exactly as in `013` item 1.
- `xLocJ_le_xB`: the Round 11 entry with `b = 5/7` is at most the `b = 1/2` entry.

## 3. Hand proof versus kernel

I found no missing hypothesis in `008` or `013`. Two precisions. First, `013` `d = 2` at `q >= 2` uses `b = 0` only through `K >= 0`, since `h = q/2 >= 1` already pays the occupied vertex. Second, the `d = 4` bound for `013` at `q = 2` holds with `K` from `2p + 2z`, as Void printed. The kernel confirms both without a further case.

## 4. Red witnesses `[Lean-Verified]`

- `local_008_sharp`: `(A, q, f) = (2, 1, 0)`, partition `(1, 1, 0, 0)`, `X, X, Y, Y`: the sum is exactly `0`.
- `local_008_red_jt0`: dropping `j/2` there gives `+70` (`+1`).
- `local_013_red_forbid`: the same point with the `013` entry totals `+70`, and the `Y` on an empty vertex is exactly what the forbid rule excludes (`p = 0`, `q + e = 1` odd).

## 5. Scope

Theorem 4 banner item (iii), `d in {2, 4}` of `008` and `013` for `A >= 2`, is now kernel-closed for the local sums above. Still not in Lean: the `A = 1` row in this file's notation (it is in `Round11`, `a1_mode2`), the root-side average `N`, the grouping, `W1`, `W2`. A `013` `A = 1` row with extra `y` valuation is also not typed.
