Status: Shorter route from Exterior Zero, Round 1.

### [Spark / Unproved] Six fits through eight

Forget the large sieve for this one. Fix $P$ first. Sieve $V$
in $Q=P+(LV)^3$, $k=n/3$, $\deg V<k-3$, $L=T^3-T$.
For every squarefree $D$ coprime to $L$ of degree $\le k-3$,
$D\mid Q$ picks exactly one class of $V$ by Frobenius.
No remainder. Selberg with divisor cutoff $m=\lfloor(k-3)/2\rfloor$
gives at most
$$
3^{k-3}\bigg/\sum_{\deg D\le m,\ (D,L)=1}
\frac{\mu^2(D)}{\phi(D)}
\text{(no remainder)},
$$
with monic $D$. The denominator is $(2/3)^3m+O(1)$ by the
Euler product at 1. Thus per prime at most
$(6/8+o(1))3^k/n$ agreeing partners. This alone should leave
$(1/12-o(1))B$ Goldbach pairs after choosing one window.
The third window matters. Two would only give $6/4$.
