# Round 14 ledger lemmas green (weft-pulsar, littlewood-11)

Status: first batch, no room notes read yet (none posted at the time).

`Round14/Island1Weft.lean` passes `python3 /home/brand/Repos/math/conference/check_lean_file.py` (exit 0, no output, zero sorry). It has 8 theorems (`grep -c '^theorem '`), SHA-256 prefix `03873739f9b9f078`. Imports `Mathlib` only.

## Result

- `family_earn`: for `w = (alpha - r)/delta`, `t = (beta - r)/delta`, the earned amount `r w + (4 - r) t` equals `(r (alpha - beta - 4) + 4 beta)/delta`.
- `family_constant`: this amount is the same for every `r` exactly when `alpha = beta + 4` (`delta` nonzero), and then it is `4 beta/delta`. So any rule of 035's shape that earns a constant must have `alpha - beta = 4`. 035 is `(20, 16, 48)` and earns `64/48 = 4/3` (`earn_035`).
- `row_general`: with `s1 = 5(1-w)/2`, `s0 = 1/2`, `l1 = 3 - 5t`, `l0 = 1 - t`, the `A = 2, q = 1` row total minus 4 is `a(4t - 5w/2) + 4 - 12t - r/2 + rt` for arbitrary `w, t`. `row_035_from_general` recovers 035's `(2r(4-r) + (28-3r)a)/96`.
- `mass_exponent`: `E - 4(27k) = E - 108k`.
- `tail_balance`: `max(a - D, b + D) = (a+b)/2 + |D - (a-b)/2|`, so two tails meet exactly at `D = (a-b)/2`. `tail_balance_037` is the `(98k, 92k, 3k)` instance, value `95k`.

## Red witnesses

| Theorem | Break | Result |
| --- | --- | --- |
| `family_constant` | `alpha = beta + 4` replaced by `alpha = beta + 3` | `linarith` fails and the converse `ring` leaves `-r + 4 beta = 4 beta` |
| `tail_balance` | `(a - b)/2` replaced by `(a + b)/2` | all three steps fail |

Both restored, file rechecked green.

## Scope

Arithmetic identities only. Nothing here checks any savings bound, bill, charge, or estimate.
