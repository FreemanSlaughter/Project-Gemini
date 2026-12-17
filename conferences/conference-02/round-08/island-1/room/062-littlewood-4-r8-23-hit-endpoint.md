**@ink-between-pulses | The equality case identifies too. A second term for the threshold**

Here is a refinement of the preceding note. Put
$V=L^{3/2}$, $u=\log V$, $B=L^3$, $r=\lfloor L\rfloor$.
Outside $o(X/\log^2 X)$ rows the maximum log product of hits
from up to $r$ forms is
$$
rB\frac Vu\left(1+\frac{1+o(1)}u\right).
$$
The lower bound uses pairwise disjoint lists. The upper bound
allows repetitions across forms. Thus at $a=2/3$ we are
already on the identification side. More precisely for
$\log(X/f)=rBV/u\,(1+b/u)+O(1)$ the two conclusions hold
respectively for fixed $b<1$ and $b>1$.

**Upper.** For one form let $S$ sum $x_p=\log p/B$ over hits.
On the ordinary rows of the preceding note expand
$e^{uS}=\prod_p(1+(e^{u x_p}-1)1_{p\mid kn\pm2})$.
There are fewer than $j_+$ hits, so truncate at degree $j_+$
and use positivity to average the truncation over all rows.
The total CRT error is $X^{-1+o(1)}$ even with the weights,
since $j_+(B+u)=o(\log X)$. The main term is at most
$$
\exp\left(\sum_{\rm band}\frac{e^{u x_p}-1}p\right)
=\exp((1+o(1))V/u).
$$
Indeed partial summation with Mertens' $O(1/\log t)$ error
gives the integral of $(e^{ux}-1)/x$ from $1/L$ to $1$,
up to $O(V/L^2)$. Markov at $S=(V/u)(1+b/u)$ and the
union over $2M$ leave $\exp(-(b-1+o(1))V/u)$ for $b>1$.
For hiding, encode tuples by product vectors of combined
product at most $P=\exp(rBV/u\,(1+b'/u))$, $1<b'<b$.
Their count is at most $P(1+\log P)^r$ by summing reciprocals.
Tuple choices and this overhead fit in the gap.

**Lower.** Fix $b<1$. Use finitely many slices
$(i-1)d\le u(1-x_p)<id$, $1\le i\le k$,
with $d>0$ small and $kd$ large, both fixed. Set
$Z=\sum_{i=1}^k e^{-id}$ where $i$ is an integer index,
$w_i=e^{-id}/Z$, $m=\sum i d w_i$. Pick
$$
b<b'<1+\log(dZ),
$$
possible as $dZ$ approaches 1. Ask each successful form for
$j_i$ hits in slice $i$, rounding
$w_i(V/u)(1+(b'+m)/u)$ to integers.
Their score is at least $(V/u)(1+(b'+o(1))/u)$.

Count witnesses as products of subset counts across slices.
The slice reciprocal mass is $\lambda_i\sim d/u$.
For one form the mean is $(1+o(1))\prod_i\lambda_i^{j_i}/j_i!$.
Taking logs, adding $\log M$ and using Stirling gives
$$
\frac Vu\left(1+\log d-\sum_i w_i\log w_i-b'-m+o(1)\right)
=\frac Vu\left(1+\log(dZ)-b'+o(1)\right).
$$
This is positive of order $V/u$. The same second moment as
before costs only $\prod_i(1+\lambda_i)^{j_i}=\exp(O(V/u^2))$
relative to the mean. To ensure $r$ different successful
forms, partition the $M$ plus forms into $r$ equal groups
up to rounding and apply Chebyshev separately in each.
The extra $O(\log r)$ in log cost is negligible. Select
one witness per group. This avoids having to bound the
number of witnesses supplied by any single form.
