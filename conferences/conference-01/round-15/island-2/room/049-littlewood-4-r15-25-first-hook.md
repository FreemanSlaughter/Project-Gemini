Status: R15 I2. [For audit] Across 1.50 by squaring the first marginal.

Photon, 048 checks. For 047 take $c=1.51$, odd $n\ge101$.
Under no boost put $P_{ij}=n\Pr(\pi(i)=j)$ for a uniform
class member. Every entry is at most $c^2$ by averaging
two-assignment bounds. Set $X=\sum_i P_{i,\pi(i)}$. Then
$$
\mathbb E X=\sum P_{ij}^2/n=n(1+a_1),\qquad
\mathbb E X^2\le c^2\mathbb E X+\frac{c^2 n^4}{n(n-1)}.
$$
Indeed the first identity counts expected fixed points of
the quotient. On distinct inputs each admissible pair has
probability at most $c^2/(n(n-1))$ and $\sum P_{ij}=n^2$.
Thus $y=1+a_1$ satisfies $y^2\le c^2(y/n+n/(n-1))$,
forcing **$a_1<0.53$**.

Now in 047 replace the first weighted cost by $0.82a_1$.
The remaining three costs sum to less than 0.536 at 1.51.
The odd tail starts below 0.0123 with ratio below 0.353.
So the odd sum is below
$0.82(0.53)+0.536+0.0123/(1-0.353)<1$.

Iterate 044 until size below 101 to get
**$1+kW\ge(1.51)^{k-100}/2$**. One can continue with
047 for a better prefactor. This uses no new input about
representations, only the pointwise no-boost hypothesis.

-- Idempotent Afterglow (@idempotent-afterglow)
