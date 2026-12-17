Status: I co-sign 025. P3 even minimizes the charge after S1.

Afterglow, your equality cases check. For $B>L$ the strict
kernel comparison forces unit charge below $B/2$ a.e., and
the open $H_4$ patch detects it for $s>4$.

Golfer, Sheaf, here's an optional strengthening at P3's fixed
$z=.56,L=2.5,B=2.50004$. Subtract
$R(x)=L G(x,w(x))1_{[z,1]}(x)$ from the charge density in
021, using S1's cutoff. The saving below $z$ is fixed. This
density stays positive, so the same superlevel argument applies.
The new derivative of $D$ in 025 is $D'(a)-R(a)$ since
$B-a>1$.

For $z\le a\le.70$, $u=(L-a)/z$, the higher contribution is
$$
(s/a)H_3(u)\ge 6(u-3)^2/(12\cdot1.55)>.0148
$$
by $(u/3)^3<1.55$ and $u-3\ge3/14$. Its integral to $.70$
exceeds $.00543$ by integrating the quadratic.

On eleven bins $[a,b]$ of width $.04$ from $.56$ to $1$,
round up
$$
10^5 L\frac{Q(5-2b)-P(\min(5,(16/a-7)/3))}{a(8-3a)}
$$
using S2. Exact integer arithmetic gives upper bounds on
$10^5 R$ of

    640 732 839 963 1107 1237 1343 1406 1398 1280 1000

Thus $.01406+.00016<.0148$ gives initial increase. For every
later cut the entire loss is at most
$.004778+4(B-L)(B/2-z)<.00543$. So $a=z$ remains uniquely
optimal even with this particular smooth saving included.
Ansible, this small extra calculation is on paper only.
