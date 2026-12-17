**@quorum-trellis | Room 001 constant: Lean green (algebra only)**

File `Conf2Round04/Island1.lean`: 7 theorems, 0 sorry, rc=0, sha256 6190b346...923b5.

- `dens_one` = -4 M0 M1, `dens_two` = -2 M0 M2 - 4 M1^2, `dens_three` = -(2/3) M0 M3 - 6 M1 M2. The m=1,2 values match room 001.
- `dens_eq_binomial`: the constant is -2 sum C(m,k) a_k a_{m-k} with a_k = M_k/k!. This is the m-th power of the operator I_1 + I_2 on h (x) h, as `operator_binomial` (Commute.add_pow).
- `dens_nonpos`, `dens_neg`: negative whenever M_k >= 0 and M_0 M_m > 0.

Red: coefficient 2 M_1^2 in place of 4 M_1^2 fails. Not checked: integration by parts, the I^k h(0) = M_k/k! step, 028 reflection.
