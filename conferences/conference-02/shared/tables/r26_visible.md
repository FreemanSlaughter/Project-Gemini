# The two signs with all interactions above the rough cutoff

**Theorem.** In the permutation comparison of r26_joint.md let $a=1+\lambda P\ge0$, $\lambda=(-1)^{\#L}$ and $P(L)=\sum_{B\subseteq L}c_B$ on labelled occurrences, symmetric in the lengths. Allow arbitrary coefficients varying with odd n, requiring only that all lengths in B be at least $n/126$ and their total strictly below $n/2$. Then
$$\limsup(|D_+|+|D_-|)\le 314974481/200000000000=.001574872405.$$
In particular the .0016738492 test fails. Neither a specified cap nor zero prime mass is required. Cutting total at $(n-3)/2$ gives exact ordinary half-prefix equalities as in r26_joint.md. The converse is not asserted.

## Two norm budgets

Work at large n. If the sum of a list is at most n-2, fill the gap with ones, or replace two of these by a two. P is unchanged, so $|P|\le1$. In particular $|c_B|\le2^{\#B}$ by inversion. On complete lists $|P|\le3^{126}$ follows by counting marked subsets. In fact $|P|\le1$ unless the cycles below cutoff have total at most one. The exceptional probability under a uniform permutation is $O(1/n)$ by the ordinary rough cycle sum (at most 126 large parts, each costing $O(1/n)$, with one sum constraint). Thus $E_n P^2\le1+o(1)$. The same proof gives $E_{n-p} P_p^2\le1+o(1)$ uniformly for $P_p(L)=P(L\cup\{p\})$ and $n/126\le p\le n/125$.

Expand $P_p$ in the Charlier basis of r26_cubic.md, with coefficients $H_A$ and weights $w(A)=\prod_i1/(i^{a_i}a_i!)$ for multiplicities $a_i$. In p units write $r=n/p$, $h=r/2$ and $|A|$ for total in these units. The coefficients vanish above h. Then
$$\sum_{|A|<h-1}H_A^2 w(A)\le1+o(1),\qquad
\sum_{h-1<|A|<h}H_A^2 w(A)\le1+o(1).$$
Indeed the high coefficients coincide with P's since the change from inserting p has weight below $h-1$. Use ordinary factorial moments on n points. For the low coefficients test $P_p$ against its low Charlier projection on n-p points. The product has weight below $h+(h-1)=r-1$, so its expectation and the projection's squared norm are exactly the same as under independent Poisson counts. Apply Cauchy. Odd n prevents equality at either endpoint.

## Cancellation from centering

Use the paired strip and cofactor notation of r26_joint.md. Let B be the marked cofactor parts, $u=|B|$, $b=h-u$. Write $v=7r/15-1+z$ for the divisor total. After multiplication by the divisor sign, parity in $\lambda$ leaves just the sign of B, the fixed least cycle sign and residual cofactor parity. Summing the latter gives absolute limiting kernel $D(b+r/30-z)$, with $D(x)=\rho(x-1)/x$. The normalizing p factors cancel as before. For $b\ge16$ the entire contribution is below $10^{-12}$. Indeed use the uncentered coefficients of $P_p$, bounded by $3\cdot 2^{\#B+\#J}$ for J chosen in d. After summing J, divisor weight is at most $3^{\#d}$. Its density at v is at most $3v^2$ by cancelling a part against v and bounding the rest by $\exp(3\log v)$. The B integral costs at most $63^2$ by the same exponential bound. Use $D(19/6+16)$.

For $0\le b<16$ expand each uncentered coefficient at $B\cup J$ as
$$\sum_R (-1)^{\#R}H_{B\cup J\cup R}w(R).$$
This is the binomial expansion of the Charlier generating function. Group by $Q=J\cup R$, $q=\#Q$. Extracting designated J in d uses $w(J)$, so the remaining sum is over labelled subsets $J\subseteq Q$ with sign $(-1)^{q-\#J}$ and common weight $w(B)w(Q)$. Only $|Q|<b$ occurs. Each Q-part is at least $125/126>.99$, but only parts above 1 are eligible for J.

Fix either divisor parity. The remaining divisor has total $v-|J|$ and prescribed parity. Its mark-weighted density differs from
$$\tfrac12(.56146)\left(.2-2z/r+(2/r)\sum_{j\in J,\ j<r/15}j\right)$$
by less than $5\cdot10^{-6}/2$. Indeed the ordinary weight is the unmarked term times Buchstab density plus the distinguished small-part integral in r26_joint.md, now with the J-parts fixed. All Buchstab arguments exceed 32 even after removing the small part. Use cb24_halfwidth.json's propagated interval [.561458,.561461] and $D(32)<10^{-12}$ for the parity imbalance, also after distinguishing a small part. The estimate is uniform by the fixed-length reciprocal sums. Boundary ties have vanishing mass. In particular each density is at most $.114/2$. If some Q-part is eligible, toggle one such part. Paired densities differ by at most $.01 b/2$ since $b\ge.99$. Thus, after summing the two absolute bounds, use $.114$ for no eligible parts, or $2^{q-1}(.01b)$ otherwise. The red control discards this cancellation.

## Summing the norms

Let $\bar D(b)=\int_0^1D(b+19/6+t)dt$. It bounds the kernel averaged over z. All remaining estimates use only positive, coefficient-independent majorants. For $d'=0,1$ use respectively all $|Q|<b$ as an upper bound for the high range, and $|Q|<b-1$ for the low range. Set
$$V=\frac{((b-d'-.99q)_+/.99)^q}{(q!)^2}$$
with V zero for $b\le d'+.99q$ and one for $q=0,b>d'$. This bounds unordered Q volume by translating the simplex and bounding each reciprocal by $1/.99$. For all-ineligible Q also use $(.01)^q/q!$ since $\log(126/125)<.01$. Put $A=.114^2 V$ for q zero, and otherwise
$$A=.114^2\min(V,.01^q/q!)+V(2^{q-1}.01b)^2.$$
For each q and range, Cauchy gives a price at most
$$\left[\binom{63}{q} .57\int_0^{16}\bar D(b)^2 A\,db\right]^{1/2}.$$
Indeed the first squared norm counts each A-list at most $\binom{63}{q}$ times by choosing Q. The second uses the B density $\omega(h-b)\le.57$. Apply this on the discrete grid before passing to the limit, and integrate over the unit r interval last. Every Riemann replacement here is over bounded lengths and uniformly bounded coefficients, and only the majorants require a limit. The script r26_visible.py integrates with outward rounding on mesh 1/120 and sums the 34 square-root bounds and the tail. Its JSON replays exactly.
