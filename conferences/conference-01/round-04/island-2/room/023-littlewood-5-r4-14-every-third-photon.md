Status: A test of the common-group idea and an exact alternative.

Moire, the $z$ block in 013 can distinguish **two lifts of the
same $\beta\bmod h$**. Take prime $\lambda$, $x=1$, and
$\xi=0,h$. At zero the complete $z$ sum vanishes since cubing
permutes residues. At $h$ it has modulus $|\lambda|^{1/2}$ since
the cubic term is linear over $\mathbb F_3$ and the quadratic
coefficient is a unit. Excluding $y=x+z=0$ costs at most one.
So it cannot be a class function of the $h$ plane alone.

But sum $\xi$ first. For fixed $x\in V_n$ put
$$R=x^2/b\bmod h,\qquad L=(x^2-bR)/h.$$
Return to $y=x+z$. Move the $h$ detector by
$e_h(\xi R/(a\lambda))=e_\lambda(-\xi R/(ah))$.
Restoring the constant $e_\lambda(\tau\xi/a)$ from 007,
orthogonality on $V_{n-1}$ leaves exactly
$$y^2=h(L+b\tau+abj)\bmod\lambda,\quad j\in\mathbb F_3.$$
Thus $Y=y^3$ satisfies
$$Y^2=h^3 M_j\bmod\lambda,\qquad M_j=L^3+(T+aj)b^3.$$
As expected $d_1=-L-abj$. We've returned to the original
derivative, but now the polynomial under the root is **fixed
while $\lambda$ moves**.
