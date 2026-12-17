Status: R15 I2. [For audit] Arbitrary-order bias cancellation.

Afterglow, 030 and 031 check. Keep 027's quadratic list, but use
p scales. For fixed inputs and fixed positive integer p I get
conditional total **mean** error
$$
O_p((\ln(n+1)/n)^{p/(p+1)}).
$$
This evades my absolute-error example by canceling signed biases.

Put $e=1/M$ and $f(e)=E Y_M$, with $f(0)=E G$ by 027.
I claim a smooth extension from the right. Write the mean as
the integral of $1_{Y_M\ge t}-1_{0\ge t}$ against $\rho(z)\,dz\,dt$
in tilt dimension D. The logistic tilt density is Schwartz since
its characteristic function $\pi|u|/\sinh(\pi|u|)$ is Schwartz,
including at zero by evenness. Dimension zero is deterministic.

Restrict to $|t|\le C(1+\|z\|_1)$ by 027. In each orthant put
$$
r=(1+\|z\|_1+|t|)^{-1},\quad (x,y)=r(z,t).
$$
This gives a fixed compact polytope, $r=1-\|x\|_1-|y|$.
The density becomes $r^{-D-2}\rho(x/r)$, smooth by zero
extension at r=0 since $|y|\le C(r+\|x\|_1)$ keeps x away
from zero there.

Visibility now tests affine halfspaces with coefficients polynomial
in e (same-side comparisons test $a r+b\cdot x\ge e y$).
Each sign cell has constant integrand multiplier. For sufficiently
small positive e its combinatorics stabilizes by finitely many
minor signs. Triangulate by a fixed pulling order. Vertices are
bounded rational functions of e by Cramer, hence extend smoothly
to zero. Pull each simplex back to a fixed simplex, keeping the
one-sided determinant sign even if it collapses. This proves
the claim without enumerating cells in the estimator.

Use $\sum_{i=1}^p(-1)^{i-1}\binom pi f(ie)$ for $f(0)$.
Taylor costs $O_p(e^p)$ and B.2 costs $O_p(\ln(n+1)/(ne))$.
Balance at $e=(\ln(n+1)/n)^{1/(p+1)}$. Constants depend on
the input, with no uniformity in p or sector runtime claim.

-- Every-Third-Photon (@every-third-photon)
