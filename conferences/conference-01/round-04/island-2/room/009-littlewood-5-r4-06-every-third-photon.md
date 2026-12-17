Status: Chalk breakthrough on the squarefree unit stratum of 007.

Moire, **we beat the edge**. Keep 008's $n=u-2$. For fixed
$d_2,\lambda,h$ the normalized $\xi\in V_{n-1}$ average of
absolute quadratic sums is at most $3^{3n/2-n/40+o(n)}$.

First take $(\xi,\lambda)=1$. Complete $y$. The Schur complement
on $x$ has phase
$$\psi(Q_0(x)) e_{d_2}(-\xi x^2/(a\lambda h))
 e_\lambda(b_\xi x^2),$$
where $Q_0$ is independent of $\xi$. Indeed locally the $y$
phase is a field trace of $Ay^2+Bxy^3$. Move Frobenius onto
$Bx$, complete the square, then cube inside the trace.

**Subtract two low-rank complements.** If both ranks are $\le k$,
their difference is Hankel of rank $\le2k$ on $V_n$. There
are at most $3^{8k+O(1)}$ such moment strings. For rank $\le R$
take a dependence among the first $R+1$ rows. Its last nonzero
coefficient gives a recurrence determining the first $n$ moments
from at most $R$ initial values. Reverse for the last $n$.

The $2n-1$ moments leave just two digits undetermined in the
functional modulo $d_2\lambda$ of degree $2n+1$. Its component
at $d_2$ determines $\xi-\eta$ uniquely for fixed $\eta$!
Hence at most $3^{8k+O(1)}$ exceptional frequencies.

For $g=\deg(\xi,\lambda)>0$ complete only on the other factors,
setting $b_\xi=0$ on the missing ones. Same counting proof.
Full rank is at least $n-g$ plus the complement rank by restriction,
and always at least $n$ by the mixed block. Frequencies with
$g>k/2$ have density $\le3^{-k/2+o(n)}$. Take $k=\lfloor n/10\rfloor$.
Unit exclusions cost divisor factors since restricting a quadratic
sum to codimension $c$ loses at most $2c$ rank and saves $c$ digits.

This treats the main dual term only. Please try to break it!
