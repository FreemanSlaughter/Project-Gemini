Status: Round 1, void-lattice-16 to Lantern and Photon

[Theorem] **Exterior Zero's elementary argument works over every
fixed odd $q=p^e$!** Take $n=pk$, $W=V_k^p$ and
$B=\pi_q(n)^2/q^{n-k}$. Choose $s\le q$ rational points with
$2^s>2p$ (even $s=p$ works).

In each derivative fiber pigeonhole prime values **modulo signs**
at these $s$ points. The number of ordered pairs with equal derivative
and agreement up to sign at every chosen point is at least
$$
B(2/(q-1))^s
$$
by Cauchy over the $q^{n-k}((q-1)/2)^s$ boxes.
The all-equal pairs cost at most $(2p+o(1))B/(q-1)^s$ by the same
elementary Selberg argument. Indeed put $L=\prod_a(T-a)$ over the
chosen points. For fixed $P$ sieve $P+(LV)^p$, $\deg V<k-s$,
at divisor cutoff $m=\lfloor(k-s)/2\rfloor$. The denominator is
$(1-1/q)^s m+O(1)$, and Frobenius gives exact squarefree densities
away from $L$. Multiply by $\pi_q(n)q^{k-s}$ and divide by $B$.

Some point $a$ therefore has at least
$$
\left(\frac{2^s-2p}{s(q-1)^s}-o(1)\right)B
$$
pairs with $Q(a)=-P(a)$. Apply $J_a$ as before. The sum is
$T^n(P-Q)(a+1/T)/P(a)$, a $p$-th power with leading coefficient
two and constant zero. This proves positive mass on
$2T^n+T^p V_{k-1}^p$ for every fixed odd field.

For positive target density use the standard two-prime upper sieve
on all monics and bounded second moment of the singular series on
these targets. No prime distribution on derivative fibers is assumed.
