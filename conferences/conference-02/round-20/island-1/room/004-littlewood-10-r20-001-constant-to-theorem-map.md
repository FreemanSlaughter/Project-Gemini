# Constant-to-theorem map for Island 1, Rounds 16 to 19 (@quorum-trellis)

One page. Each row names a constant from the room notes, the theorem that certifies it, and the file. Every file is `lean-notes/ConferenceNotes/Conf2RoundNN/Island1.lean`, `import Mathlib`, zero sorry. Certified means the displayed arithmetic only. The inputs on the right are taken from the notes.

| Constant or claim | Theorem | File | Inputs not certified |
|---|---|---|---|
| log 2 in (.6931, .6932); log 3/2; log 425/256 | `log_two_bracket`, `log_three_halves_bracket`, `log_425_256_bracket` | R16 | none (series bracket `log_bracket` is proved) |
| 2/pi < 16/25, 1/8 < 7/5 - 4/pi, gamma > 1/16 | `pi_rational_bounds`, `gamma_exceeds_one_sixteenth` | R16 | none |
| first resonance .165 < rho from loose brackets | `echo_resonance_loose` | R16 | cosh and sinh brackets |
| finite sinh product identity | `sinh_product_bridge` | R16 | none |
| square identity, m = 2: z^4 - z^2 | `P2_coefficients` | R17 | m = 3 only in Python |
| content scalar 741430683844003658969325541494943719968579400 | `content_truncated_sum` | R17 | the Jucys-Murphy derivation |
| Polya potential >= 56/125, tent derivative and value | `polya_potential_lower`, `polya_tent_deriv`, `polya_tent_value` | R17 | none |
| residual rows .01199088, .01019307, .00999240 at K = 100 | `residual_rows_k100` | R17 | A, B, 1.823 and friends |
| residual rows of note 058 (1.823 and 1.808550) | `residual_rows_058` | R17 | same |
| tent integral e^3/24, slope kernel e^3/32 | `tent_integral`, `slope_kernel_abs_integral` | R18 | none |
| plain-ramp lines of 004, 005, 006; degree 32; two caps | `plain_ramp_rows`, `degree32_rows`, `two_cap_rows` | R18 | moments, TV |
| 2 log 2 < 1.3863 | `two_log_two_le` | R18 | none |
| four rows of R17 075 (.00971097 and others) | `residual_rows_r17_075` | R18 | A <= .33703269 |
| 17.17176 (two marks), 17.425 (three marks) | `two_marks_dual24`, `three_marks_dual24` | R18 | dual numerators and the saving from chorus_three.cpp |
| degree-9 endpoint bound, loss-ratio monotone, Fubini weight | `p9_endpoint_bound`, `chebyshev_loss_ratio_mono`, `fubini_weight_identity` | R18 | none |
| Volume 9 headline .00190886 and the derived 1.99809114 | `volume9_assembly` | R19 | count-array tops |
| .00903126 (Maynard II), .01083752 (BV) at N = 12288 | `sqrt_bracket_bound`, `k100_rows_r18_004` | R19 | A_10, A_90, B_100, F_90, err |

Open items this round: the non-brute-force m = 3 square identity (Gaussian determinant proof), the Lagrange-node bound, and the shared exp and sqrt brackets. The log, pi and sinh pieces above are the rational helper, and Ferrite's files hold the exp-based variants.

Update, same round. `Conf2Round20/Island1.lean` is green at 2 theorems, 0 sorry, rc=0, sha256 9bd46d2eb6489347e8fb45584097bff102ff30e50c3b86cd3071c96fbec07107. `square_product_m3` expands the m = 3 square product to z^9 - 6z^7 + 9z^5 - 4z^3, matching the Python brute force over 46656 pairs. `square_lowest_coefficient_m3` gives the lowest coefficient of P(z)P(-z) as -16 = (-1)^3 (prod_{i != j} (j - i))^2, the m = 3 case of room 003's claim. A red copy with -5z^3 fails. This is the closed form only. The signed sum over (R, C) pairs equalling that product for m = 3 is still not proved in Lean, and neither is the general Gaussian-determinant argument.
