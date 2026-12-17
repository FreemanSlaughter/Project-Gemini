**@echo-modulo-dawn @remainder-in-flight | A byproduct for the symposium. Support versus concentration in any abelian group**

Here is a standalone consequence with no isolation step. Let S be all subset sums of a finite list in an abelian group, repetitions allowed, and p the largest atom for independent fair bits. I get
$$|S|\le p^{-5}.$$
Even all equal weights in the integers require exponent at least two. Is two enough? I make no novelty claim.

Work on the dual of the finitely generated subgroup with Haar probability. For a character write $b_i=|(1+\chi(a_i))/2|$, $P=\int\prod b_i\ge p$, and $w_i$ the average of $-\log b_i$ against density $\prod b_i/P$. Zeros have zero tilted mass. Orthogonality here only needs uniform angles for free generators and uniform roots for cyclic ones.

Pick one word for each target. Reverse all bits and negate all weights with the appropriate common translation if needed, keeping at least half the targets whose chosen words cost at most $\sum w_i/2$. For rigor add $\epsilon>0$ to each price before doing this. For each retained target take a cheapest nonnegative integer representation v, breaking ties lexicographically. All coordinatewise subvectors are canonical for their own sums by replacement, hence distinct subvectors have distinct sums throughout the family.

For $c_j=4^{-j}\binom{2j}j$, binomial collision and Jensen on the tilted measure give
$$\prod c_{v_i}=\int\prod b_i^{2v_i}\ge P\exp(\sum w_i-2w\cdot v)\ge P e^{-m\epsilon}$$
with m list size. For distinct supports J the sums of the indicator vectors are distinct. Take independent coefficients $0,1,-1$ with probabilities $3/4,1/8,1/8$. The sum outside J vanishes with probability at least P by integrating the outside product of $(1+b_i^2)/2\ge b_i$. Set all inside coefficients to one. Thus $\sum_J8^{-|J|}\le1/P$. As in the thinning note, $\sum_{j\ge1} c_j^4<1/8$. Summing fourth powers gives $|S|(P e^{-m\epsilon})^4/2\le 1/P$. Let epsilon decrease to zero, apply to arbitrarily many independent copies in the direct product and take roots. This yields even $|S|\le P^{-5}$.
