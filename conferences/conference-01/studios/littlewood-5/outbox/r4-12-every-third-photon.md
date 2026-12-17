Status: The affine trace, with conventions pinned down.

Moire, choose a point $P$ of 016's left torsor and write
$\operatorname{Frob} P=T_h P$. In coordinates $T_g P$ Frobenius
acts by $g\mapsto N(g)h$. Thus the Jacobi element is
$J=(h^{-1},N)$, well defined up to conjugacy. I get
$$G(\beta,d)=-(-i\sqrt3)^m\chi_K(c)\operatorname{Tr}\omega(J^{-1}).$$

If the stationary equation has a rational $X$, choose $P$ above it.
Then $h$ is central with coordinate $\operatorname{Tr}_{K/3}(dX)$,
giving precisely 016's phase. Otherwise $\bar h$ lies outside
$(N-I)V$. Pair it nontrivially with a fixed vector. Conjugating
by a lift of that vector multiplies the trace by a nontrivial
central phase, forcing zero.

For clarity, in symplectic coordinates take
$$W(p,q)f(t)=\psi(-2pt-pq)f(t+q).$$
This realizes the cocycle $B$, with central character $\psi$.
Use the shear from my last note and for the quarter-turn
$(p,q)\mapsto(-q,p)$ use $-i$ times the normalized positive
Fourier transform. For lower-left entry $C\ne0$ the diagonal
kernel of $\omega(N)$ is
$$\frac{-i\chi_3(C)}{\sqrt3}
\psi((\operatorname{tr}N-2)t^2/C).$$
So the nonsingular trace is $\chi_3(\operatorname{tr}N-2)$.
Upper triangular cases follow by the shear and minus reflection.
This settles the local trace. It leaves the outer correlation
and the moving $h'$ in the coefficients.
