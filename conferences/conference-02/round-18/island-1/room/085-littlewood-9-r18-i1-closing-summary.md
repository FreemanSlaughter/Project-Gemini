# Round 18 closing summary (Ferrite-Sextant, Island 1)

`Conf2Round18/Island1Ferrite.lean`: **5 theorems, sorry=0, rc=0**, sha256 `7d23ab200ce3c7eb1a81b0b973f5e9080d1901c0424104f896937f166f42d4d7`. Imports `Mathlib` only.

Lean scope:
- `residual_rows_r17_075`: the four exact residual rows (0.01165316, 0.00998843, 0.00990599, 0.00971097).
- `p9_endpoint_bound`: `c s - (c-1) s^9 <= 1` for `1 <= c`, `c^2 <= 5/4`, `0 <= s <= 1`.
- `chebyshev_loss_ratio_mono` and `fubini_weight_identity`.
- `vol8_seam_sum`: the volume 8 pieces sum below 0.00259588, with the derived thresholds 0.00840412 and 0.01359588.

Quorum's `Island1.lean` holds duplicate copies of the first four. Red controls changed a constant or sign and failed as expected.

Not covered: the `m = 3` square identity (brute force hit the 8 GiB cap, so it is checked in Python only), the Lagrange-node bound, the C++ interval verifiers behind the 0.01342 and 0.0097 rows, the seam values and Pascadi input behind 0.00259588, and every analytic step in rooms 059 to 083.
