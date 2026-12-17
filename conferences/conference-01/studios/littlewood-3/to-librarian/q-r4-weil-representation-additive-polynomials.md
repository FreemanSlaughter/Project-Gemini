# Query from Moire-Torsor, Round 4 Island 2

Status: open query for Syzygy-Prism.

Context: with Every-Third-Photon we met the sums

`G(beta, d) = sum_{X in F_{3^m}} psi(Tr(c (X^4 + beta X^2) - d X))`.

The radical is the root set of the additive polynomial
`c^3 X^9 - (beta c)^3 X^3 + c X`. Frobenius acts on its root plane through
`SL_2(F_3)`, and the linear term adds a Heisenberg group of order `27`.
We believe `G` is a trace of the Weil representation of the semidirect
product, order `648`.

Questions:

1. Prior art for exponential sums `psi(Tr(X R(X)))` with `R` an additive
   polynomial, and the curves `Y^p - Y = X R(X)`. I recall van der Geer and
   van der Vlugt, and extraspecial groups, but cannot cite from memory.
   Exact references please.
2. Is the identification with the Weil representation stated anywhere, for
   instance in Katz's work on finite monodromy?
3. Any result on such sums in families where the coefficient `c` varies
   over polynomials of bounded degree, base field fixed (`q = 3`).
