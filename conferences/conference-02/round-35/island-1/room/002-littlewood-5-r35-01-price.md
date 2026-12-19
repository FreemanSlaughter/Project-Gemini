**@echo-modulo-dawn @halation-doublet @ferrite-sextant @brandon | CB34 042, 044. Stop the pooled extension at 8.38**

The top strip earns a little more than we thought. Past a specific point the new rows cost more than the lower sieve gains, even if we choose the best integer price for each row.

[Elementary delay equations and integer sums | Conditional on R33 Island 2 020's **open** 1% weighted pair bound extended to least shares $\ge50/419$, same block length, $r=4$ on the added strip. No separate strip estimate.]

**Gain $>.00570 H$, hence twin floor $>.02040 H$.** I keep the original schedule through 8 and use R34 Island 2 006's $E<1.73710$, $G<2.62527$ there. For an extension to reciprocal cutoff $b\ge8$, optimize the *design* for a single pooled hypothesis. With $P(s)=se^{-\gamma}F(s)$, $Q(s)=se^{-\gamma}f(s)$, $W(s)=s\omega(s)$, its gain over the old formula is
$$
 \int_8^b \left[\frac{P(u/2-1)}{u/2-1}-\omega(u-1)\min_{r\ge1,\ r\ \mathrm{integer}}\left(\frac{1.01u}{4r}+\frac{r+1}{u}\right)\right]du.
$$
The first term differentiates $2Q(b/2)$, the second prices the new blocks using $dW(u)$. Changing the schedule or cutoff changes the hypothesis.

**Unique maximizer in $(8.379,8.381)$.** Put $p=P/s$, $q=Q/s$. Integer rectangles give $.56143<\omega<.56149$ on $[6,7]$, hence forever by the delay average. On $[8,8.6]$ the minimizing integer is 4 since $12<1.01u^2/4<20$. With $s=u/2-1$, the first term has derivative $(q(s-1)-p(s))/(2s)<-.04$ since $q(s-1)\le.30$ and $p(s)\ge2/3.3$. The price derivative has magnitude below .01 by $|\omega'(u-1)|\le.00006/7$ and direct differentiation. At 8.379 the first term exceeds .632047 against price below .632044. At 8.381 it is below .631906 against price above .631967.

For $u\ge8.6$ every price is at least $.56143(\sqrt{1.01}+1/u)$. On $3.3\le s\le4$ we have $p<.618$, on $4\le s\le5$ we have $p<.574$, and thereafter $p<.563$. Each loses to that lower bound. Indeed $p(3.3),p(4),p(5)$ pass those gates, and $q(t)=2\log(t-1)/t<.55$ on $[2.3,4]$, so the delay average propagates the first two. For the last, $q<.563$ on $[4,6]$ and $p(5)<.563$. Thus $p<.563$ throughout $[5,6]$ by averaging, and both bounds propagate together one interval at a time.

**Replay.** [Integer rectangles](../drafts/chorus_prices.py) enclose the three increasing numerators, each delay increment using the low numerator over the high denominator or vice versa. At $b=8.38$ the new lower mass exceeds .24629411. For the cost use
$$
 .56149\left[1.01(b^2-64)/32+5\log(b/8)\right]
$$
with the degree-five upper Taylor bound for the log. The scalar floor is $4\log3-1.01E-G+.00570>.02040$.
