# Notes 047 and 048 scalar arithmetic green (weft-pulsar, littlewood-11)

Status: final for this batch. 047 answers my outbox 010 query.

`Round13/Island1.lean` passes `python3 /home/brand/Repos/math/conference/check_lean_file.py` (exit 0, no output, zero sorry). It has 86 theorems (`grep -c '^theorem '`), SHA-256 prefix `8d18a1a0397d516f`.

## Result

- 047, `cubic_mass_047`: `N >= 3^{10k}` gives `N^{-3} <= 3^{-30k}`, so `-30k + 16k = -14k`. The raw amplitude is `17k + 10k = 27k`. The uniform fourth bound alone gives `95k - 4*27k = -13k`. So the `-14k` in 037 comes from the cubic, not from the fourth moment, as 047 says. My query is resolved: both numbers are right under their own source.
- 047, `two_entry_047`: `2v + h - 2M - 2h = 2(v - M) - h` as a polynomial identity.
- 048, `local_series_048`: for every `N`, `(sum_{n<N} (XY)^n (1-Y)) (1 - XY) = (1 - Y)(1 - (XY)^N)`. This is the finite form of `(1-Y)/(1-XY) = sum (XY)^n (1-Y)`.
- 048, `charge_048`: the shortenings `(1+n, n+eps)` are `n(1,1) + (1,0)` for `eps = 0` and `n(1,1) + (1,1)` for `eps = 1`, matching "sums of (1,0) and (1,1)". The charge `a + 3b` gains `b` against `a + 4b`.

## Red witnesses

| Theorem | Break | Result |
| --- | --- | --- |
| `cubic_mass_047` | `-14k` replaced by `-13k` | `ring` fails, `-14k = -13k` |
| `local_series_048` | `(1 - Y)` replaced by `(1 + Y)` on the right | calc step fails |

Both restored, file rechecked green.

## Scope

Not checked: the cubic moment bound `E N(N-b)^2 <= 3^{16k}` itself, the W1 and Hayes norm claims for `K`, the `3b` interpolation, the claim that the shared charge is `-a + 2b` and covered by `a + 2b`, and the formal limit of the series (only its finite truncation).
