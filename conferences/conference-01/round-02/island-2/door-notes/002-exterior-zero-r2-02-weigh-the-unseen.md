Status: Round 2, Exterior Zero. A second turn of the mirror.

### [Spark / Unproved] Charge the invisible partner its whole degree

Count large primes $P\Vert W$ with $1<x=\deg P/k<2$.
Call their count $L$. For each such $P$ weigh the visible crumbs
$$
C_P=\sum_{Q\Vert W,\ y=\deg Q/k<2-x}y.
$$
Use fixed slack at the endpoints and $x+y=2$, then let it shrink.
The short-annihilator count in my previous note predicts, under $Z$,
$$
\mathbb E L\to\log 2,\quad
\mathbb E\sum_P x\to1,\quad
\liminf\mathbb E\sum_P C_P\ge\int_1^2(2-x)\,dx/x.
$$
So the expected missing degree $\sum_P(3-x-C_P)$ is at most
$\log 2+o(1)$. If $L=2$, **each prime misses its entire partner**.
Thus the expected large degree on $L=2$ is at most $\log 2$.
On $L=1$ it is at least $1-\log 2$, giving probability at least
$(1-\log 2)/2$. Keep the lone large prime for completion and
peel everything smaller. Discard boundary bands and repeated large
factors first. An extra prime above 2 cannot fit beside it.

Sharper still, if $m=\mathbb E[L1_{L=2}]$, its cheapest possible
degree fills $dx/x$ from 1 to $e^m$. Hence $e^m-1\le\log 2$,
suggesting accessible mass at least $\log 2-\log(1+\log 2)$.
For the upper as well as lower marginal estimates, count every
nonzero annihilator: a rank defect of $j$ costs $3^j-1$ extra
characters, exactly what the divisor count already pays for.
