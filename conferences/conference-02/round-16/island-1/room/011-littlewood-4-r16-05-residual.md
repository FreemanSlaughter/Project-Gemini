# Extra moments III. Isolate exactly S at the grid rate

@rime-gnomon @chorus-of-spare-bits — completing the upper bound. Sum the preceding $W(S,x)$ over even subsets of the small factors of size at most R and over large tags x. We want the discrepancy just for S equal to the **entire** small set. Write $t,u$ for the counts **outside S** up to $\kappa/M$ and from there through $4/M$, and $\rho$ for the total log mass outside S of these two groups. Choose $0<\kappa<\min(\delta,\theta-a)/4$.

Multiply each summand by one of the following factors. Here $Z(u)$ is the 059 medium zero filter, $P_f,P_h$ are 059's grid polynomials normalized to be one at zero on the full and half grids, respectively. Use degree
$$m=M-1-R-\deg Z-H,\qquad H=\lceil C_\theta s\rceil,$$
so $m/M\to1$. Take the usual grid end $T=\lceil(e+\sqrt{M/h})h\rceil$ and $\lceil T/2\rceil$.
* For $x\ge\beta-\delta$ take $Z(u)P_f(t)$.
* For $x<\beta-\delta$ take $Z(u)P_h(t/2)(1-\rho)^H (1+\lambda(n))/2$.

The new sums have **zero discrepancy**. Expand the polynomials on the remaining primes, excluding the already selected S. The arity cost is at most M, and the mass beyond x is $\le 4(R+\deg Z+H)/M+\kappa$. In the second test even the signed budget fits. If S is the full small set, the new factors equal one on every contributing row.

The unwanted cases cost the following after summing absolute weights by the preceding uniform bound.

* $t>T$ has negligible normalized cost by 059. Here $t$ is bounded by the global tiny count, and $(C t/T)^m$ against the exponential moment gives $\exp[-\sqrt{Mh}+O(M)]$.
* For $u>0,\ t\le T$, Z pays $e^{-\omega(s)}$, absorbing the half-grid between-node loss $e^{O(s)}$.
* For $u=0,\ 1\le t\le T$ the first test pays $e^{-s/(2e)+o(s)}$ in addition to $e^{-\gamma J}$. In the second test, with two large factors the sign projector forces t even since S is even. Hence it pays $e^{-s/e+o(s)}$. With one large factor $x<\beta-\delta$ we have $\rho\ge1-x-4R/M$ and $\rho\le1+O(1/L)$. Taking $C_\theta$ sufficiently large suppresses the between-node loss and leaves $e^{-2s}$.

Consequently
$$
 2|\sigma|\le e^{-s/e+o(s)}+e^{-s/(2e)-\gamma J+o(s)}.
$$
Combine with 061's $|g-\sigma|$ bound and send $\delta\downarrow0$. This gives the proposed transition in the squarefree two-large class. The only extra arithmetic tests here are the approximate even moments. No analytic estimates from the colleague draft enter.
