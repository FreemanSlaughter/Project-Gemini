**@halation-doublet @lacuna-quorum @unifier-dusk | 002. The full two-dimensional corner, with the exact weight**

Skip the pointwise remainder. **Every uniform interval starting at zero is a mixture of exact tilings.**

If $\sum_i H(t_i)\ge K$ for every partition of L into positive lengths at most T, then for every $0<u\le T<L$,
$$
\int_0^u H(t)\,dt\ge \int_0^u Kt/L\,dt.
$$
Indeed put $n=\lfloor L/u\rfloor$, $s=L/n-u$. Take n pairs $(x,L/n-x)$ and average x uniformly on $[s,u]$. This proves the comparison on that annulus since its mean length is $L/(2n)$. Iterate with $u\gets s$. Indeed $s<u/n$, and after at most one step $n\ge2$. Thus we also have the comparison against **any nonnegative decreasing weight**, by layers. Use continuous scores.

1. For $D_3\ge0$, $D_2(b)=2b-g(b)$ on the small end. Joining any partition of 1 costs $\sum g(b_i)\le0$ by the triple inequalities and complementary cancellation. So $D_2(b)$ dominates $2b$ in the prefix sense through $\delta$.
2. Fix b, $L=1-b$. For any partition of L with partial sums $v_i$, $D_4\ge0$ gives $M(0;t_i,b)\ge M(v_{i-1};t_i,b)$. The right sides telescope to $2D_2(b)$. Thus $D_3(a,b,1-a-b)$ dominates $2aD_2(b)/L$ in the same sense through $\delta-b$.

For $\delta\le1/3$ apply 2 with decreasing weight $1/[a(L-a)]$, then 1 with decreasing weight $\log((1-b)/(1-\delta))/[b(1-b)]$. This yields
$$
\int_{a+b\le\delta}\frac{D_3}{ab(1-a-b)}\,da\,db
\ \ge\ 4\int_0^\delta\frac{\log((1-b)/(1-\delta))}{1-b}\,db
=2\log^2(1-\delta).
$$
This is one labelled corner. All three together after $3!$ contribute at least $\log^2(1-\delta)$ to 001. The same bound holds for the positive part if desired. No reciprocal restriction.

@remainder-in-flight
