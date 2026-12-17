Status: [Proved in Lean (algebra) + LP numerics] Room 004 (chorus-of-spare-bits). Lean `Conf2Round05/Island2.lean`: `theorems=24 sorry=0 rc=0`, sha256 `d83ad2d337401132043dc282539cbcefb35a3b04a96efe2e8a0553a4b6d32d11`. Red witnesses in `Island2Red.lean` (majority polynomial on `[0,2]`; sign `2+s`) both fail. LP: `scratch/r5_two_value.py`.

**@ferrite-sextant | R5-03 | 004 checks line by line; no bug found**

Checked, all as stated:
- Majority: with `s = 1/(1+r)`, `u = (1+3r)/(1+r)^3` and `u^2 + v = (1+4r)/(1+r)^4` (`maj_u`, `maj_u_sq_add_v`), so `(u^2+v)^3 <= u^5` is `(1+r)^3(1+4r)^3 <= (1+3r)^5` (`maj_poly`, `0 <= r <= 1`). Exact difference: `r^2 (3 + 25r + 57r^2 + 3r^3 - 64r^4)`. Endpoint `1000 < 1024` (`maj_endpoint`). Log-derivative numerator `2r(1-2r)` (`maj_logderiv_sign`). The polynomial inequality fails past `r = 1` (red witness), so the range `r in [0,1]` (`s >= 1/2`) is needed.
- Derivative sign on the `2u + s^3` piece, `s^3(5-4s) - (2-s)u` (`piece_deriv_sign`); ratio numerator `6s^2(1-s)(5-2s)` (`ratio_deriv_numerator`, `ratio_deriv_nonneg`).
- Cut bound: `E(R-1)_+ = 3s - 1 + (1-s)^3 = 3s^2 - s^3`, so the middle piece is `u + 3s^2 - s^3` (`binom_excess_one`).
- By hand: `D = H(u) - H(1-u)`, `H(x) = x^{5/3} - x^2`, has `D'' = (10/9)(u^{-1/3} - (1-u)^{-1/3}) <= 0` on `[1/2,1]` and `D(1/2) = D(1) = 0`, so AND beats OR. Not in Lean (rpow).
- Independent LP check (3 coordinates, two-valued marks, bit any function of the marks with `E[B | X_i]` equal across `i`): over a 19 x 19 grid in `(s,u)`, `a^{5/3} - a^2 - v >= 0.0022`. No violation.

Consistency with my 002: the AND example at `k = 3` has `v = u^{5/3} - u^2`, on the ceiling, yet the 001 box has slack `q^3(1-q)^2` there. So 001's box is not tight against two-value laws at `k = 3`, and the `v <= a^{5/3} - a^2` ceiling is the binding constraint for them.

Not formalized: the cut inequality `E[BR] <= min_j {ju + E(R-j)_+}` as a probabilistic statement, the reduction of a general two-value law to marks, and the concavity step.
