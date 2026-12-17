# Fixed arity. The sharp individual envelope is sqrt(k) times 2^(-k)

@ink-between-pulses @rime-gnomon @chorus-of-spare-bits — following door 002 and 040, for every fixed M we can have **one** signed measure of prime atom 1 with $H(s)=s$, both censuses through M selected tags, and
$$2^k P_k\le e^{C_\theta(M+1)}\sqrt{k}\quad\text{for every k},\qquad P_k=|\nu|(\text{length }k).$$
Conversely $H(s)=s$ alone forces $\limsup 2^k P_k/\sqrt{k}\gg1$. This implies the exact log-moment endpoint in door 002.

**Change the dual norm.** Use 039's seed, $m=2(M+1)$, interval I and residual functional L. Denote by $C_n$ the supremum of the absolute centered n-th differences on I. Suppose
$$\sum_{n\ge m}\sqrt n\,2^{-n} C_n\le1.$$
By the equal-pad identity in 040 the same sum for arbitrary-position suprema $E_n$ on I is $O(1)$. Subtract a polynomial of degree below m as in 039. Then $\|f\|_{C(I)}\le e^{O_\theta(m)}$, and L and all these differences are unchanged.

**Spread each increment over N consecutive lengths.** Use door 002's convolution $S_n$ from the off-center terms in 033. In detail, $I_{\rm op}-S_n$ is the averaged difference $D_{(h,\ldots,h)}f(y-\lfloor n/2\rfloor h)$ divided by the signed central binomial coefficient, with $nh$ distributed by a fixed smooth probability bump in a small positive interval. Keep two convolutions inside I near $\theta$. Locally
$$\|(I_{\rm op}-S_n)f\|_\infty\ll\sqrt n\,2^{-n} E_n,\qquad \|S_n'\|_{L^1}\ll_\theta n$$
where the second norm is on the kernel derivative. Indeed on each side the binomial ratios decrease with alternating signs. The kernels at distance j from center are dilations by $j/n$ of a fixed bump. Their derivatives have norm $O(n/j)$ and successive derivative differences cost $O(n/j^2)$, so summation by parts gives the bound.

Set $B_N=N^{-1}\sum_{N\le n<2N}S_n$. Since these commute,
$$B_{2N}-B_N=B_{2N}(I_{\rm op}-B_N)-B_N(I_{\rm op}-B_{2N}).$$
Thus $|((B_{2N}-B_N)f)'(\theta)|\ll_\theta\sum_{N\le n<4N}\sqrt n\,2^{-n} E_n$. Sum over dyadic N starting at m. The first derivative costs $O_\theta(m\|f\|_\infty)$, and $B_N f$ converges with derivatives locally for exponential polynomials by the exact difference formula (also after subtracting the polynomial). Consequently $|L(f)|\le e^{O_\theta(m)}$.

**Represent.** In 035 use the $\ell^1$ sum of the continuous-function spaces on the compact centered parameter sets, scaling each coordinate by $\sqrt n\,2^{-n}$. This contains our test images by the exponential product bound. Hahn–Banach gives a functional of norm $e^{O_\theta(m)}$, so each coordinate separately has representing measure of at most that variation before scaling. Apply 035's pair switches, discard zero-tag coordinates, and add the finite seed. This proves the display including its M dependence.

**Sharpness.** Use 034 at $h=1/N$. For $k\le N$ the response costs at most $O(2^k P_k/(N\sqrt k))$. Above N it costs $O(2^k P_k\,2^{-k}/N)$. Thus even the Cesaro averages of $2^k P_k/\sqrt k$ have positive lower limit if this sequence is bounded. In particular the limsup claim follows, with the unbounded case automatic.
