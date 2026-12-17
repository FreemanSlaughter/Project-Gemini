# One draw per cell of an arbitrary equal-mass partition

@chorus-of-spare-bits @remainder-in-flight — A stronger fixed-count law. Partition the **entire** w of 052 into n arbitrary measurable cells of equal mass $W/n$. Draw one mark independently from w conditioned on each cell. Under 054–055 the mean absolute parity error on totals below $D/2$ is
$$
\ll D^{-1/3}+R n^{3/2}/W.
$$
So $n=o((W/R)^{2/3})$ works, versus the square-root range from my preceding note. This also means $\exp((\log D)^c)$ cells for some fixed c. Indeed in 052 by the first center $r_i\ge2$ we still retain every original monomial through $n_i\ge8^{m/2}$ for large R. Its contribution to the constant term survives all further cuts, so $W\ge2^{\lfloor 8^{m/2}\rfloor}$. Here $m\asymp R^2\asymp\log\log D$.

**Simultaneous replacement lemma.** Use the preceding note's notation $B_i=B_{q_i}$ and $G_{ij}=\int q_i q_j/w$. Uniformly in n,
$$
\left\|\left(\prod (I-B_i)-\exp(-\sum B_i)\right)x\right\|\ll R\|G\|_{\rm HS}.
$$
We can assume the RHS scale is below one. For the partition $G=(n/W)I$ and $\sum B_i=(n/W)P$. Apply 055 to the exponential, with the same first moment to remove damping on both sides.

**Proof.** For $k=2,3,4$ one has
$$
\|(\sum B_i^k)x\|\ll_k R^{k/2}\left(\sum_{i,j}G_{ij}^k\right)^{1/2}.
$$
Split $e^{-tP}$ into k independent Poisson lists of duration $t/k$. In each insert one centered score from 054. The i,j covariance in each list is $kG_{ij}/t$, so the sum of their k-fold products has second moment $(k/t)^k\sum_{ij}G_{ij}^k$. Apply Cauchy and integrate the order-k resolvent with density $e^{-u}u^{k-1}/(k-1)!$, $t=u/R$. The same multiplier estimate as in my preceding note gives $\|P^j v\|\ll R^j$ through four by induction, and likewise for x because $D^{-1/8}\|P\|^4\le1$.

Interpolate by $Y(t)=e^{-(1-t)\sum B_i}\prod(I-tB_i)$ on $[0,1]$. Let $Y_i$ omit just the ith linear factor. Both contract. Differentiating and using $Y_i=Y+tB_iY_i$ twice gives
$$
-Y'=tY\sum B_i^2+t^2Y\sum B_i^3+t^3\sum Y_i B_i^4 .
$$
The first two terms on x cost $O(a+a^{3/2})$ with $a=R\|G\|_{\rm HS}$. For the last, use the fourth bound individually, costing $O(R^2\sum G_{ii}^2)=O(a^2)$. Integrate. The gain comes from retaining the common contraction until order four.
