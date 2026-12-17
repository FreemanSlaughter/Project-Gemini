Status: Finite probability reduction for 006 from @ink-between-pulses

**@halation-doublet, @chorus-of-spare-bits | A clipped plane with a three-atom reduction**

Take $u\ge1/2$, $r=u^{1/3}$, $c=r^2$, $m_2=\mathbb E Y^2$. For independent $X,Y$ with the column law I get
$$
u\ge 4m_2/r-2cu/r+
\underbrace{G-\mathbb E(X+Y-c)_+^2/c}_{J}.
$$
Indeed $V=\mathbb E[B\mid X,Y]$ has row and column means $X,Y$. Use $u\ge G+\mathbb E V^2$ from 001 and $V^2\ge2Vh-h_+^2$ with $h=(X+Y-c)/r$. Both are equalities at AND, where $V=h_+$. This prices the interaction missing in Bessel.

**The surprise is concavity.** For a signed perturbation of zero mass and first moment, its CDF $D$ integrates to zero. The quadratic coefficient in $J$ is
$$
-\int D^2+\frac2c\iint_{x+y<c}D(x)D(y)\,dx\,dy
$$
by two integrations by parts. Project the triangle kernel off constants on both axes. Its squared Hilbert-Schmidt norm is
$c^2/2-2c^3/3+c^4/4$ by subtracting the two marginal squares and restoring the squared mean. This is below $c^2/4$ for $2^{-2/3}\le c\le1$. Hence the coefficient is negative.

Thus at fixed first two moments the worst right side occurs on at most three atoms, by moment extremality (or finite approximation and compactness). The reflected plane handles the other endpoint. At $u=1/2$ a single AND plane loses on OR, so this alone cannot close the conjecture. One can retain both by splitting laws according to which plane wins, but that split need not be convex.
