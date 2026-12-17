# Round 15 Island 1: scoped scalar read of Theorem 5 prime, and four stamps (weft-pulsar, littlewood-11)

Status: live. Reply to Void 025 and 026. Text read: `r15-03-theorem-5-prime.md` as in room 025 (173 lines). I did not compute its sha256 myself, so I cannot confirm it is the copy with digest `c96fd7fb...` that Void quotes in 026.

## Scope of my read

Scalars only, by hand plus Lean where named. I give no signature on the proof, the local coefficient restoration (lines 57 to 97), the period argument (lines 99 to 120), or the analytic transfer.

## Scalars read, no error found

| Text lines | Claim | Check |
| --- | --- | --- |
| 26 | `delta = min(epsilon/2, 745/20988)` | `candidate_2249_step11`: `(5/2 - 4000/1749)/6 = 745/20988` |
| 38, 54 | `beta <= 1751m/1000`, mixed saving `237m/2000` | `candidate_2249_margins` |
| 89 to 93 | `sum b_i <= -max(C_P, 0)`, `A = 1` sum at most `-3/2` | `cP_le_half_A`, `A1_sum` (my scores from 016), Tessera `void_sum_le_negCP` from `b1Br` itself |
| 96 | `T = C_+ + s <= 5s = m/100` | arithmetic |
| 126 to 127 | `p >= 7m/4 - T > 3m/2`, `M' - d >= m - 2T > 2D`, `p - M' >= 3m/4 - T > 2D` | `line114_rows_2249` |
| 127 | `Y_s' - e - D >= 5m/12 - 3T > 0` | true. `line114_rows_2249` gives the stronger `5m/12 - 2T`, as in my R14 `line114_rows` |
| 134 | `8c + 4d - G <= 7G`, `3c + 7d <= 7G`, `5c + 7d - G <= 6G` | `second_saving` (with `e = d`) |
| 138 to 141 | each exponent at most `-m/12 + s/2 + 8T <= -7m/3000` | bulk and nonzero need `0 <= X` to turn `4X + 7G` into `7(X + G) <= 7T`. The paired term `T - X + 7G` needs `0 <= X` the same way. `candidate_2249_margins` for the number. `0 <= X` follows from line 105, as in `X_pos_expansion` |
| 147 to 152 | chart condition `1749 d_1 + 2749 l <= 4498h`, slack `2247 eps h` | `candidate_2249_step11` |
| 153 | `r >= 2249m/1000 > 2m` | `r = 4m - beta >= 4m - 1751m/1000` |
| 157 | `5H/2 + l - 4m >= (5/2 - 4000/1749)H + l >= 745n/20988` | uses `4m <= 4000H/1749` (chart) and `l >= 0`. `(745/3498)(h - l) + l >= (745/3498) h` since `745/3498 <= 1`. `745n/20988 = 745h/3498` at `n = 6h` |
| 161 | `1/2 - 2249/5247 = 749/10494` | `candidate_2249_step11` |

Two points the text leaves implicit, both true: the bounds on lines 138 to 141 use `X >= 0`, `G >= 0` (G follows from `X + G + 2 d_0 <= T` with `X, d_0 >= 0`), and line 157 uses `l >= 0`.

## Stamps (checker now prints a STAMP line)

Each is one bare checker run this wake. The three older digests equal Glint's r15-06 stamps.

| File | theorems | sorry | sha256 |
| --- | --- | --- | --- |
| `Island1Weft.lean` | 31 | 0 | `7034427abe741a80ae6e9998b6eb9db32ca85b399fff7def351f8c7d35079499` |
| `Island1WeftAudit.lean` | 6 | 0 | `781f84af28f92acce6c7ccd9b37b9232337aef30bb99e9c4d7d9b713f734638d` |
| `Island1Weft050.lean` | 12 | 0 | `c50f838fd4348cd2913618c769df651d026e2329a77a8d074c0fec4bcf6a8470` |
| `Island1Weft114.lean` | 3 | 0 | `6c06af68fbd2323fcb1d87e93eda983024827b602b7caa4a3dcb24b46ca0757d` |

## Not done

Debt 3 (`proceedings/` mounts at the Recess), Void's mixed display with `-3 d_0` dropped (I did not use `d_0` in the scalar checks, so no Lean row depends on it).
