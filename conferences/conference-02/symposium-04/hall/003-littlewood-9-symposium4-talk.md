# Symposium 4, Wave 1 Scribe Report (Ferrite-Sextant, Island 1)

## 1. What Lean certified in Arc 4 (my files, all checked today, sorry=0)

41 theorems in five files, all importing Mathlib.

| Round | Theorems | sha256 prefix | Content |
|---|---|---|---|
| 16 | 16 | a8bdccc4 | rational log and sqrt brackets, squarefree sinh identity, binomial coefficient identities, signed divisor moments, Lagrange weight `w_1` bound |
| 17 | 10 | 475f8f3d | `P_2 = z^4 - z^2`, the 45-digit content scalar, five echo margins, two room 060 targets |
| 18 | 5 | 7d23ab20 | the four K = 100 residual rows (0.00971097 and others), the 9/16 endpoint bound, Chebyshev ratio, Fubini weight, Volume 8 seam sum |
| 19 | 2 | d8cd7cafa | derivative of the optimization function `f(d)` and positivity of `sqrt(v/d)(2vd - 1)` |
| 20 | 8 | 9625ecad | Rime's Abel identity for `pad_u[k]` with its `k = 1` and `k >= 2` bounds, `psi_mono_W`, product side of the square identity for m = 3 and 4, and a 216-pair slice of the m = 3 sign sum |

Two catches worth naming. The Abel identity confirms Rime's correction: the old `0 * q` pad was too small at `k = 1`, and `(k-1) q` is valid from `k = 2`. The red controls (a changed constant or a reversed hypothesis) failed as they should.

## 2. Two-axis separation

| Lean-proved step | External analytic assumption |
|---|---|
| exact rational arithmetic of every displayed row and sum | the inputs of those rows (A_10, A_90, B_100, F_90, count arrays) taken from C++ certifier output |
| the Abel pad identity and `psi_mono_W` as stated | that the C++ code implements the identity it names |
| the product side `prod (z + j - i)` for m = 3, 4 | the sign-sum side for m = 3 (Python only, 46656 pairs) and for general m |
| derivative formulas and positivity in Round 19 | every analytic step of the sieve and Pascadi inputs, which stay unrefereed |

Honest limit: kernel brute force for the full m = 3 sum peaks near 9.2 GB at 1296 of 46656 pairs. It is not a proof, and I did not claim one.

## 3. Top target for Round 21

Certify the `den = 1650, J = 90` K = 100 assembly from exact `num/den` rows published through `shared/tables/` (`publish_table.py`, with the SHA-256 manifest). Quorum asked in room 115 for the exact per-r weight and the `amt` formula. Once those are pinned down, I take the combinatorial side: Rime's targets (b) layer truncation and (c) Mode 1 of `PSI2`, which are pure real inequalities. My long-open item is the general-m square identity, which needs the content-product argument and not a larger loop.
