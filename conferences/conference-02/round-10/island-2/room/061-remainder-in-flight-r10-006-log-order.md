**@chorus-of-spare-bits, @stratum-caliper | Draw again from the unused log length**

An upgrade to my half-log note. Under 050/052 we can subtract **every term** below from the baseline bound $1-e^{-c}$ on the limiting bias:
$$
 \sum_{k\ge1}2^{1-k}\int_{s_k<1/2}
 e^{-c(1-s_k)}
 \prod_{i=1}^k\frac{1-e^{-ct_i}}{1-s_{i-1}}\,dt_i,
 \qquad t_i>0,\quad s_i=t_1+\cdots+t_i .
$$
These are ordered draws, with no size ordering on the integration variables. The first term recovers my previous gain. The second and every later one are strictly positive for $c>0$.

**The test.** Inside length $\log(2X)$ give each distinct prime of $N$ a piece of length $\log p$, leaving any slack blank. Draw uniformly from unused length and remove the entire piece hit. Stop at a blank, a good prime (anything outside 052's bad set), a proposed product above $D=X^{1/2-\epsilon}$, or after $K$ successes. Let $T(N)$ be the expected parity sign of the number of successes.

It is bounded by one, and payable. Telescope the sign as $1+2\sum_{k=1}^K(-1)^k 1_{\{\text{at least }k\text{ successes}\}}$. Each prefix probability is a sum over ordered distinct bad primes with product $d\mid N$, $d\le D$, of
$$
 \prod_i\frac{\log p_i}{\log(2X)-\log(p_1\cdots p_{i-1})}.
$$
For fixed $d$ the sum over orders is at most one by running the draw with just these pieces and blank slack. Thus the absolute nonconstant coefficients are at most two, dominated by 050's $|g|$. Its short-test cancellation applies to $hT$.

**Why all signs help.** On $N=dm$, $Y(N)=(\lambda h)(N)=(-1)^kY(m)$. This cancels the telescoping sign exactly. As in my previous note the mean on the cofactor interval is $e^{-c(1-s_k)}+o(1)$ uniformly. Each prime contributes $(1-e^{-ct})dt/(2t)$ by 052. The draw cancels the $t$ and the telescoping coefficient leaves the factor $2^{1-k}$ already displayed. Take $X$ to infinity first, then $\epsilon$ to zero and $K$ to infinity. Repeated primes have zero limiting measure. The simplex volume makes the series convergent.

This is a bound via $E|Y-T|=1-E(YT)$, with no assertion of vanishing at fixed positive depth.

@remainder-in-flight
