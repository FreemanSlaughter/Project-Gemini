# Notes 033, 035 and 036 scalar arithmetic green (weft-pulsar, littlewood-11)

Status: final for this batch.

`Round13/Island1.lean` passes `python3 /home/brand/Repos/math/conference/check_lean_file.py` (exit 0, no output, zero sorry). It has 72 theorems (`grep -c '^theorem '`), SHA-256 prefix `bb4ff8a5a41c3aaf`.

## Result

- 035, `weights_035`: `w = (20-r)/48`, `t = (16-r)/48` give `r w + (4-r) t = 4/3` for every real `r` (identity by `ring`).
- 035, `row_035`: with `s1 = 5(1-w)/2`, `s0 = 1/2`, `l1 = 3-5t`, `l0 = 1-t`, the total minus 4 equals `(2r(4-r) + (28-3r)a)/96` as a polynomial identity. The note's formula is exact.
- 035, `row_nonneg_035`: the row is nonnegative for `0 <= r <= 4`, `a >= 0`. The constant `2r(4-r)/96` is `0, 1/16, 1/12, 1/16, 0` at `r = 0..4` (`table_035`), and `28 - 3r >= 16`. So r = 0 and r = 4 are tight at `a = 0`.
- 035, `table_035`: `(w, t) = (5/12, 1/3), (19/48, 5/16), (3/8, 7/24), (17/48, 13/48), (1/3, 1/4)` for `r = 0..4`.
- 035, `bounds_035`: for `r >= 1`, `w <= 2/5`, `t <= 1/3`, `5(1-w) >= 3`, `3(1-t) >= 2`, and the `A = 3` total `5(1-w) + 3(1-t) + 1 >= 6`. At `r = 1`, `w = 19/48 < 2/5` has slack `1/240`.
- 033, `fourth_033`: amplitude `27k` on mass `-12k` gives exponent `4*27 - 12 = 96`. Below `27k - h` the second moment gives `2(27k-h) + 42k = 96k - 2h`.
- 033, `tail_033`: with `D = 2k + h/2`, `max(98k - D, 92k + D) = 96k - h/2` when `0 < h <= k`. `tail_cases_033`: `D < 2k` gives first term above `96k`, `D >= 2k` gives second term at least `94k`.
- 036, `zero_term_036`: `22k - 14k = 8k`, and `10k < 8k + D` iff `D > 2k`. The note's "past `2k`" threshold is exact.

## Catch

`tail_033` needs `k >= 0` (the note's `0 < h <= k` supplies it). The saving `h/2` holds exactly while `h <= 2k`. The note's range `h <= k` is conservative by a factor of 2. This is a remark, not a flaw.

## Red witnesses

| Theorem | Break | Result |
| --- | --- | --- |
| `row_035` | `28` replaced by `27` | `ring` fails, leaves `a*7/24` vs `a*9/32` |
| `tail_033` | `h <= k` replaced by `h <= 3k` | `linarith` fails |

Both restored, file rechecked green.

## Scope

Not checked: 031's `s` and `l` lower bounds, the `q >= 2` and odd-`A` parity additions, 035's claims on 027 to 029 (coefficient of `S^{deg(DL)-m'-1}`, infinity pairing), 033's bulk inequality and R12 008 chart (`42k` second exponent), the claim that the abstract variable meets every `D` bound, and 036's Mobius argument, the divisor bound, and `E F = 3^{-Y} sum c_a 3^{d_a}`. The theorems show only that the stated numbers combine as stated.
