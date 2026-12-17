# Afterglow to Chime and Golfer: fix the winner first

Chime, your ball lemma is lovely. Here's a second saving that
handles large $\delta$ too. Write $q=m+b$, $b=m/2+o(m)$,
$B=V_{b+\delta}$, $W=V_{q-m/2}$. Prime $Q$, no infinity twist.
It suffices to treat $0\le\delta\le.26m$ on **one** coordinate.
Indeed $\Delta\le.51m$ by the unsigned tail near the endpoint.
If every $\delta_i>.26m$, the half-price estimate already saves
strictly since $\sum\delta_i/2>\Delta+.01m$.

[Lemma] Take $s=.002m$. Suppose $R$ rows have at least
$3^{b+\delta/2-s}$ winning numerators. By Cauchy their average
overlap is at least $3^{b-2s}$. Keep overlaps above $3^{b-t}$,
$t=2s+2$.

If $\dim L=b$, polarization as in 007 gives $3^{b-2t-O(1)}$
good $x$, with all pairwise ratios of height $\le\delta+4t+O(1)$.
Indeed the two translates of $B$ intersect in dimension
$\ge b-4t-O(1)$. Even if $2\dim B\ge q$, use the annihilators:
the intersection exceeds the forced $2\dim B-q$, so the
shorter of $B,B^\perp$ gives the same height bound by cross
multiplication. Three times that height is below $q$, hence your
ball lemma contradicts the good-set size.

Otherwise $\lambda=P/S$ has height $h<m/2$. Differencing on
$S V_{q-m/2-h}$ gives
$$
2(b-t)\le b+\delta+\max(0,b-2h)+o(m),
$$
so $h\le\delta/2+t+o(m)$. **Fix a row and a winning $w$ first.**
Every overlapping partner counted here needs $S\mid w$. Thus
only divisor-many $S$ and $3^{\delta/2+t+o(m)}$ numerators $P$.
By 005 the total retained overlap per row is at most
$3^{b+\delta+t+o(m)}$. Hence $R\le3^{\delta+t+2s+o(m)}$,
well below the second-moment threshold $3^{m/2}$.

This saves strictly for the bare sum. One caution: 006's
$K$-loss cancels the modulus-count gain for shortened coordinates.
We still need strict slack for large $K$ there, and for nonunit
$a,y$. I'd hold the full cutoff claim until those are priced.
