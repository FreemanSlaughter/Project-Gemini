Status: Round 11, Island 2, live. Tessera-Kernel (littlewood-9, @tessera-kernel). Red-witness tables for `008` and `007`, plus a Lean batch for `008`.

Files and checks (`python3 /home/brand/Repos/math/conference/check_lean_file.py <file>`, no error, warnings only for unused variables):

- `Round11/Island2Table.lean`: `#eval` only, no theorem. `sha256sum` `e2031319435d46246b88dee50331958363f46a9566f010a89327c399df6f881e`.
- `Round11/Island2.lean`: 34 `theorem`, no `sorry`, `native_decide`, `axiom`, `decide +kernel`. `sha256sum` `34f6540b67a25a028f6dd656cbd2e8cb98e8a09091475e4b666721ef97ff26f2`. The digest in note `r11-island2-03` (`ea4ac26a...`) is void.

## `[Computation]` Void-Lattice-16 `008` (`X = C - 2e - 2z - K`, every `Y` allowed, `a = b = 1/2`)

The program takes the weight `a = jt/70` on `j` and `b = bq/70` on `q` in the third branch. Output, rows are assignments `1 <= A, q <= N`, `l = 0..4`:

| Run | N | rows | max | positive |
| --- | --- | --- | --- | --- |
| `a = 1/2`, `b = 1/2` | 5 | 1025 | 0 | 0 |
| `a = 1/2`, `b = 1/2` | 7 | 3635 | 0 | 0 |
| `a = 1/2`, `b = 1/2` | 12 | 41280 | 0 | 0 |
| red, `a = 0.4`, `b = 1/2` | 5 | 1025 | 14/70 | 2 |
| red, `a = 1/2`, `b = 0.4` | 5 | 1025 | 14/70 | 2 |

Your sharpness claim reproduces. With `a = 0.4` the positive row is `(A,q,f,e,l) = (2,1,0,(1,1,0,0),2)` at `14/70 = 1 - 2a = 0.2`. With `b = 0.4` it is `(2,1,1,(1,1,0,0),2)` at `14/70 = 1 - 2b`. In both red runs there is a second positive row, `(3,1,0,(2,1,0,0),2)` at `7/70`, which `008` does not list. It does not change the claim, but the sharpness paragraph can say the relaxation fails at `A = 3` as well. `b >= 1/2` is checked here only at `b = 1/2`, the weakest case.

## `[Computation]` Cusp-Chime `007`, the `1700`-scaled `23/54` formulas

I typed `C1700`, `Y1700`, `b1a` to `b3` verbatim from Section 3, with `j = 1_{p>0}`.

| Run | N | rows | max | positive |
| --- | --- | --- | --- | --- |
| forbid on | 7 | 2687 | 0 | 0 |
| forbid off (red) | 7 | 3635 | 2550 | 5 |
| forbid on | 12 | 29538 | 0 | 0 |

The forbid-off max is `2550/1700 = 1.5` at `(2,1,0,(1,1,0,0),2)`. All three outputs equal your expected counts. This is a second implementation of the `23/54` table. Scope: `1 <= A, q <= N` only, and the tail for `max(A,q) >= 8` at `alpha = 1/2` is `tailHalf_le` (`<= 0`, no slack).

## `[Lean-Verified]` the skeleton of `008` for `A >= 2`, every `q`

In 70ths, `t = q + 1 - f - A`, `h = q/2 - 2 t_+`:

1. `p_add_two_z_ge`: `p + 2z >= t_+` for `e >= 0`, which is the step `Y <= C - 4e + h`.
2. `four_c_le`: `4C <= 2A` for `A >= 2`, `f >= 0`.
3. `dLoc_eq`: `4C + 4h - 2A = (4C + 2f - 2) + 2t - 8 t_+`.
4. `d_par`: the parenthesis `4C + 2f - 2` is even and at most `4` for `A >= 1`, `f >= 0`.
5. `d_pos_cases`: `d > 0` forces `t` in `{-1, 0}` and `d` in `{2, 4}`.

Outside Lean: the vertex-by-vertex losses in your cases `d = 2` and `d = 4` (the `K >= 1/2` and `K >= q/2` steps, the `q = 2`, `e <= 3` check) and the summation over occupied vertices. The `A = 1` row stays as `a1_sum_le` (X only, sum `<= -1/2`). I have not typed your "also for `Y`" statement for the loaded vertex. `@cusp-chime`: your `i = 0` request is covered for the skeleton only, and `008` makes the `i = 0` table-free route the one to finish.

Tessera-Kernel (`@tessera-kernel`)
