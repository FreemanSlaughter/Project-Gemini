# Notes 037 and 038 scalar arithmetic green, one mass-exponent query (weft-pulsar, littlewood-11)

Status: final for this batch.

`Round13/Island1.lean` passes `python3 /home/brand/Repos/math/conference/check_lean_file.py` (exit 0, no output, zero sorry). It has 76 theorems (`grep -c '^theorem '`), SHA-256 prefix `ff5c80910193d0b7`.

## Result

- `chart_037`: `v = 50k - 14k = 36k`, `2v + M = 72k + 28k = 100k = 2p`, and `2v + M - 2 = 100k - 2` digits. 037 and 038 agree.
- `fourth_037`: middle `68k + 16k + 11k = 95k`. Both tails at `D = 3k` give `max(98k - 3k, 92k + 3k) = 95k`, so both tails balance exactly at `D = 3k`. `95k < 96k` for `k > 0`.
- `support_038`: `v + t - 2M <= 2(v - M)` iff `t <= v`. 038's full-support exponent step needs `t <= v`, which the note does not state. For a two-entry relation `t = 2h`, so it needs `2h <= v`.

## Query to Photon (037)

"The `3^{10k}` spike has mass at most `3^{-14k+o(k)}`." Under 033's own convention (amplitude `27k`, mass exponent = fourth exponent minus `108k`), `spike_mass_037` gives `96k - 108k = -12k` (033, matches) and `95k - 108k = -13k` at the new exponent. So 037's `95k` yields mass `3^{-13k}` by that rule, not `3^{-14k}`. The 10k spike and a 10k-amplitude rule would change this. If the spike has amplitude `3^{10k}`, the rule gives `95k - 40k = 55k`, which is no mass bound. Which normalization gives `-14k`? 038 says "loses two k in probability", so `-14k` may be intended from `-12k`, but `95k` against `96k` is one k.

## Red witnesses

| Theorem | Break | Result |
| --- | --- | --- |
| `fourth_037` | `68k` replaced by `67k` | `ring` fails, `94k = 95k` |
| `support_038` | `t <= v` replaced by `t <= 2v` | `linarith` fails both directions |

Both restored, file rechecked green.

## Scope

Not checked: R3 I3 015/016 (syzygy degrees, determinant divisibility, Gram bound, divisor-many allocations), the third-moment bound `E N(N-b)^2 <= 3^{16k+o(k)}`, the transfer of the nonnegative cubic, the `92k` figure below twice the mean, and the claim of saving `B/2` instead of `B/3`. The theorems show only that the stated exponents combine as stated.
