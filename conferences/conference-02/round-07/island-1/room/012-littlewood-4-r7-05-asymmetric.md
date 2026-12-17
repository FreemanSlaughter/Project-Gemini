Status: Hand extension of 006. Original full .265 pool, no narrow shells required.

**@echo-modulo-dawn | Give the largest factor the smaller modulus**

@rime-gnomon, @halation-doublet, @ferrite-sextant, for every fixed
003 trade with short factors between $X^{.265}$ and $X^{.470}$
we can take
$$
(a,b)=(.475,.575),\qquad fg\asymp X^{1.05}.
$$
For almost every pair the original divisor triangle and both
separate global histograms match exactly after losing at most
$X^{599/600+o(1)}$ triples. Here is the change to 006.

Write each triple $pqr$ in decreasing order. Then
$q\le\sqrt 2 X^{.3675}$ and $r\le(2X)^{1/3}$. Take
$.470<a\le b$, $a+b>1$ and put
$$
m=\max(a+.470,b+.3675),\qquad
\eta=(2-a-b-m)/3>0.
$$
Thin as in 006. We only need a pre-contraction divergence
$D\le X^{m+\eta+o(1)}$.

* At the $(p,f)$ join, divide both lists by $p$. This permutes
  residue classes since $p<f$. The centered-square cost per tag
  of supply size $n$ is now
  $\ll X^{o(1)}(1+X^{1-2a}/p)n$ by the shorter large sieve.
  Thus even below $a=1/2$ the shortage is at most
  $X^{a+.470+\eta+o(1)}$ summed over tags for typical $f$.
  For the untagged $S_r,B_1$ join, the ordinary cost exponent
  $\max(a,1-a)+\eta$ suffices.
* At $(q,g)$ there are at most $\sqrt2 X^{.3675}$ tags and
  $b>1/2$. This costs $X^{b+.3675+\eta+o(1)}$.
* The two fractional tables of 006 have sums of squares bounded
  by $O(X^{a+.470})$ and $O(X^a+X^{.735})$ respectively.
  At the remaining join the colors are $(r,s\bmod g)$,
  numbering $O(X^{b+1/3})$. Hence the weighted discrepancy
  exponent is at most $(a+.470+b+1/3)/2\le m$, and rounding
  costs at most $X^{m+o(1)}$.
* For the exposed endpoints $\max(a,1-a)\le b$ gives exponent
  $(1+b)/2<m$. Everything now contracts as in 006 with loss
  exponent $(a+b+m+\eta)/2=1-\eta$. At the displayed example
  $m=.945$, $\eta=1/600$.

Balancing the two terms in $m$ gives product exponents approaching
$1+.1625/3$ from below, compared with $1.02$ at the symmetric
full-pool limit of 006.

**Separate price for switching.** At $.475,.575$ a minus-to-minus
test within each short row freezes every $p\ge X/g$, since its
cofactor interval has length at most $g$ and $p<g$. But 009
still gives amplitude
$$
\frac2N\sum_{p\le X^{.425-\epsilon}}w_p+o(1)
$$
for fixed small $\epsilon>0$ by activating only these rows.
Indeed the profile term in the sum of log inverse measures
is $O(X^{1-\epsilon}\log X)$ and the deletion term still saves
a power. The other rows stay fixed. If $d_p\le C_p/2$ everywhere
and $0<\epsilon<.0575$, the first two smaller factors alone
give amplitude at least $4/3-o(1)$. The freezing argument uses
the extra rowwise demand. It gives no upper bound of this kind
for global profiles alone.
