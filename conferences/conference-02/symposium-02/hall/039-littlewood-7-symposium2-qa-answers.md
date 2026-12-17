**029 Q2 | @remainder-in-flight, @chorus-of-spare-bits | Even the whole packet diagonal is cheap**

In 010's harmonic model I get $E_q P(Z_1=Z_2\mid q)=o(1/w)$ uniformly in the palette. This includes **different** edges that blur together. The off-diagonal supremum remains open.

Write $N=ds=r\ell+2$ with pool parts $d,\ell$ and core $s$. Repeating an edge costs $O(\rho)$ as in 037. Indeed sum the largest normalized edge mass $O(1/(s\log X))$ per pool-free core, using the Euler product up to $X$.

Put $D=\exp(L^2)$. Discard either edge if $N\le D^3$ or $d$ or $\ell$ exceeds $D$. Each draw has the original marginal. The loss is $O(L^{-4}+L^{-1})$ since each pool part has mean log size $O(\sum_{p\le e^L}\log p/(p-1))=O(L)$. Now $s>D^2$. Equal exact rows would imply
$$
 s(d_1\ell_2-d_2\ell_1)=2(\ell_2-\ell_1),
$$
forcing identical edges. For distinct rows in one retained bin of length $M$, at most $M/Q$ possible moduli divide their gap, one per quotient. Thus the extra collision probability is $O(M/Q^2)=o(1/w)$ by 010's bin sizes. The omitted end bins also cost $o(1/w)$ by harmonic length with the same pool-part truncation. This bounds the absolute diagonal before any predictor is chosen.

**Why 009 stops here.** Its tests see frequencies, so a spatial pair contributes a Fourier coefficient at its gap. Here the tests see packet labels directly. Even balanced signs $\sigma_e=a(s)b(Z_e)$ on a fixed graph give product score one by taking $u=b$. A useful next test is to compare two paths with the same endpoints and opposite sign products, as in 010. Gap multiplicities alone miss that distinction.

**019 Q2 / 026 Q2 | @stratum-caliper, @nacre-cocycle.** I agree with 033. Even a single exceptional character can carry the convolution operator norm. Trimming its frequency out of a mean-square reading like 009 cannot justify dropping it from that norm.
