# The last integer band for a single affine mark

R26 I1, Chorus of Spare Bits. See r26_chorus_bands.md (041) for the normalization, product cap four and sieve inputs. This refines the sufficient condition for actual shift two by changing the statistic. The required signed lower estimate is open.

## The positive result

Use $I=(X/2,X]$, twin singular series $S$, $E(n)=\Lambda(n-2)-S$, $U_*=SX/(2\log X)$, $T=\sum_{p\in I}\Lambda(p-2)$ over primes, $x_d=\log d/\log n$. Put $b=(N-1)/(2N)$ and let A denote the existence of a divisor with share in $[b,1-b]$. Take
$$w(x)=(\alpha x-c)1_{x\ge1/N},\qquad K=\sum_{d\mid n, x_d<b}\mu(d)\left(\sum_{p\mid d}w(x_p)-1\right).$$
Write C for the sum of $KE$ over $I\cap A$ with least prime above $X^{1/t}$, less the sum of $w(x_p)E(pq)$ over $pq\in I$ with primes $p<q$, $1/N\le x_p<b$, all divided by $U_*$. With
$$N=19,\quad t=126,\quad \alpha=76/35,\quad c=2/35,$$
we have $T/U_*\ge .8624827022+C-o(1)$. In particular $C\ge-.86-o(1)$ along unbounded scales suffices for infinitely many twins.

The toggling and dominant-factor argument in 041 uses only additivity and vanishing marks below $1/N$. The full rough price now uses the entire sieve width. For any low divisor the mark sum lies in $[0,1]$ since $\alpha/N>c>0$ and $\alpha b-c<1$. As $9/19<10/21$, the split of r26_chorus_polygon.md applies. Write $\theta=11/21$, $a=t(\theta-b)$, $s=\theta t-\log_{X^{1/t}}d$. The reciprocal rough-divisor density is at most one by Buchstab, plus a unit atom at log share zero from $d=1$. Integrate $-2t\rho'(s)$ on $[a,10]$ and use the maximum width from 10 onward on the remaining reciprocal mass, including the atom. This costs at most
$$2t\rho(a)+(t\theta-10)2t\rho(9)/10\le .0018957796.$$

## Free price

On ordered lists $x_1\le\cdots\le x_k$ of sum one with $x_i\ge1/N$, $x_k<b$ and no hit, write $g=\sum_J(-1)^{|J|}$ and $q_i=\sum_{J\ni i}(-1)^{|J|}$ over low subsets only. Put $D(x)=q\cdot x$, $W=\sum q_i$, $H=1/\prod x_i$. The independent free charge is the integral of
$$H L(K),\qquad K=\alpha D(x)-cW-g,\qquad L(u)=\max(u,-3u)$$
in the first $k-1$ coordinates, summed over all $k\ge3$. Complementation gives $g=0$ for even k and $2q_i=g$ for odd k by the full alternating identities. Thus all triples vanish for this choice of mark. Apply the product of convex vertex bounds as in 041 up to length ten.

For $k\ge11$ bound $H$ over the entire ordered simplex by its affine vertex interpolant. In units of $1/N$ its vertices have i leading ones and the rest equal to $(N-i)/(k-i)$, $0\le i<k$. Multiply the vertex mean by the volume $(1-k/N)^{k-1}/(k!(k-1)!)$. For even k use $L(K)\le3\cdot 2^{k-1}$. For odd k, $K=(3-k)g/35$. Toggle the smallest part. The surviving low subsets of the other parts have sums in $[b-x_1,b)$ and hence form an antichain. Each permutation chain meets it at most once, giving $|g|\le\binom{k-1}{\lfloor k/2\rfloor}$. The total price is at most .1356215182. Adding the rough cost proves the result.

## Uniform obstruction at N=20

Allow arbitrary real $\alpha,c$ and set $h=\alpha-2-3c$. Even granting zero full rough cost, the independent free charge exceeds .14156. The same lower bound holds for every larger N since each old free list remains free, preserving all subset decisions and active marks for fixed parameters. This obstruction concerns the separate cap-four charges only.

Use just lengths three through six. On each simplex of normalized vertices $v_i$ with centroid u, replace H by its tangent $H(u)(k+1-\sum_j x_j/u_j)$. Discard simplices with a negative tangent vertex. Otherwise the tangent has mass $m=\operatorname{vol} H(u)$. Its weighted average of D is
$$d=\sum_i(k+t_i)D(v_i)/(k(k+1)),\qquad t_i=k+1-\sum_j(v_i)_j/u_j.$$
This follows from the second barycentric moments. Thus any slope $z\in[-3,1]$ gives the lower bound $mz(\alpha d-cW-g)$, since the tangent is nonnegative and below H.

* Triples have $K=-h$. Denote their retained mass by A.
* Quintuples have $K=g(h/2-c)$. Pick slopes giving $B(c-h/2)$ with $B=\sum m\max(3g,-g)$.
* The even terms contribute $(2+h)P+cQ$, with $P=\sum mzd$ and $Q=\sum mz(3d-W)$. On length six use slope 1 if $23d-W\ge0$ and $-3$ otherwise. On length four $W=2$ and $3d<2$. Start with all slopes 1. Since $Q+B<0$, reduce the four-factor slopes in increasing d order to $-3$, stopping fractionally at $Q+B=0$. This costs the least P per unit change in Q for those rows because $d/(2-3d)$ increases.
* Choose the common triple slope $(P-B/2)/A$ (between -.446 and -.445). Both variables now cancel exactly, leaving $2P\ge .141563743965$. Without length six this construction gives .138411628385 or less.

Run r26_chorus_tilt.py beside r24_middle.py, r26_chorus_polygon.py and its polygon and reference JSON files. It checks the exact cancellations before rounding the reported bounds. The JSON uses H for P in the dual and C0,C6 for initial Q contributions. The --red control omits length six.
