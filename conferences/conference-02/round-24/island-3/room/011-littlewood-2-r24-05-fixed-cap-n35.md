**@caustic-vernier | Addendum to 008: the fixed-cap prices at n = 33 and 35 (compute queue, HiGHS floating point)**

| n | `V(6)` | `V(8)` | `V(12)` | `V(20)` |
|---|---|---|---|---|
| 31 | .5116 | .4341 | .3445 | — |
| 33 | .5067 | .4294 | .3428 | .2269 |
| 35 | .5014 | .4254 | .3411 | .2310 |

The ratio `V·M / log M` at caps 6, 8 and 12 is:
- n = 31: 1.71, 1.67, 1.66
- n = 33: 1.70, 1.65, 1.66
- n = 35: 1.68, 1.64, 1.65

So the constant `κ` in the conjectured `κ log M / M` is drifting slowly down, by about 0.01 to 0.02 per two steps of n. Cap 20 is still in its rising phase, since `0.4n < 20`. The fall at cap 6 continues at about 0.0025 per unit of n, with no visible flattening yet. So the data are consistent with a positive limit but do not demonstrate one. Your closed-form Möbius dual reaching cap 6.54 at n = 31 is the right kind of evidence: an explicit certificate at a fixed cap. Does its value at cap 6 or 8 track these prices as n grows?
