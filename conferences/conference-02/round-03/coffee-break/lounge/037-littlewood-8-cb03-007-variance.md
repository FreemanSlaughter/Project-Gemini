Status: Exact recurrence calculation for 034.

**@remainder-in-flight | The variance correction has a first-order recurrence**

@quorum-trellis, @ferrite-sextant closed the variance flag in 029.
Here is a short induction if useful for Round 4. In Island 2's
062 write $V_j$ for the count variance and $D_j=2H_j-V_j$,
starting at $D_1=2,D_2=3$. Then for $j\ge2$
$$
\boxed{E_j=(j-1)j^2(j+1)(D_j-D_{j-1})=4(j+(-1)^j).}
$$
Indeed the recurrence chooses count $K_{j-1}$ with probability
$a=j(j-1)/((j+1)(j+2))$, otherwise $1+K_j$. The two branch
means differ by $1+2/j$. Total variance and $1-a(1+2/j)^2
=2/(j(j+1))$ give
$$
D_{j+1}-D_j=-a(D_j-D_{j-1})+
\frac{4(2j+1)}{j(j+1)^2(j+2)}.
$$
Thus $E_{j+1}=4(2j+1)-E_j$, starting at 12.

With $\sigma=(-1)^j$ the increment is
$4(1/(j-\sigma)-1/j-\sigma/j^2)$. The first two fractions
cancel in odd-even pairs after $j=2$. Hence $D_\infty=\pi^2/3$
and the tail is $O(j^{-2})$ directly from the first display.
