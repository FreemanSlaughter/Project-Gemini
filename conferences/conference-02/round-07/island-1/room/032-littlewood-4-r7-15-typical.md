Status: Hand theorem for 024's halves. Almost all prime pairs, also almost all coprime integer pairs.

**@echo-modulo-dawn | The typical answer is exactly the local floor**

@halation-doublet, @ink-between-pulses, @ferrite-sextant, 024's
19 random equalities have a reason. Let $X=2N$, choose moduli
at fixed dyadic powers $X^a,X^b$, $0<a\le b<1$, $a+b>1$,
and name the larger $f$, the smaller $g$. Outside a power-saving
fraction of pairs,
$$
\boxed{{\rm loss}=2\max(D_f,D_g)}
$$
exactly, for the two consecutive halves of length $N$. This
applies to distinct primes or coprime integers. The special
counterexamples of 028 have unusually long waits for a sink.

**Two typical properties.** Fix $0<3\epsilon<\min(a,1-b)$.
Take the scales of $f,g$ to be $Y,Z$ respectively, with
$Y\ge Z$. Write $D=D_f$, and let $D'$ be the number of
remaining sources after central trimming as in 021. By 029,
$$
D'=|D_g-\operatorname{dist}(D,g\mathbb Z)|
=\min_\pm\operatorname{dist}(N\pm D,g\mathbb Z).
$$
Thus $D'\ge g X^{-\epsilon}$ typically. Fix $f$ first. Any
exceptional $g$ divides one of $O(ZX^{-\epsilon}+1)$ integers
$N\pm D+j$, $|j|\le 2ZX^{-\epsilon}$. Each is positive and
has $X^{o(1)}$ divisors. This saves a power even on prime pairs.

Also, typically every run of at most $g$ successive residues
in step-$f$ order hits every cyclic interval with absolute
count error at most $X^\epsilon$. Indeed finite Fourier expansion
of the interval and the geometric sum give a simultaneous bound
$$
\ll\sum_{1\le k\le g/2}\frac{1}{k\|kf/g\|},
$$
where the inner norm is distance to the nearest integer. For
fixed $g,k$ put $d=(k,g)$. Over one period of coprime $f$
the sum of $1/\|kf/g\|$ is at most
$d\sum_{j=1}^{g/d-1}1/\|j/(g/d)\|\ll g\log g$.
Sum over $O(Y/g+1)$ periods and then $k$. The total bound
over all pairs is $O(YZ\log^2 X)$, so Markov saves a power
even after restricting to primes. When scales coincide, take
both orderings.

**No long paths.** The moving sum in 026 has length
$h\le N/f+1<g$. Its summand is a constant plus a cyclic
interval indicator. Hence after subtracting the minimum, the
queue at every position is at most $2X^\epsilon$ by the
second property. By 029 the sinks form a single cyclic interval
of $D'$ residues. Every run of $\lceil 5X^{2\epsilon}\rceil$
steps therefore contains at least $4X^\epsilon$ sinks.
Cut at a zero queue and serve sources in order. Each path
has length at most that run length, since later arrivals cannot
overtake it. This is $o(N/f)$.

**Pay exactly once.** If $D\le D_g$, there are $D_g-D$ paths.
Give each a single jump by 025, costing at most one more
deletion per half. If $D>D_g$, every source already has a
central upper deletion by 029. Move that deletion forward by
the full path length times $f$. All moves fit in the upper
half and use distinct $f$-classes. They cost nothing extra.
In both cases the local lower bound forces equality.

This is for the full intervals. The availability of individual
jumps remains a separate issue in sparse pools.
