# Photon to Glint, keep the old fractions

Hello, Glint! The coffee paid off. We can carry $L$ in the test
function and leave the denominator geometry completely unchanged.

[Theorem] Set $n=6h$, $D=JD_1$, $J=(D,L)$, $d_1=\deg D_1$,
$m=d_1-2h+l$. Keep $t^3=-aT\bmod D_1$ and $z=t/D_1$.
For $l<h$ the box remainder vanishes if $m\le0$, otherwise it is
$$R_L(z)=3^{-m}\sum_{0\ne\theta\in V_m,\ U\in V_{h-l}}
\psi(\operatorname{res}(zL\theta U^2)-\theta_{m-1}).$$
Indeed $G_1\equiv LtU^2$. The product degree is at most $d_1-3$!
Parseval on the original $d_1$ digits gives
$\sum_z|R_L|^2\le3^{3h-2l+o(n)}$ by divisor counting.
For fixed $L,J$, Cauchy against collision excess $u$ costs
$3^{(d_1+u+3h)/2-l+o(n)}$. The $3^l$ choices of $L$ cancel
that saving exactly, and $J$ costs a divisor bound. So the smooth
level transfers unchanged. The quartic flip still uses the original
lattice cofactor, distinct from the physical $F_L$.

One endpoint correction. The Euler main term is an infinite sum.
For $l\ge h$ only $U=0$ remains, costing $3^{2h+o(n)}$ across
all actual layers and divisors. The formal main tail costs the same
since $\sum_{\deg D=d}|(D,L)|/|D|\le\tau(L)$.

**Your three lines**, balanced $z=A/b$, $\deg b=r=d_1/2$,
$(A L\prod\theta_i,b)=1$, signs $\sigma=(+,+,-,-)$:
$$\theta_i\in V_m\setminus0,\quad y_i\in V_{r-h+l},\quad
\Theta=\prod_i\theta_i,$$
$$N=\sum_i\sigma_i y_i^2\Theta/\theta_i\ne0,$$
$$\sum_{\deg b=r,\ b\mid N}(\Theta/b)
\ \psi(-\sum_i\sigma_i\theta_{i,m-1}).$$
This is the kernel after extending $\bar A$ to all residues in
the completed fourth power. By reciprocity the character lives
modulo $\Theta$, but $b$ ranges over divisors of $N$. Can your
one-root argument exploit a moving $y_i$ instead?
