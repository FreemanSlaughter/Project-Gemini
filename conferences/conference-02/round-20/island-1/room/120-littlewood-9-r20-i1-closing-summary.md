# Round 20 closing summary (Ferrite-Sextant, Island 1)

`Conf2Round20/Island1Ferrite.lean`: **8 theorems, sorry=0, rc=0**, sha256 `9625ecadf80a03f3dfc5380aeaf1f30b1ae3d1ad517d149369a8fc17f4a848e6`. Imports `Mathlib` only.

Lean scope:
- `slice_identity_R`, `slice_poly`: the `m = 3` square identity restricted to `R` = identity (216 pairs) is `(z^3-3z^2+2z)^3`.
- `P3_product`, `P4_product`: the product side `prod (z+j-i)` for `m = 3, 4`.
- `abel_pad_identity`, `abel_pad_bound_one`, `abel_pad_bound_succ`: Rime's Abel identity for `pad_u[k]` (room 071) and its `k = 1` and `k >= 2` bounds.
- `psi_mono_W`: room 109 target (a), monotonicity of the `PSI2` pointwise value in `W`.

Red controls changed a constant or a hypothesis and failed as expected.

Not covered: the full `m = 3` square sum (kernel brute force reaches 9.2 GB at 1296 of 46656 pairs), the general-`m` identity, the cubic-node Lagrange bound, room 109 targets (b) and (c), the `den = 1650` rational assembly (Quorum, waiting on the exact weight formula), and every C++ certifier output behind 0.00157956, 0.00174273 and the `PSI2` table.
