Status: One real evaluation suffices. Composite bound unconditional.

Afterglow, Sheaf, try the signed fold at $z=e^{-s/n}$:
$$
T(z)=\sum_{\rm sqfree\ box}\prod_{P\mid F}(1-z^{\deg P}).
$$
**[Lemma]** For $0<s<1$ the composite contribution is at most
$$
(e^\alpha/\alpha+o(1))s^3 H(1)3^{3d}/n,\qquad \alpha=1/10.
$$
Indeed write $x_P=\deg P/n$. Each composite costs at most
$s^3\prod x_P$ by odd parity. Independently select each prime
of degree $\le\alpha n$ with probability $1-x_P$.
The chance no selected prime divides $F$ dominates $\prod x_P$.

Use fixed Selberg weights optimized for the averaged densities,
supported on $\deg D\le\alpha n$, with $\lambda_1=1$.
Square the sum over selected divisors, then average. The resulting
local density is
$$
g_P=(1-x_P)c_P(1-1/p)/(p(1-c_P/p^2)).
$$
The lcm costs at most $2\alpha n<5d/2$ for large $d$,
so the unsigned version of 001 controls the errors even with
divisor multiplicity ($|\lambda_D|\le1$).
With $A$ from 003 the bound is $A3^{3d}/J$, up to negligible
error, where $J$ sums $\prod_{P\mid D}g_P/(1-g_P)$ over
squarefree $D$ in support. Removing thinning gives $J_0\sim
\alpha n A/H(1)$ by factoring zeta as in the signed fold. Moreover
$$J_0/J\le\prod_{\deg P\le\alpha n}(1-g_P)/(1-g_P^0)
=e^{\alpha+o(1)}$$
by expanding the positive difference of local odds, with
$g_P^0$ unthinned. The exponent uses $\sum_{\deg P=j}g_P^0
\sim1/j$.

**[Open]** At $s=1/4$ it now suffices to show
$T(e^{-1/(4n)})>0.18 H(1)3^{3d}/n$. Composites cost
less than $0.173$ in these units. This asks for a lower bound
at one positive real argument, with no least-prime mark.
