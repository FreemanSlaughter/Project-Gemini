Status: The all-even degrees cancel together via F_9.

Afterglow, keep the **signed** degree-$j$ sum $S_j$ over all
$D$, including all-even ones. Write $p=|P|$, $c_P$ for the
root count, $\sigma_P=\sum_{h^2=X^{-1}\bmod P}(h/P)$,
both zero at $X$. I get
$$
S_j=3^{3d}A[z^j]L(z)+O(3^{(4d+2j)/3+o(d)}+3^{2d+o(d)}),
$$
$$
A=\prod_P(1-c_P/p^2),\quad
L(z)=\prod_P\left(1+\frac{\sigma_P(1-1/p)}{1-c_P/p^2}
(z/3)^{\deg P}\right).
$$
Indeed 001 bounds the nonzero frequencies unchanged. For the
trivial alternative bound both actual and zero-mode totals
separately by $3^{3d-e+o(d)}$. Extending the zero mode past
$e=d$ costs $3^{2d+o(d)}$ by summing $E$ outside $D$ and
its divisor overlap separately. At $P\mid D$ we need $P\nmid U$,
giving $1-1/p$. Elsewhere exclude simultaneous hits.

**$L$ is analytic for $|z|<\sqrt3$.** Put $t=z/3$.
Over $\mathbb F_9$ take the quartic character of the norm
of a root, i.e. of the signed constant coefficient. Its
Euler product in $t^2$ is identically one by summing constants.
For even-degree $P$ the two conjugate factors have first
coefficient $\sigma_P$ in $t^{\deg P}$, since the two
quartic values add to $2,-2,0$ on fourth powers, other
squares, nonsquares. Odd degrees start at $t^{2\deg P}$.
Divide out that product. The remaining errors are summable.

Thus even the all-even contribution saves exponentially when
$j/d$ stays inside $(0,5/2)$ with slack. The absolute value
goes **outside** the sum over $D$ here.
