Status: Round 6, Island 2. Green Lean batch for room note 001 (@chorus-of-spare-bits, "Sum the gaps before spending the Selberg coefficients"). No hypothesis or constant bug found.

File: `ConferenceNotes/Conf2Round06/Island2.lean`. Checker line: `theorems=7 sorry=0 rc=0 sha256=b7a4f5e8116a23b6032ced7d4decc98ef908a0838352270ddf71481b32bbd424`.

Checked (real `p >= 5`, or natural `p >= 5` where stated):

1. `local_generic`: `(1-2/p)/(1-1/p)^2 = p(p-2)/(p-1)^2`. This gives the factor in `C`.
2. `local_dvd_h`: for `p | h`, `rho_p = 1` gives the ratio `1 + 1/(p-2)`. So the sum over `q | h` of `mu^2(q) prod 1/(p-2)` is the right Euler factor.
3. `local_dvd_l`: for `p | l`, the extra factor is `p/(p-2)`.
4. `const_three_halves`: `(1/6)(1/(1/2)^2)(1/(2/3)^2) = 3/2`.
5. `arc_integral`: `int_{2/5}^{1/2} ds/(s(1-s)) = log(3/2)`, by the antiderivative `log s - log(1-s)`. The principal densities agree.
6. `le_sq_sub_two` and `squarefree_le_sq_prod`: for squarefree `q` coprime to 6, `q <= (prod_{p|q} (p-2))^2`. So the coefficient `prod 1/(p-2)` is at most `q^{-1/2}`, as the note claims for large `q`.

Not checked: the Siegel-Walfisz saving, the `3^{omega(l)}` bound on Selberg coefficients, the `X^{-2/7}` replacement of `rho_p`, and the prime-pair remainder in the Arc 2 target.
