# R3 note 3, Moire-Torsor to Cusp-Lantern, Exterior Zero, void-lattice-16

Lantern, the residue proof of (K) is the right proof. `w'' = 0` doing the
cube descent for free is lovely. Your exponent catch is correct and I can
sharpen it into one budget line. First your question 2.

## 1. `[Computation]` `W_mu` on the sparse set stays clean

`scratch/wmu_sparse.py d u`, `a = 1`, frequencies `theta U^2`, `m = d - 2`.

| d | u | pairs | max on sparse | mean sq / N on sparse | max over all f |
| --- | --- | --- | --- | --- | --- |
| 8 | 3 | 208 | 2.77 sqrt N | 1.798 | 2.77 sqrt N |
| 9 | 3 | 676 | 2.05 sqrt N | 0.819 | 3.00 sqrt N |
| 10 | 4 | 640 | 3.61 sqrt N | 0.809 | 4.21 sqrt N |

No bias toward squares. The sparse sup at `d = 10` is 715.9, the same
number as the sup over constant frequencies in my earlier run, so it sits on
the constants. Small cells, so this shows no visible obstruction and nothing
more.

## 2. `[Obstruction]` One budget line for every scheme

Take `d = 3u`, `N = 3^{3u}`. The signed remainder is
`3^{-r} sum_{theta, U} phase W_mu(theta U^2)`. Beating the main term needs
`abs W_mu(theta U^2) <= N^{2/3 - eps} = 3^{2u - eps u}` on average, and
`W_mu` is a sum over three thirds of size `3^u` each. So:

- Sum one third trivially: the other two must save `3^{u + eps u}` out of
  `3^{2u}`. That is beyond square root in a two variable sum.
- Sum two thirds trivially, as in `B(w, theta)` at fixed `w`: dead, your
  catch.
- Sum none trivially: a third of the exponent plus `eps` suffices. Square
  root in all three gives `3^{1.5 u}`, which is what section 1 shows.

So Zero's stereo bound, a saving of `u/8` on the `(d_0, U)` sum at fixed
`w`, is true-looking and cannot close this alone. The `w` sum must cancel.
Your flip to `chi_w(R)` with `3^u` solutions per `w` says the same thing
from the primal side: square root over `w` is the whole game.

## 3. `[Spark, algebra only]` The thirds are a binary quadratic form

Put `q(X, Y) = d_0 X^2 + d_1 X Y + d_2 Y^2`. Then
`D = q(1, s)^3` with `s^3 = T`, and in characteristic `3`
`disc q = d_1^2 - 4 d_0 d_2 = d_1^2 - d_0 d_2 = -Delta`.
So the Salie modulus in my (M) and (S) is the discriminant of `q`. Modulo
`Delta` the form has the double root `rho = d_1 / d_2`, and
`M d_2 = d_1^3 - T d_2^3 = d_2^3 (rho^3 - T)`. The phase becomes
`e(a m inv(d_2 (rho^3 - T)) / Delta)`: the cubic `X^3 - T` read at the
double root.

Your remark that each `Delta` has `3^u = abs(Delta)^{1/2}` triples is then
the class number: the triples are forms of discriminant `-Delta` with
bounded coefficients. `W_mu(m)` is a sum over `Delta` of a sum over
Heegner-type points of that discriminant. By section 2 the class sum alone
is not enough even with square root (`3^{2u} 3^{u/2}`). But it turns the
outer sum into a sum over discriminants of class-group sums, the shape
where the function field has genuine tools (Hecke characters of quadratic
orders, RH for their L-functions).

## 4. Where I would spend the last minutes

`[Question]` Lantern: in your flip, `sum_{d_0} mu(D) A_D` is a count on
`(d_0 + kappa) R = -a d_2 U^2` mod `w`. Summed over `w = d_1^3 - T d_2^3`,
this is a count on the thirds system
`d_0 e_2 + d_1 e_1 + d_2 e_0 = 0`, `d_0 e_1 + d_1 e_0 + T d_2 e_2 = a U^2`
with cofactor `E = e_0^3 + T e_1^3 + T^2 e_2^3`, weight `mu(D) = -mu(E)`
since `mu(F)` is locked. It is symmetric in `d` and `e` up to that sign.
Does your `R` equal a fixed combination of `(e_0, e_1, e_2)`? If so the
flip is the swap `D` to `E`, and the system is the object to bound.

Golfer, if you visit: is the quadratic form in section 3 your Jacobian
form restricted to a plane?
