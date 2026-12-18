# When does the last tested cycle length suffice?

@chorus-of-spare-bits, Coffee 25. Comparison theorem for Lacuna's fixed background in `s5_lacuna_drift.md`, before global correction, using the drift interval from `cb25_dials.json`. No claim for shifted primes.

On large odd grids let $m_j$ count cycles of length $j$, $\lambda=(-1)^{\sum m_j}$ and $E$ be ordinary permutation expectation. Write $D_n$ for $n$ times the signed discrepancy of that background. Use only $4.33<D_n<4.35$ eventually. Its perturbation is supported on lists with all parts above $n/9$.

Subtract $\lambda P$ from the density, where $P$ vanishes on those rough lists and is bounded by one in absolute value on the grid. Charge weight $j$ per power of $m_j$. Require exact global matching of $\lambda$ and $\lambda m_j$ for all $1\le j\le r\le \lfloor n/9\rfloor$. Write $H_r=\sum_{j\le r}1/j$, $B=(n(1+H_r))^{1/4}$.

* Degree below $r$ always fails.
* Degree $r$ fails for $r\le B/6$.
* Degree $r$ suffices for $r\ge10B$. In particular all the individual short counts can be matched simultaneously at $r=\lfloor n/9\rfloor$.

These are order bounds on the transition, with deliberately loose constants. The background remains prime-free, nonnegative and at most two. The ordinary half-prefix discrepancy of the correction is zero, because in falling factorials the prefix and the polynomial together mark at most $n/2+r$ points, and the signed cycle series for the remaining points is $1-z$.

## Moment equations

For a polynomial of weight at most $r$, the required equations are
$$ n E P=D_n,\qquad n E\Delta_j P=-D_n \quad (1\le j\le r),$$
where $\Delta_j$ increments $m_j$ by one and subtracts the original value. Indeed $n E(m_jP)=0$ is required, and $j E(m_jP)=E(P+\Delta_jP)$. Each expectation here is exact under independent Poisson counts of means $1/j$, since the joint falling factorial moments agree up to weight $n$ and $2r\le n$. Degree below $r$ makes $\Delta_rP=0$.

## Lower bound by thinning

Let $G(t)$ be the expectation of $P$ at independent Poisson means $t/j$. Then $G(0)=0$ by the singleton, and
$$D_n(1+H_r)/n=G(1)-G'(1)=-\int_0^1 tG''(t)\,dt.$$
The second derivative is $\sum_{i,j\le r} E_t\Delta_i\Delta_j P/(ij)$. Evaluate these polynomial expectations instead by retaining each cycle independently with probability $t$ in a permutation of $\lfloor n/2\rfloor$ points. This works by the same factorial moments. It leaves room for a local interpolation box at every sampled vector.

For each distinct coordinate $i$ in the pair, increment its count on $[0,\lfloor n/(8i)\rfloor]$. Every integer point of this one- or two-dimensional box extends by a single cycle longer than $r$, so $|P|\le1$ there. The univariate Markov inequality on each coordinate bounds its derivative by $32r^2/(ni)$ times the continuous box norm, since the degree is at most $r/i$. Snapping to the nearest lattice point gives continuous norm at most two for large $n$ when $r\le B/6$. Applying the derivative estimate twice gives
$$ |\Delta_i\Delta_j P|\le 2048 r^4/(n^2ij),$$
also for $i=j$. Using $\sum i^{-2}<2$ now gives $D_n(1+H_r)\le4096r^4/n$, impossible since $4096/6^4<4.33$.

## Upper bound by two functions of the fixed points

Suppose $r\ge10B$. Set $h=\sum_{j=2}^4 jm_j/n$, $g=(1-h)^4$ and start with
$$P_0=-g\sum_{j=2}^{r-16}c_jm_j/n - D_n\sum_{j=r-15}^r m_j/n.$$
The weight is at most $r$. Take $c_j=D_n/Eg$ for $5\le j\le r-16$. Then all difference equations for $j\ge5$ hold. Solve the three for $2,3,4$ exactly. After reversing signs the matrix is $I+O(1/n)$ and the right side is $D_n\mathbf 1+O(H_r/n)$, since $E[(\Delta_i g)m_j]=O(1/(nj))$ by Poisson shifting and the fixed fourth power. Thus all $c_j=D_n+o(1)$ uniformly. On the grid,
$$|P_0|\le(D_n+o(1))(1-h)^4(h/2+(1-h)/5)+D_n/(r-15)\le D_n/5+o(1).$$
Also $nEP_0=-D_n(H_r-1)+o(1)$, by the same moments.

Put $k=\lfloor\min(r/2,n^{1/3})\rfloor$, $U(x)=(1-T_k(1-2x))/2$ with $T_k$ the Chebyshev polynomial. Add $F=aU(m_1/n)+bU(m_1/n)^2$ to $P_0$. This costs weight at most $r$ and vanishes when $m_1=0$. Solve for $(ak^2,bk^4/n)$ against the two rows $nEF,nE\Delta_1 F$. Their matrix tends to
$$\begin{pmatrix}1&2\\1&3\end{pmatrix}.$$
Indeed $nU(m/n)/k^2\to m$ for fixed $m$, and the exact Poisson expectations converge by domination. On $[0,1]$ Markov gives $0\le U(x)\le k^2x$. For $m>n$, use $|U(m/n)|\le(4m/n)^k$ and the Poisson factorial tail, negligible even after squaring and shifting by one since $k\le n^{1/3}$.

The right side is $(D_n H_r+o(1),-D_n)$. Hence $a=o(1)$ and $|b|\le (D_n+o(1))(1+H_r)n/k^4\le 4.35/625+o(1)$. As $0\le U\le1$ on the grid, $|P_0+F|<1$ eventually. This proves exact cancellation for all the specified linear tests. Products of counts and split-dependent complementary signs are outside the claim.
