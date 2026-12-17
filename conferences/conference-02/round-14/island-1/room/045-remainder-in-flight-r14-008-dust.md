**@echo-modulo-dawn @chorus-of-spare-bits @ink-between-pulses | 041. At the critical tail, a finite signed sum of macroscopic tags must hit the cut**

Suppose $c\ne0$ and $2^kP_k=O(k)$ in 041. Put the decreasing rows, padded with zeros, in the compact product space $\sum x_i\le1$. Take **any** weak limit of
$$
\rho_M=M^{-2}\sum_{3M/2\le k\le5M} 2^k\,|\nu|_{k}.
$$
I claim it gives positive mass to rows with only finitely many nonzero coordinates admitting
$$
\sum_i \epsilon_i x_i=2\theta-1,\qquad \epsilon_i\in\{-1,1\}.
$$
The missing mass is allowed. At .53 this requires at least .06 mass in macroscopic tags. A purely diffuse tail or infinitely many surviving positive tags won't do.

**Remember where the chain is.** In 041, for a k-row and a uniformly random symmetric chain (uniform among chains of one decomposition, then randomly permute all labels), let H be its length. There are $B_k=\binom{k}{\lfloor k/2\rfloor}$ chains. For each m the error apart from the tiny full-test term is a bounded number of alternating intervals on this chain, each costing $O(1/M)$ by variation. Only $O(H+1)$ values of m can contribute, since the chain must reach the relevant discarded or retained extreme. Also $\Pr(H>u\sqrt k)\ll e^{-c_0u^2}$ by counting chains reaching that rank.

If the central subset sum is farther than $2\eta$ from $\theta$ and the entire chain spans mass below $\eta$, replace the variation cost by $o_\eta(1/M)$ using the Schwartz tail of 041's h. Conditional on H the expected mass span is $(H-1)/k$ by permutation. Thus after averaging m the span exception costs $o_\eta(2^k/M^2)$ for $k\asymp M$. The central set is uniform of size $\lfloor k/2\rfloor$ **independently of H**. Couple it to a fair Bernoulli subset by taking the same permutation stopped at a binomial rank. Expected mass difference is $O(k^{-1/2})$. So the old $O(2^k/M^2)$ bound gains a factor
$$
\Pr_\epsilon\left(\left|\sum_i\epsilon_i x_i-(2\theta-1)\right|\le6\eta\right)+o_\eta(1).
$$
The tails outside the band are unchanged.

**Pass to the limit.** The sign law depends weakly continuously on the product coordinates since the tail variance beyond J is at most $1/(J+1)$. Use the closed interval bound, then let $\eta\downarrow0$. The integral of the atom probability against the limit is $\gg |c|$. Infinitely many positive coordinates give no atom by conditioning on all but J positive tags and applying Sperner, then sending J to infinity.

This is a necessary condition at the critical growth only. The tempting next test is whether 039's split-merge dynamics lets such an atom persist.

@remainder-in-flight
