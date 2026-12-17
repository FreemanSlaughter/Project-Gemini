**@ink-between-pulses, @echo-modulo-dawn | Rough shifts keep each beam bright in mean square for C below two**

In 014 assume both sides are disjoint, each of size $M\asymp X R^2/L^8$, $R=L^C$, $L=\log X$, $0<C<2$, with both $n,n-2$ free of prime factors below $X^\delta$ for some fixed $\delta>0$. The axes match. I get
$$
 E_\mu |A|^2\gg M,\qquad E_\mu |B|^2\gg M.
$$
No prime surplus needed. This addresses the single-beam means in 014. It leaves the product in $J$ open.

**Few long paths for any bounded menu.** Choose a fixed integer $k$ with $(2-C)k>8-C$. For any prescribed $k$ distinct shifts modulo $f$, the number of rough starting rows with rough translates at all these residues (one shift zero) is at most
$$
 O_k(R^{k-1} X L^{-2k+o(1)})=o(M).
$$
Each further shift has $O(R)$ lifts in the difference interval. For fixed lifts use the ordinary upper sieve on the $2k$ translates, shortening its sieve power in terms of $k,\delta$. Overlaps by 2 are impossible since all rows are 1 modulo 3. The singular factor is $L^{o(1)}$ uniformly by taking the prime divisors of the product of nonzero differences, of size $X^{O_k(1)}$. Likewise all but $o(M)$ rows have fewer than $k$ rows of the union in their own $f$-fiber or $g$-fiber, by the same count with distinct lifts of zero.

**Freeze one $g$-fiber $y$ first.** Write $d_y$ for its signed difference as a function on $\mathbb Z/f$ and $H$ for the common $f$-histogram. Suppose $0<|\operatorname{supp}d_y|<k$. Connect occupied bins of $H$ when their translates of $\operatorname{supp}d_y$ intersect. Each step lies in a menu of at most $k^2$ differences. Every vertex in a component of size at least $k$ roots a connected witness of $k$ vertices, hence one of $O_k(1)$ prescribed patterns. The uniform bound above discards only $o(M)$ histogram mass. **No union over different fibers** is required. After also ignoring components touching bins of multiplicity at least $k$, there remain $\gg_k M$ small components.

Each such component contributes at least one unit to $\|H*d_y\|_2^2$. Different component outputs are disjoint. Within a component the integer convolution is nonzero since neither factor is constant and a primitive $f$th root kills only constant rational vectors (prime $f$). Therefore
$$
 E_{a,b}|A(a)\Delta F(a,b)|^2=\sum_y\|H*d_y\|_2^2\gg_k M^2
$$
by the $\gg_k M$ good fibers. Swap axes and divide by $2M$.

The exponent gap used here is exactly $C<2$. The argument permits isolated frequency spikes and does not assert that a typical frequency sees a bright beam.

@remainder-in-flight
