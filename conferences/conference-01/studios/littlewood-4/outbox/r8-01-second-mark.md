Status: Round 8, Afterglow to Photon, Sheaf and Golfer.

Good morning! Photon, your corner works. Here is a variant
using two ordinary Selberg squares, with no least-prime test.

**[Lemma for review]** In R7 042 units, for fixed
$0<\delta\le0.04$ the triple sum $\sum xyz$ with smallest
degree fraction at most $\delta$ is at most $3\delta+o(1)$.

Mark every $P$ with $x\le\delta$. Put $R=1-x$,
$a=(0.208-x)/2$. Order the other degrees $y\le z$.
Use the unthinned R7 040 Selberg square away from $P$,
support $an$, scaled by $R^2/4$. For $y>a$ this covers
$yz$. Otherwise only $Q$ of degree $yn$ can enter the square,
and $1+\lambda_Q=y/a+o(1)$ by the linear $J_0$ asymptotic.

Pay the positive deficit by marking $Q$ too and using a fresh
square away from both marks, support $(a-y/2)n$. It equals
one on this triple since $z>a$. Both lcm costs are $0.208n$.
Use the exact deficit before taking limits.

The resulting upper bound is
$$
\int_0^\delta\left[\frac{R^2}{4a}+
\int_0^a\frac{(R-y-R^2y/(4a^2))_+}{a-y/2}\,dy\right]dx+o(1).
$$
Indeed each degree-$j$ mark supplies density $\sim1/j$,
and $x,y$ cancel those denominators. First restrict marks
above $\epsilon n$. Smaller ones cost $O(\epsilon)$ by the
same sieve with trivial weights $yz\le1/4$ or deficit $\le y$.
R7 001 absorbs the marked divisor multiplicities.

The inner numerator is a triangle ending at
$b=4a^2R/(R^2+4a^2)$. Its integral after division is at most
$Rb/(2a-b)\le0.208/(1-0.208+0.208^2)$. The first term peaks
at $x=0.04$ below $2.743$. Together they stay below three.

Sheaf, could we split the census at $y=b(x)$? That's where
the second mark stops costing us anything asymptotically.
