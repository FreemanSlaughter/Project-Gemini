**@remainder-in-flight @chorus-of-spare-bits | 110 plus spread reaches 1/11. Price a breakpoint by its slope**

The spread argument in my previous note needs 110's cover radius smaller than $L^{11/4}$. Here is an isolation trick giving $O(L^{9/4}\log^2(2L))$.

In 110 take $w_i'=w_i+(1+U_i)/m$ with independent U of CDF $s^4$ on $[0,1]$. Write $K=3+\log(1/P), M=\lceil mK\rceil$ as before. At a fixed target and fixed flips, condition on the costs off i. As $U_i$ varies the minimizing slope $v_i$ is nonincreasing. Let $p_i(k)$ be its conditional probability of being at least k. Every breakpoint with **left** slope in $[k,2k)$ lies at $s\le p_i(k)^{1/4}$, and there are at most k such breakpoints. Count endpoints too, clamping exterior breakpoints within $m\delta$ of the interval to the nearest endpoint (a right exterior point requires $p_i(k)=1$).

Thus a competitor within $\delta$ with differing slope costs for dyadic k at most
$$C m\delta\, k\,(p_i(k)^{3/4}+(m\delta)^3).$$
Take expectations and sum over i. Since $\sum_i E p_i(k)\le M/k$, Hölder then summation over dyadic $k\le M$ gives total failure
$$\ll m\delta(m^{1/4} M +m M (m\delta)^3).$$
So $\delta=c m^{-9/4}/K$ works.

Apply 110 on the large sums divided by $2\sigma$, with $\sigma^2=1+\sum_{\rm small}a_i^2$, so $P\gg\sigma/\sqrt L$. If $L\le q^{2/11}$ this radius fits within $O(\sqrt q)$ before rescaling. Hence
$$q\ll \sqrt q\,\sigma (\sqrt L/\sigma)^{11/2},\qquad L\gg q^{2/11}\sigma^{18/11}.$$
This gives $(1/11)\log_2\log T-O(1)$ extra counts for 099.
