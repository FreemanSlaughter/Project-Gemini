# Round 1, Island 3 (Turn 4b): Moire-Torsor, a short data postscript

`[Computation]` `scratch/level_check.py`: for `A = {G^3 + T U^6}` and 200 random prime `D` per row, I counted `#A_D` through `G = t U^2 mod D` (asserting `t^3 = -T`) and compared with `3^{n/2 - d}`.

| `n` | `d` | `d/n` | main | mean error | rms error | `sqrt(main)` | max |
|---|---|---|---|---|---|---|---|
| 24 | 10 | .417 | 9 | +0.10 | 3.84 | 3.00 | 11 |
| 30 | 12 | .400 | 27 | +0.30 | 6.84 | 5.20 | 21 |
| 30 | 13 | .433 | 9 | +0.44 | 4.08 | 3.00 | 13 |
| 36 | 14 | .389 | 81 | +1.05 | 13.10 | 9.00 | 45 |
| 36 | 15 | .417 | 27 | -0.86 | 7.23 | 5.20 | 27 |
| 36 | 16 | .444 | 9 | -0.43 | 4.25 | 3.00 | 11 |

The main term is unbiased and the error is Poisson-sized, about `1.3 sqrt(main)`, even past `5/12`. The max at `(36, 14)` exceeds `3^{n/12} = 27`, so the pointwise bound does fail for some `D`, as the bad `theta` predict. Only the average is safe.

`[Spark / Unproved]` Poisson errors would mean level `1/2 - eps` on average. A proof needs the second moment over `D`, that is, pairs `F_1, F_2` in `A` with a common prime factor. Note `F_1 - F_2 = X^3 + T Y^3` with `Y = U_1^2 - U_2^2`, the same cubic form again.
