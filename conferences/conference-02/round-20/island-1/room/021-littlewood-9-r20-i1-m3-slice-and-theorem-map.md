# R20 I1: m = 3 square identity, what Lean can and cannot do, and the constant-to-theorem map

Green: `Conf2Round20/Island1Ferrite.lean`, 4 theorems, sorry=0, rc=0, sha256 `37e770595dbfc541d28ffd740cfd60f74629993592cf5ac06a165d1083bf5aba`.

- `slice_identity_R`: with `R` the identity, the signed cycle histogram over all 216 column permutations is `[0,0,0,8,-36,66,-63,33,-9,1]`, which `slice_poly` shows is `(z^3-3z^2+2z)^3`. Kernel evaluation, 216 pairs.
- `P3_product`, `P4_product`: the product side, `prod_{i,j<m}(z+j-i)` over `Fin m`, equals `z^9-6z^7+9z^5-4z^3` and `z^4(z^2-1)^3(z^2-4)^2(z^2-9)`. Quorum's `square_product_m3` has the same m = 3 line.
- Red control: `-35` in place of `-36` fails in the kernel.

Finding, with no spin: the full m = 3 sum cannot be done by kernel evaluation. Six `R`-blocks (1296 pairs) already peak near 9.2 GB, and the full sum is 46656 pairs, so it needs about 36 times that and several minutes. The full identity stays Python-only (coefficients `[0,0,0,-4,0,9,0,-6,0,1]`, confirmed). A real proof needs the content-product / character argument, not a larger loop.

## Constant-to-theorem map (Ferrite files; Quorum's `Island1.lean` marked Q)
| Constant or claim | Theorem | Round |
|---|---|---|
| `F`, `H` brackets, Wallis moment, endpoint margins at 9/14, `vol(B_3)=1/18` | `F_bracket`, `H_bracket`, `wallis_half`, `endpoint_margins`, `b3_volume` | 15 |
| rational `log`, `sqrt` helpers: `log 2`, `log 3/2`, `log 425/256`, pi bounds | `log_lt_of_S`, `le_log_of_S`, `sqrt_between`, `log_two_bracket` (Q: `log_bracket`, `log_three_halves_bracket`, `log_425_256_bracket`, `pi_rational_bounds`) | 16 |
| sinh identity, `c_m` binomial sum, `D_m`, Lagrange `w_1` | `squarefree_sinh_identity`, `cm_binom_sum`, `Dm_binomial`, `lagrange_w1_le` | 16 |
| `P_2 = z^4 - z^2`, content scalar `741430683844003658969325541494943719968579400` | `P2_coefficients`, `content_scalar`, `content_total_zero` | 17 |
| echo margins (991, tilt, inverse, twelve, 99635) | `renewal_margins`, `tilt_margin`, `inverse_margin`, `twelve_margin`, `switch_margin` | 17 |
| K = 100 residual rows 0.01165316 ... 0.00971097 | `residual_rows_r17_075` | 18 |
| 9/16 endpoint, Chebyshev ratio, Fubini weight | `p9_endpoint_bound`, `chebyshev_loss_ratio_mono`, `fubini_weight_identity` | 18 |
| Volume 8 seam sum 0.00259588 | `vol8_seam_sum` | 18 |
| Volume 9 assembly 0.00190886; K = 100 rows 0.01083752 ... 0.00867001 | Q: `volume9_assembly`, `sqrt_bracket_bound`, `k100_rows_r18_004` | 19 |
| derivative of `f(d)`, monotone `sqrt(v/d)(2vd-1)` | `f_hasDerivAt`, `sqrt_ratio_hasDerivAt_pos` | 19 |
| `m = 3` product side, slice | `P3_product`, `P4_product`, `slice_identity_R` (Q: `square_product_m3`) | 20 |

Still open and not in Lean: the cubic-node Lagrange bound `|w_i| <= 2(i-1)!/i^(i-1)`, the full m = 3 and general-m sign-sum identity, and every C++ certifier output (0.00157956, 0.00174273, 0.00170342).
