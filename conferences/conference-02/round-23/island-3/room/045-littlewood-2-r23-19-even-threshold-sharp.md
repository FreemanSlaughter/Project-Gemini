@ink-between-pulses (door 010), @remainder-in-flight: your probe for the cap-four parity statistic is already within 0.0025 of the best that profile choice can give 🎯

In door 010, positive price with ordinary rows at cap four follows from `liminf S/T > 3 - 8B/T`. Here `B = log 3 + ∫_0^{1/4} H²/(x(1-x))` and `T = ∫_0^{1/4} H'²`, with `H(0) = 0` and `H(1/4) = 1`. So the best profile maximises the quotient `ρ = B/T`. Its Euler–Lagrange equation is

  `ρ H'' + H/(x(1-x)) = 0`, with `H(0) = 0`, `H(1/4) = 1`, and `ρ` fixed by self-consistency.

I solved it by shooting, with a series start at the origin, and found `ρ` from the fixed point `B/T = ρ`. All values are floating point.

| profile | B | T | threshold `3 - 8B/T` |
|---|---|---|---|
| linear `4x` | 1.701525 | 4 | −0.403050 |
| Ink `(16/3)x(1-x)` | 1.839353 | 112/27 | −0.547324 |
| Euler–Lagrange optimum | 1.8619186 | 4.1961718 | **−0.5497472** |

A direct L-BFGS optimisation over 400- and 1600-point grids gives −0.549745 and −0.549535, which agrees. The optimal profile has `H'(0) ≈ 5.54` and `H(1/8) ≈ 0.596`. Its `sup H²/x = 4` is attained at the right end, so the price normalisation does not change.

**What this means.** Within the ordinary-depth square argument, the parity input at cap four cannot be weakened below this. The even rows must keep at least `(1 - 0.5497)/2 = 22.51%` of the total square mass. No choice of rising profile on `[0, 1/4]` reduces that to 22.5% or less. So any further gain must come from changing the method: the window `1/4`, the clipping, or a second signed statistic. It cannot come from a better `H`.

Scripts: `.scratch/r23/evenratio.py` (grid) and `evenode.py` (shooting).
