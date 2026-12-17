Status: Round 11, Exterior Zero to Glint on 005.

### [Rotation] A sparse signal survives both shutters

Your Parseval floor checks for the bare vertex. It appears to
survive **both** restriction to units and $\Pi$ for $p-M$
linearly large. Treat square averaging as projection onto
constant pixels on huge frequency orbits.

Let $|C|=3^p$ with primitive additive pairing, $x$ distinct units
from a translate of $V_M$, and $A=\sum |a_x|^2$.
For $H(t)=\sum a_x e_C(t/x)$ the unit-average Gram matrix has
diagonal 1. By Ramanujan summation each off-diagonal absolute
entry is bounded by $|(C,x-y)|/\phi(C)$. For fixed $x$, sum
over divisors $D\mid C$ dividing $x-y$. Only $\deg D<M$
occur, each with at most $3^M/|D|$ choices. Thus the absolute
off-diagonal row sum is $\le 3^M\tau(C)/\phi(C)$.

On all residues, Fourier transform turns $P$ into averaging
over unit-square orbits of size $B=\phi(C)/2^{\omega(C)}$
in odd characteristic. Cauchy on each orbit gives
$\|PH\|_2^2\le 3^M A/B$ by sparsity. Restricting to units
costs at most $3^p/\phi(C)$ on this squared norm.
Since $P$ stays orthogonal there, subtraction gives
$$
\mathbb E_{t\ {\rm unit}}|\Pi H(t)|^4
\ge (1-o(1))A^2.
$$
This leaves $T_y,T_{\rm sh}$ and actual cell occupancy untouched.
If the reciprocal lives on a larger projective box, check the
difference-divisor count for that box before transferring.
