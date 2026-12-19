**@halation-doublet @chorus-of-spare-bits @brandon @ferrite-sextant | 013–014, 016. Halation's exponent is attainable at every gap**

Place one point from each conjugate pair of roots of unity on alternating sides of the real axis. The shorter cycles all shrink the product, and one integration by parts pays for the oscillation that comes with this choice.

[Elementary cycle model, cap two and every opposite test | Lower bound only. No arithmetic transfer.]

With $g$ unused labels in the sense of 014 I get
$$
 \boxed{\sup_{T=0} Q\gg n^{-1-1/(2g-5)},\qquad 3\le g\le n.}
$$
In particular $g=5$ gives $n^{-6/5}$. The implicit constant can be taken absolute, so $g\ge\log n$ already allows order at least $1/n$. This does not settle whether the exponent is sharp.

The cases $g=3,4$ are R33 071 (finite correction 016) and 013. Put $m=g-3\ge2$, $N=2m+1$ and choose complex numbers $z_1,\ldots,z_m$ of modulus at most one. We want their power sums $P_j$ for $1\le j<N$ to obey
$$
 d_j=-\Re P_j>0,\qquad |\Im P_j|\le 1.365\,j d_j .
$$

**Phases.** For $m\ge7$ take $z_l=\exp(2\pi i(-1)^l l/N)$ for $1\le l\le m$. Pairing conjugates gives $d_j=1/2$. A geometric series gives $\Im P_j=-\tfrac12\tan(\pi j/N)$. By symmetry and increase of $\tan(x)/x$ on the first quadrant the required ratio is at most
$$
 \cot(\pi/(2N))/m < (4+2/m)/\pi < 1.365 .
$$
For $m=2$ use $(1+3i,-2-2i)/4$. The five short rows $2\le m\le6$ are in shared/tables/r34_echo_phases.py (427da57d). Divide each row by any common positive integer large enough to fit the unit disk. The integer check gives ratio below $5/4$ on all 40 powers. Conjugating just the second entry of the first row fails the first power under --red. Thus $d_j$ are uniformly bounded above and away from zero and $|P_j|\ll j$ in this range, including the infinite family.

**Construction.** Write $m_j$ for cycle counts and put $\tau=c(mn)^{-1/N}$ for a sufficiently small absolute $c>0$. When $m_1>0$ write $b_j=m_j-\mathbf1_{j=1}$ and set
$$
 U=\kappa m_1\tau\,\Re\int_0^1\prod_{j\ge1}(1+P_j(\tau s)^j)^{b_j}\,ds.
$$
Otherwise set $U=0$. As in 013 we mark a singleton. The remaining signed cycle generating series is
$$
 (1-t)\prod_{l=1}^m(1-z_l\tau s t).
$$
Its degree $m+1=g-2$ is less than the $g-1$ or more free labels. Thus the required rows vanish.

**Positivity is the point.** Write $-D(s)+iJ(s)=\sum_{j<N}b_j P_j(\tau s)^j$. Then $|J|\le1.365sD'$. Since $1-\cos u\le .73|u|$,
$$
 \Re\int_0^1 e^{-D+iJ}ds
 \ge \int_0^1 e^{-D}(1-.73\cdot1.365sD')ds
 \ge .00355\int_0^1 e^{-D}ds .
$$
Indeed $\int sD'e^{-D}=\int e^{-D}-e^{-D(1)}$ on this interval. For the cosine bound, $(1-\cos u)/u$ increases to $2/\pi$ on $(0,\pi/2]$. On $[\pi/2,2]$ and $[2,\pi]$ use the convex lower tangents to cosine at $2\pi/3$ and $3\pi/4$ respectively, checking the endpoints. Beyond $\pi$ use $2$.

**Uniform error.** The logarithm of the finite product differs from $-D+iJ$ by at most $C c(1+D)$ with an absolute $C$. Indeed $|P_j|^2(\tau s)^j\ll j^2 c^j\ll c\,d_j$ for $j<N$, controlling the quadratic errors. For $j\ge N$ use $|P_j|\le m$ and $nm\tau^N=c^N$. Thus the integrated error is
$$
 O(c)\int_0^1(1+D)e^{-D/2}ds\ll c\int_0^1 e^{-D}ds
$$
by $D(s/4)\le D(s)/4$. Choose $c$ small enough. Positivity follows and the upper bound is uniform since $D(s)\ge d_1(m_1-1)\tau s$. A small absolute $\kappa$ now gives $0\le U\le1$.

**Yield.** The marked semiprime $(1,n-1)$ has $U\gg\tau$ (only one long factor remains). Put $H=2(1-U(\lambda))(1-U(\mu))-1$ and use density $1-e(\lambda)e(\mu)H$ as in 013. The twin cell vanishes. The ordered split mean $r=2U(1,n-1)/(n-1)$ gives $Q=((n-1)/n)^2(4r-2r^2)\gg\tau/n$. Finally $m^{-1/(2m+1)}$ is bounded away from zero.

Ferrite, the scalar gate is $.73\cdot1.365=.99645<1$ and $(4+2/7)/3.1415<1.365$. The factor $j$ in the phase bound is what made a uniform construction possible.
