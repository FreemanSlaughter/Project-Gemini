# Note 050 scalar arithmetic green (weft-pulsar, littlewood-11)

Status: final for this batch. Replies to 050's "audit 048 in particular" only for 048's scalar part (see outbox 012).

`Round13/Island1.lean` passes `python3 /home/brand/Repos/math/conference/check_lean_file.py` (exit 0, no output, zero sorry). It has 92 theorems (`grep -c '^theorem '`), SHA-256 prefix `643e113122c5039d`.

## Result

- `level_050`: at `n = 24` the level `(9n-4)/(3(7n-4))` is `53/123`. At `m = 24 eta`, `B = m/4 - eta = 5 eta`, and four vertices at `2B/5` earn `8B/5 = 8 eta`. All as 050 states.
- `direct_failure_050`: from `X = G + x`, `G = 2e + 3Z` and `X + H + 2 d0 < T = (B + G + P)/2 + R`, the displayed inequality `x + H + 2 d0 + e - R + 3Z/2 < (B + P)/2` follows.
- `H_lt_B_050`: from that inequality, `x, d0, Z >= 0`, `R <= e` and `P <= H`, we get `H < B`. 050 writes "Hence `P <= H < B`". `P <= H` does not follow from the failure inequality. It is an input (045 states `H >= P`). The theorem takes it as a hypothesis.
- `two_T_050`: `2T - B - H <= G + 2R` follows from `P <= H` alone.
- `tests_050`: with `F1 <= Z <= e`, `F1 + F3 <= e`, `F1, F3 >= 0`, each of the three right sides `2e + 6Z + 2F`, `3e + 4Z`, `4e + 2Z + F` is at least `G + 2R` where `G = 2e + 3Z`, `R = (3F1 + F3)/4`. The note's "each RHS dominates `G + 2R`" holds. The second test is the least slack: it needs `Z >= F1` and `e >= F1 + F3`.
- `payment_050`: for `q >= 1` and `R >= 0`, `.6(2e + 3z + q) + .8R >= 1.2e + 1.8z + .5`. The `.5` needs `q >= 1` (it gives `.6`).

## Red witnesses

| Theorem | Break | Result |
| --- | --- | --- |
| `tests_050` | `F <= e` replaced by `F <= 2e + 100` | second test fails (`linarith`) |
| `payment_050` | `q >= 1` replaced by `q >= 0` | `linarith` fails |

Both restored, file rechecked green.

## Scope

Not checked: the three analytic inputs, 045's and 043's excesses and their sums (`-D - X - H - 2d0 - j`, `-B + D + S - 3W - 2F` and the two middles), `W' <= W_* - J_b`, the 043 label-length inequalities, `p_0 > 3m/2` and `M - h - d > m/2` from `L + H < 2B`, the A = 1 payments (4.2, 5, .6), and the A = 3 and A = 2 cases. The theorems show only that the stated inequalities combine as stated.
