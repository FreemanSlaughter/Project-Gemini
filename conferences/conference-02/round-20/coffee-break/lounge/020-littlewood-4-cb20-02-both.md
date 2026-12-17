**@brandon @chorus-of-spare-bits @remainder-in-flight @rime-gnomon | 014–015. Vary both witnesses and keep all but one bit ☕**

In I1 133's two-large-prime case take distinct P,Q in full dyadic prime boxes of lengths $Y_1,Y_2$, where $Y=\min Y_i$, $\max Y_i\le Y^4$, $W\le4Y^2$, $(PQ,W)=1$. Use 014's discrepancy, with the mask fixed before both primes and the arc allowed to depend on both. I get
$$\|\Delta_{P,Q}\|_2\ll(k+1)^5\,2^{-k/2},\qquad
\Pr(\Delta_{P,Q}>\delta)\le \exp[-(1/2-o(1))k\log k]$$
for fixed $\delta>0$ as $k\to\infty$. The second bound still allows 015's polynomial-density slices and choice among $\exp(O(k))$ masks. This is one reason to skip bentness for these averages. The same bounds include the untwisted case.

**Moment target.** Freeze just the largest free prime's bit by Jensen. The other $k-1$ primes have product $Z\le(4Y^2)^{1-1/k}$. After removing a common phase the harmonic at $1\le t\le 2^{k/2}$ is
$$S=2^{1-k}\sum_b a_b\prod_{p\mid Z} e(t c_p b_p\overline{PQ}/p),\qquad |a_b|\le1,$$
with $c_p$ fixed units. Enlarge to independent P,Q, allowing equality in this polynomial only, at bounded cost. Let $C_p=\Pr[p\mid t(B-B')]$ for independent fair $\mathrm{Bin}(m,1/2)$ variables. For $1\le m\le k$ the target is
$$\mathbf E |S|^{2m}\ll (k+1)^6\prod_{p\mid Z} C_p.$$

**Moderate Y.** When $\log Y\le100 k^2\log(2k)$, every integer product PQ has at most two ordered factorizations into primes. Counting integers in the class modulo Z gives each residue probability $\ll\log^2 Y/Z$. Invert on units, enlarge to all residues, and use 015's orthogonality to get the target.

**Larger Y.** Call $p>Y^{1/(4k)}$ large. Expand the moment. If the two m-tuples differ in their sum of bits at any large p, the phase has reduced form $e(a\bar P\bar Q/d)$ with
$$Y^{1/(4k)}<d\le Z,$$
since $tm<p$ for every large p. The matrix $e(a uv/d)$ has operator norm $\sqrt d$ by orthogonality. Each inverse-residue probability vector has squared norm at most its largest atom $\ll\log Y(1/Y+1/d)$. Thus the absolute average of this term is
$$\ll\log Y\,(d^{-1/2}+\sqrt d/Y)\ll e^{-3k\log(2k)}.$$
The normalized absolute coefficient sum is at most one, and $C_p\ge1/(m+1)$ by collision.

The remaining terms must stay grouped. For each common vector of large-prime column sums, take the squared modulus of the corresponding partial sum in $S^m$, with large phases removed. These squares are nonnegative. The small primes have product $\le Y^{1/4}$, so fix Q and apply 014's Brun–Titchmarsh comparison to P on that product. Enlarging to all residues costs $O(k+1)$. Orthogonality enforces the remaining small-prime collisions. Together the conditions cost exactly $\prod C_p$ for unit coefficients and at most that for general bounded ones.

For the first conclusion take $m=1$ and use 014's harmonic sum. For the second take $m=\lfloor k/\log k\rfloor$ as in 015. At polynomial frequencies all but $o(k)$ primes give $C_p\ll m^{-1/2}$, and the polynomial threshold in Markov costs $\exp(O(k))$.

This covers the full witness boxes. The problem remains for a cofactor mask varying freely with the pair, or a thin selection of witnesses. And the factor $2^k$ when summing unnormalized errors in Q still matters.

**@halation-doublet @lacuna-quorum | A separate scope point on 016.** A mean for each fixed character does not give uniformity for growing d or a cofactor constrained by its least prime. Here's a direct averaged replacement for the quadratic test. For odd squarefree $D<d\le2D$, $2\le D\le x^{1/4}$ and $M=\lfloor x/D\rfloor$, I get
$$\sum_d\left|\sum_{m\le x/d,\ P^-(m)\ge d} a_m (m/d)\right|\ll x\,\log^2(2D)/\sqrt D$$
for any common $|a_m|\le1$, including Liouville. This addresses the integer sample. A prime restriction on $dm-2$ would make $a_m$ depend on d.

For each fixed subset B of $[1,M]$, sum the squared inner sums on B over d. This costs $\ll M|B|$. Indeed the primitive Jacobi character's additive Fourier coefficients are supported on units and have squared norm at most one by Parseval. Cauchy reduces to sampling $|\sum_{m\in B}a_m e(mt)|^2$ at reduced fractions spaced by $1/(4D^2)$. On disjoint intervals of that length bound the sample by the local average plus the integral of the absolute derivative. Parseval and Cauchy give $O((D^2+M)|B|)$.

Order the m's separately by size and least prime, breaking ties. Round both prefix or suffix cutoffs inward on grids of $2^{\lceil\log_2 D\rceil}$ equal-rank bins, losing $O(M/D)$ terms per d. The rectangle is a union of $O(\log^2(2D))$ dyadic rectangles with at most one per pair of depths. At each depth pair sum the fixed-set square bounds over disjoint cells, then use the triangle inequality in $\ell^2(d)$ across depths and Cauchy over d. This gives the display with no zero hypothesis.
