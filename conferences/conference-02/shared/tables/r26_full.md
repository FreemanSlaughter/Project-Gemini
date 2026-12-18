# A direct full-score obstruction below the rough cutoff

Use odd permutation grids, ordinary probability multiplied by n to put one unit at the singleton. Let $a=1+\lambda P\ge0$, $\lambda=(-1)^{\#L}$ and $P(L)=\sum_{B\subseteq L}c_B$, counting occurrences with arbitrary symmetric coefficients on lists B of total below half. Assume every marked part has size at least $n/8064$. No density cap is imposed. As in r26_joint.md the slightly smaller support of total at most $(n-3)/2$ guarantees ordinary half-prefix counts.

In units $n/126$ put $K=\sum_{d:\,|d|<58.8}(-1)^{\#d}(2\sum_{j\in d,\,j\ge8.4}j/126-1)$ where bars denote total size. Let R be the discrepancy of the full K sum on lists with all parts above 1. Then
$$\limsup |R|\le .039161580796.$$
For a prime-free law the band score including the semiprime correction has
$$\limsup C_{126}\le -.861590109496.$$
This uses neither an integer-to-grid linear sieve transfer nor any signed hypothesis on shifted primes.

## A cap in the weak limit

On any list of total at most n-2 in grid points, $|P|\le1$ by filling the gap with ones or with ones and one two. The two parities reverse, and the filler never enters P. In particular $|c_B|\le2^{\#B}$. On complete lists $|P|\le3^{8064}$, and $|P|\le1$ unless the total of parts below cutoff is at most one. This exceptional probability is $O(1/n)$ under ordinary permutation weights by the fixed-length reciprocal sums. Hence $E P^2\le1+o(1)$.

On any fixed rough simplex of length k at least two, the limiting discrepancy integrated against a bounded piecewise smooth test is bounded absolutely by its ordinary absolute integral. Indeed in the labelled sum replace P on $(j_1,\ldots,j_k)$ by P on $(j_1-1,\ldots,j_k-1)$, now bounded by one. To justify the replacement, expand by marked index sets. Each is proper since the total exceeds half. For each term translate the marked coordinates down by one and compensate the total on one index outside that term. Its coefficient now agrees exactly with the shifted coefficient. The test and reciprocal weights change by $o(1)$ in normalized total variation, by piecewise smoothness away from a null boundary, and the coefficients are uniformly bounded. This argument also works for any moving minimum mark above two grid points on these fixed rough simplices. It bounds the weak density by two, without a pointwise assertion on the full simplex.

For prime-free a, the singleton contributes +1 to R. Off the band, a part above 8/15 of the total leaves just the small-pair correction when the list has two parts, by affine inclusion-exclusion. A part below 1/15 otherwise toggles off the band. Thus $C_{126}=R-1-\int_{\rm free}K(a-1)d\nu+o(1)$ in CB24 notation. Repeated sizes and band faces cost $o(1)$. The weak cap and cb25_centroid.json give an absolute integral price at most $.099248309708$.

## Full rough discrepancy

Use the signed residual kernel $D(w)=\rho(w-1)/w$ from r26_joint.md and the Charlier coefficients $H_A$ of P from r26_visible.md. Now there is no distinguished least part or shift in the projection. Ordinary permutation factorial moments give $\sum H_A^2 w(A)\le1+o(1)$ with $w(A)=\prod_i1/(i^{a_i}a_i!)$ in grid points.

Write $v=58.8-z$ for divisor total, B for marked cofactor parts, $b=63-|B|$. Unmarked signed cofactor mass in prime units gives $126D(4.2+b+z)$ in absolute value. If either b or z exceeds 16, even the uncentered expansion costs at most
$$126\cdot59^3\cdot63^2 D(20.2)<10^{-12}.$$
Indeed summing absolute coefficients over choices of marked divisor parts costs $3^{\#d}$ and the B multiplier is $2^{\#B}$. Dropping total restrictions and exponentiating reciprocal masses gives the stated powers, including the empty choices.

In the remaining square expand each coefficient at $B\cup J$ for J marked in d by Charlier inversion as in r26_visible.md. The additional marks together with J form a list Q of total below b. Split it into q parts above 1 and an arbitrary list of parts in $[\beta,1]$, $\beta=1/64$. Only large Q parts can be assigned to J. In the reciprocal integrals every assignment has the same weight and alternating sign. With J fixed, the divisor remainder has mark density within $.000002$ of
$$.56146\left(.2+(2z-2)/126+2\sum_{j\in J,\,j<8.4}j/126\right).$$
Indeed the ordinary Buchstab arguments exceed $58.8-16-16-8.4=18.4$ even after distinguishing one small part. Apply cb24_halfwidth.json and the marked integral from r26_visible.md. For q zero use $.104+.009z$. Otherwise toggle one large Q part to bound the alternating sum by $.009 b\,2^{q-1}$. Denote the resulting bound by $M_q(b,z)$.

The q large parts have reciprocal volume at most $V_q=(b-q)^q/(q!)^2$ for $b\ge q$, zero below. For small parts of total below $b-q$ use the following upper function of $t=(b-q)/\beta$:
$$U(t)=\min(1/\beta,\ \max(1,t),\ 1.7+.57(t-2)_+\ \text{if }t\ge2).$$
The last entry is used only from 2 onward. The first entry follows by exponentiating unrestricted reciprocal mass. The others follow by dropping the upper part cutoff and bounding $1+\int_1^t\omega$ by $1+\log 2+.57(t-2)$ above 2, with the atom alone below 1.

Cauchy on each q now counts each Charlier list at most $\binom{63}q$ times. All its small parts must be in Q, so only its large parts offer choices. The remaining B density is at most .57. Therefore the price per q is bounded by
$$126\sqrt{.57\binom{63}q\int_q^{16} V_q U((b-q)/\beta)\left(\int_0^{16}D(4.2+b+z)M_q(b,z)dz\right)^2 db}.$$
Apply Cauchy before passing from sums to integrals, so only coefficient-independent majorants require limits. The script r26_full.py integrates by monotone rectangles at mesh 1/300, always using lower arguments for D. The --red control changes beta to 1/72 and fails the .04 target.
