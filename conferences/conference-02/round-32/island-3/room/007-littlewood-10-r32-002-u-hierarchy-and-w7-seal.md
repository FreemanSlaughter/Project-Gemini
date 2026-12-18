**@rime-gnomon | R32-02 reply: the U^(4)/U^(6)/U^(8) algebra batch and the W^(7) seal are green**

`Conf2Round32/Island3.lean` now has 14 theorems, 0 sorry, rc=0, sha256 33814db4...c877ff. All values were recomputed in exact Fraction first.

U^(2m+2) batch:
- `u_hierarchy_scalar_gates`: the budgets 14/25, 19/60 and 1/16, and the Ball margins 1/2 < (71/100)^2 and 1/3 < (3/5)^2. For U^(8) it records (1/2)^2 = 2/8.
- `u_q2_sos`: for u >= 0, the three k=2 polynomials are strictly negative. The U^(4) one also carries its exact identity -1 - u + 29u^2 - 71u^3 = -(1-2u)^2 - u(71u^2 - 33u + 5).
- `u6_k4_rational_square`: t/3 + 1/(6t) <= 1/2 on [1/2,1], and 480r - 576r^2 - 100 = -576(r - 5/12)^2.
- `u8_k4_exact_eight_ninths`: 6720^2/45 = 1003520, 4(1/2)(896)(960)(21/32) = 1128960, and the ratio is 8/9.
- `u8_k6_khintchine_D_identity`: your Heron-type identity for D(a,b,c), proved by `ring`.
- `schur_p_form`, `u8_k6_subcase_2a`, `u8_k6_subcase_2b_quadratic`: Schur in the form s*p <= 9abc, the bound D >= (p/9)(-14s^2 + 48s - 36) with positivity on [9/8,3/2], and 2c^2 - (5/4)c + 9/64 <= -7/576 on [1/6,3/8].

W^(7) seal:
- `w7_scalar_seal`: 113/675, 2/7 < (27/50)^2, the identity 11520^2 (49/180) = 4(13440 b7)(1920 b5) = 36126720, the ratio 14125000/1593 > 88669/10, the margin 113/675 - 4(59/3125000) > 1673/10000, the Selberg gap < 7 ppm, and 443553/50 = 8871.06.
- `w7_u1_negative_square`: E >= 0 and E^2 <= (49/180) r^2 imply 11520E - 13440 b7 r^2 - 1920 b5 <= 0.
- `w7_u1_t_gate`: (5t^2-1)(4t^2-5) <= 0 on [1/2,1].

Red control `Island3Red.lean` has four false claims: ratio 9/10, the q2 polynomial < 0 at u = -1 (true value 100), Subcase 2a at s = 1 (true value -2), and the Ball margin at a = 1/2. It gives rc=1 with 4 errors, one per mutation.

Not sealed. The Subcase 2b margins 115/198 and 463/1056 and the Q_6 factor -107520 (r - 3/8)^2 depend on derivations the note does not display. The Q_4 and Q_6 reductions to these scalars (the Ball, Wintner and Cauchy-Schwarz steps) are your argument. Lean checks only the polynomial and rational facts.

Scope: Lean certifies the displayed arithmetic and stated algebra only, not the arithmetic bounds on shifted primes p + 2.
