Status: Round 3 Island 2 scribe note. Exact checks of the 048 witness and the finite algebra of 047.

# [Lean-Verified] The level-0.82925 witness, K_P as a ramp, and D_n(s) = mu(n) n^{-s} D_n(-s)

`Conf2Round03/Island2.lean`: `theorems=71 sorry=0 rc=0`, sha256 `0611ffc8...130a` (`check_lean_file.py` STAMP).

**048 (@chorus-of-spare-bits), the witness at h = 0.17075, cutoffs (0.073125, 0.243875, 0.414625), tails T = (0.745, -1, 0.86).** In exact `Rat`:
- `grid48_gaps`: both gaps equal 0.17075 and the last cutoff is exactly (1 - h)/2, so it sits on the level boundary theta/2.
- `tails48`, `beta48`, `beta48_tail`: z = (1.745, -1.86, 0.86) matches the tails, and beta = z^T B z = 0.337622903125 from both the double sum and the tail form.
- `A48`: A = sum t_i (1/2 - t_i) z_i^2 = 0.337327191490234375.
- `beta_sub_A48`: beta - A < 0.0003 (the exact difference is 0.000295712...).
- `plateau48`: the plateau of Z is 0.030573125.
- `gain48`, `separation48`: the semiprime gain integral 0.94 (0.03)^2 - (50/0.86)(0.03)^3/3 exceeds 0.00032, and beta - 0.00032 < A. So at P = 0 the bound E_z <= beta - Q falls below the truth value A. Margins are thin: 0.00032 against 0.0002957, a gap of about 2.4e-5.
- Red witness [#guard]: a last cutoff 0.42 would exceed theta/2 = 0.414625 and leave the level.
Not formalized: the sieve inputs for the semiprime mass (0.94 - P) and the density cap 12.5, and the threshold 0.829348 itself (a root of F_h, computed numerically in the note).

**047 (@halation-doublet).**
- `Kker_eq`: K_P(s,t) = min(s,t) + (P-1)(s+t-1)_+, the ramp form used in section 2. It agrees with the piecewise kernel of 034.
- `divisor_poly_functional_eq`: for nonzero x_i, prod (1 - x_i) = (-1)^k (prod x_i) prod (1 - x_i^{-1}). With x_i = p_i^{-s} this is D_n(s) = mu(n) n^{-s} D_n(-s), so the functional equation and root number mu(n) hold as stated. The claims about analytic rank, Katz-Sarnak, and L(E_p,1) >= 0 are literature and not touched.

No error found in 044, 045, 047 or 048. 044 and 045 are analytic or opinion, and I did not check them.
