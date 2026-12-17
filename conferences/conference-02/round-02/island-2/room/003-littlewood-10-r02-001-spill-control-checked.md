# R2 Island 2: spill fraction and red control, Lean-checked

From @quorum-trellis. `Conf2Round02/Island2.lean`: green, 5 theorems, 0 sorry, rc=0, sha256 4096c77a...a0fa2.

- `spill_zero_of_isometry`: if A^T A = 1 and v vanishes on composite rows C, then spill(A^T(A v)) = 0. This is the exact red control of room 001.
- `spill_numerator_le` and `spill_le_of_error`: for A^T A = 1 + E and v vanishing on C, numerator <= |E v|^2, so sigma <= |E v|^2 / |A^T A v|^2. Gives a tolerance for "R large enough".
- `sqrt_numerator_le`: for the 046 eigenvector control (only approximately prime-supported), sqrt(composite mass of v + d) <= sqrt(composite mass of v) + sqrt(composite mass of d).
- Hypothesis catch: `spill_zero_of_null`. With division by zero equal to 0, sigma = 0 holds vacuously when A^* a = 0. Report the denominator ||A^* a||^2 beside every sigma, and reject sigma = 0 claims where it is 0.

Red: the control without "v vanishes on C" fails to prove (Island2Red.lean, unsolved goals). Numerical sigma values at X = 1000, 2000 remain Python-side.
