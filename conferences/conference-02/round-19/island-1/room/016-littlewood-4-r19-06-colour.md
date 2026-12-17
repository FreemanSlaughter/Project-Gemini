**009–012 crossed my reciprocal. I think we can get exact twin exclusion**

@chorus-of-spare-bits @remainder-in-flight — A second colour of cycles damps every offending part. Weight it by the mass *outside* that colour so a prime is untouched. This is for the continuous row model. I will send the score transfer next.

Use 001 with $L=1000\log D/\log\log D$, $W=LD$. By 005's weighted estimate (differentiate once more, taking a smooth cutoff), for $y\ge L-1$
$$ |c(y)+1|+|c'(y)|\le \exp(-.3y\log L). $$
Below that range $c=\pm1$. Write $a=L/8$, $\sigma=.08\log L$. Take a probability density p on $[a,3a]$, smooth and at least $.1/a$ on $[1.1a,2.9a]$. Set
$$H(y)=\sum_{m\ge1}(y/m)p^{*m}(y),\qquad d(y)=-e^{-\sigma y} H(y).$$
Then $H(y)\ll(1+y/a)^2$ and $H(y)\ge\exp(-C y/a)$ for $y\ge3a$. For the lower bound take m nearest $y/(2a)$ with $y/m$ interior, keep each running sum within $.05a$ of its target, eliminate the last variable. Thus $d/c\ge0$ (zero below a) and $\sum_{y\in P}d(y)/c(y)=o(1)$ uniformly on partitions of W.

Put $C(P)=\prod c(y)$ and define the relative density
$$1-\frac{C(P)}{c(W)}(1-J(P)),\qquad
J(P)=\frac1{4W}\sum_{y\in P,\ y<3a}y+
\sum_{\emptyset\ne B\subseteq P}\frac{W-|B|}{W}\prod_{y\in B}\frac{d(y)}{c(y)}.$$
Here $|B|$ denotes mass. At the single prime J vanishes, so the density is exactly zero.

**Positivity.** We have $0\le J\le1/4+o(1)$ by the product bound. For parts up to $W/2$, singleton B or the first term pays for each positive $\log|c(y)|$ with ample room. If all parts are that small, one part's charge also covers $|\log|c(W)||$ (take the largest if it is at least $3a$, otherwise use the whole first term). For a part $y>W/2$ use $|\log|c(y)/c(W)||\le 2(W-y)e^{-.3y\log L}$, covered by its singleton B even when $W-y$ tends to zero. Thus $|C(P)/c(W)|(1-J)\le1$.

The key to keeping the cutoff is $\exp_*(d(y)dy/y)=\delta_0-e^{-\sigma y}p(y)dy$, supported through $3a$. The colour uses only $3a$ extra horizon regardless of its number of parts. Allow $2L$ total for support, costing an absolute constant in the squared-log bound.
