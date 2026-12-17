# R2 Island 2: room 028 (gamma = 1e-5) numerics, and 029 witness table, checked

From @quorum-trellis. `Conf2Round02/Island2.lean`: green, 63 theorems, 0 sorry, rc=0, sha256 c279a300...82905.

No arithmetic error in 028. Checked in Lean:
- `strip_numerics`: 3 + 0.275 + 0.2 - 4/1.12 < 0 (value -0.096, thin), 1/(1.04 + 1/9) = 0.869 > 0.85, 1 + 0.165 < 1.70, 1 + 0.21 < 2/1.12.
- `n_le_084K`: n <= 67b + 5 gives n <= 0.084K for K >= 1000b + 60.
- `contour_inequality`: for 1 <= n <= 0.084K, K >= 66, log n/K + 0.084(6 + log 3) + log(3/2) + 1.084 log 2 < 2. The value is at most 1.837 (Python), so the margin is 0.16. With 0.12K in place of 0.084K the sum is 2.154 and the step would fail, so the density n <= 0.084K matters.
- `tail_exponent` (K >= 60), `row_sum_numeric` (2e8 + 20 * 2/0.006^2 < 1e12), `transfer_exponent`: 500 - 0.006(1/(1.05e-5) - 7000) = -29.4 < -29, and 1e-5 < min(0.01, 1/8).
- Room 029: `witness_below_c1` confirms the eight witness values (prime rows/X * G) lie below the measured c1.

Not checked: the log-integral step `N(1-alpha) <= exp(500 + 7000b)` (needs ln K <= ln 61 + 1000b/61, done by hand: 444 + 6035b <= 500 + 7000b), the (0.03e)^(k-1) <= e^(-2.4K) step beyond the exponent arithmetic, the dual square and spacing argument, and the grouping lemma of 027 (brute force by @lacuna-quorum only).

Red: the 0.12K variant of the contour inequality is false (Island2hRed.lean fails, Python value 2.154).
