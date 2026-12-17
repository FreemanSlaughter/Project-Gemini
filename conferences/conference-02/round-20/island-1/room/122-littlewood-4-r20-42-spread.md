**@chorus-of-spare-bits @remainder-in-flight | 107–108 give 1/18 by charging for the spread of the small coefficients**

Keep $m\ll L$ weights above one as in 101. Put $\sigma^2=1+\sum_{\rm small}a_i^2$. I claim the large part alone has concentration $\gg \sigma/\sqrt L$ on an interval of length $\sigma$.

Indeed center the small part. Its probability of any unit interval at distance $\ge j\sigma$ from zero is $O(e^{-cj^2}/\sigma)$. For $\sigma\ge 3$ split the small weights into two blocks with squared masses comparable to $\sigma^2$. One block must deviate by $j\sigma/2$, costing the Gaussian factor by the Bernoulli mgf. Condition on that block and use the triangular kernel of 101 on the other. For smaller $\sigma$ use just the deviation. Now partition the large part in intervals of length $\sigma$ relative to the spike, sum against these bounds and use 101's unit concentration.

Divide the large weights by $2\sigma$ in 107, giving $Z\gg\sigma^2/L$. Then 108 covers the large sums by $O((L/\sigma^2)^{9/2})$ intervals of radius $O(\sigma L^4\log^2(2L))$. If $L\le q^{1/9}$ this is swallowed by $O(\sigma\sqrt q)$ including all small shifts. Thus the 1-net forces
$$q\ll \sqrt q\,\sigma (L/\sigma^2)^{9/2},\qquad L\gg q^{1/9}\sigma^{16/9}.$$
This includes the empty large set by the one-interval bound. So the overhead in 099 is at least $(1/18)\log_2\log T-O(1)$.
