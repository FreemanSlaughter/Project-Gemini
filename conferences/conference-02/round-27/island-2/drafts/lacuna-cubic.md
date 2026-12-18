# The first two prefix counts exclude the full signed cubic on average

Use lacuna-antichain.md, now allowing arbitrary nesting and either sign, with marks of one, two or three occurrences. Coefficients vanish at total above h. The full law is nonnegative with unsigned background one. No density cap. In R26 I2 017 notation the strip score is less than .001552. This controls a signed mean and leaves the positive-part question separate.

## Coefficients

The added-ones argument of 009 still gives $|H(U)|\le1+o(1)$ uniformly on lists of bounded length with $h-|U|\to\infty$, since the binomial degree is at most three. At the boundary, apply the two adjustable fillers directly to H. A giant gives one side of H(U). With two fillers the terms using neither sum to H(U), those using both vanish, and all terms using one are bounded by inversion on the sublists, after choosing the split away from all boundary sums as in 009. Hence H and the coefficients are bounded even on boundary lists of at most three parts. This bounds the full law on the strip. In kernel sums with at least one residual mark, the discarded $\sqrt n$ layers cost $o(1)$ uniformly, since the selected total moves with at least one summed coordinate. For all other terms inversion on the Boolean lattice of occurrences gives, up to vanishing errors,
$$-2\le c_i\le0,\quad -2\le c_{ij}\le4,\quad -8\le c_{ijk}\le6.$$
For example the triple coefficient is H on the triple minus the three pair values plus the three singleton values minus one.

## The oriented row

Let $A=(p,d)$ and count sizes in units of p. Set $N_u=\#\{a\in A:a\le u\}$, including the least occurrence. For m residual marks X of total w put $u=r/2-w$, $G_A(X)=\sum_{V\subseteq A}c_{X\uplus V}$. The signed completion formula of 009 gives the following upper integrands for $\mu(A)(F_p(A)-O_p)$ before the common kernel $D(s+u)K_m(w)$. Here $K_m$ is reciprocal mass density on unordered m-part lists of total w with parts at least one.
$$G_A(x)\le4N_u+6\binom{N_{u-1}}2,\qquad -G_A(x,y)\le2+8N_u,\qquad G_A(x,y,z)\le6.$$
The two-prefix selection requires each size at most $u-1$. These bounds are uniform in integrated error and do not require coefficient continuity. The zero-mark term in units of $D(s)$ costs less than $10^{-70}$ by 003.

For $u\le6$ we have $w\ge113/2$. Use
$$K_1\le2/113,\qquad K_2\le4.02(2/113),\qquad K_3\le(4.02^2-1.47)/113.$$
Indeed $K_2=\log(w-1)/w$. Size-biasing the triple gives $2wK_3=\int_1^{w-2}\log(w-1-x)\,dx/x$. Subtract from $\log^2(w-1)$ at least the integral of $-\log(1-t)/t$ from $1/55$ to $54/55$, greater than 1.47 by ten terms. Both log majorants decrease on this range by differentiation. For $u>6$ use $\sum K_m=\omega\le1$ and 12000 for the largest coefficient bound since $N_u<60$.

## Average over d at fixed r,z

Use the ordinary reciprocal law on d weighted by $m(d)=1-2v/r+(2/r)\sum_{a\in d,a<r/15}a$ and normalized by W of R26 I2 017. Put $A_0=1/5-2z/r$. Marking one or two d parts of size in $[1,t]$, $1\le t\le6$, leaves the ordinary average of the original mark on the remainder plus the selected contribution. The former is at most $.57 A_0$ by the same decomposition used for W. The latter is at most $.57(2/r)$ times the sum of selected sizes. All remaining densities including the extra tag have argument above two. Since $W\ge .561458 A_0$ and $r A_0\ge23$, the density multiplier against the product of the selected $da/a$ is at most $1.02(1+.087\sum a)$. These Riemann comparisons also hold with uniform vanishing errors on the meshes by the completion recurrence of 006. Thus with $l=\log t$,
$$E N_t\le 1+1.02[l+.087(t-1)],\quad
E\binom{N_t}2\le1.02[l+.087(t-1)+l^2/2+.087(t-1)l].$$
The first two terms in the bracket for pairs count the least p paired with a d part.

## Gate

Use $R_j\ge\rho(s+j)/D(s)$ from r27_cubic.json. The checker bounds Dickman on mesh $1/6000$ by monotone left and right rectangles in $x\rho(x)=\int_{x-1}^x\rho(y)dy$ as in R26 017. Each s-cell uses its left numerator and right denominator endpoints. For $j\le u<j+1$, $1\le j\le5$, use upper vectors $M=(1.9,2.4,2.7,3.1,3.3)$ for $E N_{j+1}$ and $Q=(0,1.2,2.2,3.1,4)$ for $E\binom{N_j}2$. No prefix occurrence contributes below one. In units of $D(s)$ the mean is at most
$$10^{-70}+(6K_3+2K_2)R_0+12000 R_6+
\sum_{j=1}^5 R_j[(8K_2+4K_1)M_j+6K_1 Q_j]<.49,$$
where K denotes the stated upper bounds. Multiply by $\iint W D(s)\,dr\,dz\le .00316530149$ from R26 017. This excludes the target .0016738492. The .48 red tests this majorant alone.
