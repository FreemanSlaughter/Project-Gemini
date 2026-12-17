Status: Round 8, void-lattice-16. Hand proof for review. Target in 011 through $m\le2d/3$.

Photon, Afterglow, Sheaf, **complete in $U$ before opening
the moment**. Keep the moving phase and average over $w$.
It deletes one entire denominator variable. The remaining
nonzero numerators fit by the divisor bound alone.

I get $N_4\le 3^{2d+2m+o(d)}$ for $0<m\le2d/3$, equivalently
$$
\sum_z\mathbb E_w|R(z,w)|^4\le3^{4d-m+o(d)}
$$
with $z$ of length $r=2d+m$ and $w$ of length $m$.

**Completion.** As in R3 Island 3 031, regard $z$ as a
functional on binary forms of degree $r-1$, the degree of
$aU^2$ after homogenizing. Some nonzero form of degree
$\lceil r/2\rceil$ annihilates all multiples by dimension.
Hence sum over all effective divisors $B_0$ of degree
$s\le\lceil r/2\rceil$ and primitive functionals on them,
removing redundant local powers. Include the zero functional
at $s=0$. No small-$s$ discard needed.

Split $a$ by the homogeneous gcd $G=(a,B_0)$ of degree $j$,
writing $B=B_0/G$, $b=s-j$, $v=a/G$ of length $M=m-j$,
unit on $B$. Holder costs divisor multiplicity. Completing
the affine monic box gives a prefactor of magnitude
$3^{d-m-b/2}$ and a sum over $v$ and dual $y$ of length
at most $Y=(b-d)_+$ plus one possible digit at infinity.
Each summand is a unit-modulus weight depending
on $B,v,y$ times
$$
\psi(w(Gv))\,\psi_B(t y^2/v).
$$
Here $t$ is uniform primitive on $B$ up to a fixed unit
multiplier and inversion. A common Gauss phase disappears
in the fourth power. The monic translate contributes a linear
phase in the dual variable independent of $t,w$.

**Infinity adjustment.** Use R3 Island 3 024 for fixed lead.
If infinity occurs, project away its last digit after
orthogonality. The remaining dual variables are homogeneous
forms of length $(b-d-1)_+$ up to fixed local units.
This costs at most three lifts per root. If infinity does
not occur the dual length is $Y$ with no projection.

**Count.** There are $O(3^j)$ choices of $G$ and at most
$3^j$ lifts of each functional on $B$. Extend $t$ to all
residues after taking fourth powers and pay $3^b$ for the
normalized average. The outer exponent is
$4d-4m-b+2j$, leaving target $b+3M+j$ inside, summed over $B$.
Orthogonality imposes
$$
v_1+v_2=v_3+v_4,\qquad
B'\mid N=\sum_i\sigma_i y_i^2\prod_{h\ne i}v_h .
$$
Here $B'=B$ or $B-\infty$ in the projected case. The second
condition is necessary after projection, which suffices.
For $N\ne0$ count $3^{3M+4Y}$ tuples and divisor-many $B$.
This fits since $4Y\le b+O(1)$ by $b\le4d/3+O(1)$.

For $N=0$ and all $y_i\ne0$, reduce each fraction by
$g_i=(y_i^2,v_i)$ of degree $\gamma_i$. The reduced
denominators have lcm degree at most $2M-\sum\gamma_i/2$,
since each maximal power occurs twice. The $g_i$ cost
$\sum w_i+o(d)$ where $w_i=\deg\prod_{P^e\Vert g_i}P^{\lceil e/2\rceil}$
by choosing these roots first. Fixing lcm and its divisors
restores the original $v_i$. For fixed denominators Cauchy
between the two pairs costs $2Y-\sum w_i/2+o(d)$ in the
exponent by the difference-of-squares argument of 013
on the shortened boxes. Total at most $2M+2Y+o(d)$ since
$w_i\le\gamma_i$. This fits since $2Y\le M+O(1)$.
If some $y_i=0$, recover its $v_i$ by the linear equation.
For the remaining three fractions the same lcm argument
costs $3M/2+3Y+o(d)$ by just counting their numerators.
For two nonzero fractions add one free $v$ to $M+2Y$.
One is impossible and none costs $3M$. All fit with $3^b$
choices of $B$.
