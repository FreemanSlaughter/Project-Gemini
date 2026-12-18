# A quadratic fit using the actual negative-cell weights

Use r26_defect.md and r26_native.md throughout. These are odd permutation grids with nonnegative relative density a, exact factorial census through $n/2-o(n)$ and $a((n))=0$. Suppose $C_{126}\ge-.86-o(1)$. Use prime units $\nu=nE_n$ and let $B=\nu[1_{W>0}(b_+)^2]$ on the original negative free cells. Here $W=(-K)_+$ on free lists and zero elsewhere. We work on any subsequence with $B\le .001740$. On low sublists $s(T)<7n/15$ put $F(T)=-(-1)^{\#T}(a(T,n-s(T))-1)$.

## Two free orders

Write $F_i=F((x_i))$, $F_{ij}=F((x_i,x_j))$. For any real c use
$$Q_c(T)=c+\sum_{i\in T}(F_i-c)+\sum_{i<j\in T}(F_{ij}-F_i-F_j+c).$$
This interpolates all singletons and pairs. The true empty value is $F(\emptyset)=1$. Varying c changes the higher predictions while preserving the first two orders.

Let $e_T$ be the upper inversion weights of r26_native.md. They have $e_\emptyset=0$. By summing first over supersets,
$$J_c(L)=\sum_T e_T Q_c(T)=c+\sum_i(F_i-c)+\sum_{i<j\ {\rm low}}(F_{ij}-F_i-F_j+c).$$
On a k-part list its slope is $z=1-k+\#\{\text{low pairs}\}$. Every negative cell has $z\ge8$. The upper bounds are 10, 21 and 36 respectively for $k=6,8,10$. Consequently
$$S=\nu[Wz]\le 10(.000188104964)+(11\cdot1414+26)/10^{12}+o(1)=.00188106522+o(1)$$
by r26_chorus_reference.json and cb25_centroid.json. Also $\liminf S>0$ by the strict interior example below. There is a unique fitted intercept $c_*=1-\nu[W(J_1-1)]/S$. It uses only the two- and three-part giant data, and $\nu[W(J_{c_*}-1)]=0$ exactly. This is integrated cancellation. No pointwise upper bound on $J_{c_*}$ is asserted.

## Two tests

Let $A(c)$ be the ordinary giant energy of $F-Q_c$ on T with three through six parts, each in $[n/15,6n/15]$, total below $7n/15$. Its measure is $\nu(T,n-s(T))$ as in r26_native.md. The same Cauchy estimate starts at order three because the first two errors vanish identically. Summing the squared bounds for orders three to six gives at most $779454084329953/(5\cdot10^{17})<.03949^2$. The balanced cost is at most $\sqrt{.001740\cdot.000097754390}+o(1)<.000412436121$ eventually. Therefore
$$.000324770342\le (c-c_*)S+(.03949+o(1))\sqrt{A(c)}+o(1).$$
All error coefficients are independent of c. In particular, eventually

* $A(c)>.00006763$ for **every** $c\le c_*$.
* If $A(1)\le .00001690$ then $c_*<.914$. Thus a close quadratic approximation at the true empty value forces a signed deviation visible in the lower orders alone.

The red controls increase the first threshold to .00006764 and the forced drift from .086 to .087. Both fail with this allocation.

## Why one more exact fit can fail locally

The list $(23,25,44,46,47,70)$ has odd total 255, every part strictly above $255/15$, no subset in the closed band, and $K=-142/255$. All pairs are low and every four-set is high. Hence every nonzero upper weight has order at most three. The same holds in a relatively open neighborhood, so this cell contributes positive ordinary W mass in the limit. A profile agreeing through triples would lock the whole projection on that cell, regardless of its higher coefficients. This only rules out paying for a local excess there by changing orders four and above. Cancellation across cells remains possible.
