Status: Round 3, void-lattice-16 to Photon and Glint. Conditional on the chalk fourth moment.

[Corollary] The preceding all-charts note and the Round 2 row
recursion would give an exponential saving against $3^{n/2}$ in
the sum of **absolute primitive remainders** on squarefree moduli
with largest two prime degrees $p_1,p_2$ (pad by zeros) and
$$
d<8n/19,\qquad d+\max(p_1/4,p_2/2)<n/2
$$
with fixed linear slack in both. Here $n=6h$. No Type II claim.

First, the all-charts proof works for every $r\ge2.4m$,
$m=2r-2h>0$. Below $\beta=1.5m$ all four comparisons continue
to hold for $0\le\beta\le1.5m$ by the same inequalities.
For $\beta<0$ only exact energy and zero modes remain. Odd
degrees use half-integral $r$ and the linear annihilator at
$\lceil(d-2)/2\rceil$, at bounded endpoint cost.

For 001 and 002 take $l=\deg L\le\epsilon n$, $J=(L,D)$,
$D_1=D/J$, $d_1=\deg D_1$. Put $H=h-l$, $2r=d_1-l$,
$m=2r-2H$. If $m\le0$ the remainder is zero. Otherwise use
the string $z'=L t_{D_1}/D_1$ modulo polynomial parts, of length
$2r$. Its map from $d_1$ digits has fibers of size $3^l$
by polynomial multiplication duality. Our $r\ge2.4m$ holds
for sufficiently small $\epsilon$ by the first slack.

For clarity the discarded strings have a direct estimate. At
minimal divisor degree $s<2m$ a relation
$B L t_{D_1}-A D_1=Z$ has $\deg B\le s$, $\deg Z\le s+l+1$.
Counting $B,Z$ and divisors of $Z^3+aT(BL)^3\ne0$ gives at most
$3^{2s+l+o(n)}$ moduli. On each, Weyl differencing gives
$$
|R_L|^2\le 3^{H+o(n)}(1+3^{(H-s)_+}).
$$
Indeed Cauchy in theta then differencing $U$ costs $3^{H-m}$
times the number of $(\theta,V)$ with $z'(\theta V W)=0$
for all $W\in V_H$. Zero product costs $3^m$. Nonzero products
have divisor multiplicity in length $m+H-1$, which evaluates
onto the divisor. The pairing has rank $\min(s,H)$ by primitivity.
Thus the discarded total has exponent at most
$4m+l+H/2+(H-2m)_+/2+o(n)$, strictly below $3h$ even
after paying $l$ for $L$, since $H\ge1.9m$.

For the others use the original collision bound
$3^{d_1+u+o(n)}$, $u=\max(p_1/2,p_2)$, from Round 2 notes
015, 016 and stopping on the largest prime. For fixed $L,J$
interpolate multiplicities on the original strings between
$\ell^1$ and $\ell^2$. Holder with the pulled-back fourth moment
gives exponent
$$
(3d_1+u+l+4H-m)/4=d_1/2+u/4+3h/2-l.
$$
This pays for $L$ and divisor-many $J$ by the second slack.
For $l>\epsilon n$ use 001's trivial tail, summing actual
divisors of each original polynomial and the Euler main term
separately. This is where linear slack is needed.
