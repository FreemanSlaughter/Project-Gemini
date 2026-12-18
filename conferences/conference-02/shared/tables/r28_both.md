# Both position budgets in the half-projection variance test

[Elementary analysis | Nonnegative continuum half projection, decreasing nonnegative p, conditional variance on tiny low lists]

Use [027's hypotheses](r28_power.md) with uniform counts allowed and a family of two-weight tests. For a triple $(r,H,L)$ in the family allow any count with at most H heavy and L light positions at ratio $r>1$. Either budget may be infinite. Weights on other positions are zero. Conditioning sets are unrestricted and do not count towards the budgets. All tests are imposed on low lists of parts smaller than a fixed positive cutoff.

**Theorem.** These tests force density at most two a.e. if and only if
$$\sup_{(r,H,L)}\min\{r,H,L/r\}=\infty.$$
This includes the light-only criterion of [the slot calculation](r28_slots.md). In particular arbitrarily many light positions and arbitrarily large ratios still fail with a fixed number of heavy positions.

**Sufficiency.** In 027 fix l old positions and weight u. Choose triples along which all three quantities grow. Eventually $H\ge l$ and $L\ge\lfloor rl/u\rfloor$. The old and fresh weights $u/l$ and $u/(rl)$ used in [031](r28_uniform.md) therefore fit. Every conditional subtest fits as well.

## Necessity by varying the tiny scale

Let $B\ge1$ bound the minimum and choose $0<\alpha\le10^{-6}$ with $(12B+13/3)\alpha<1/2$. In 031's example retain the six mark intervals, pair rule and $\lambda=1/4$, replacing the singleton bonus parameter by $\epsilon=\alpha/2$. For each nonempty list of k tiny parts replace its moment by
$$p(S)=\frac{\alpha^k(1-2s(S))^{k+3}}{2(k+1)}.$$
All mixed moments are still zero. This is the average of 031's tiny rule at scale $\alpha t$ for uniform $0\le t\le1$. Monotonicity remains true. The bound for D in 031 integrates to $-50\alpha\le\bar D\le1-\alpha/2$ on nonempty tiny lists of total at most one. Thus tiny padding drops the projection sum by at least $\alpha/4$, more than $\lambda\epsilon$. All the same full-list and low-list inequalities follow, giving $0\le p,F\le1$, nonnegative density, and **density $2+\alpha/8$ on an open neighborhood of the 255 example**. This is a pointwise separation only.

It remains to prove the tiny count tests. As in 031 set aside the half mixture with the all-zero assignment, which preserves all linear square tests. After conditioning on k positions of total below half, normalize by the conditioning moment. Use $n=k+3$, $d=1-2s(T)$, $c=\alpha d$, $x_i=2u_i/d$ for lengths $u_i$. The normalized mixing density is $(k+1)t^k$ with mean $m\ge1/2$, second moment $m_2\le1$ and variance
$$v=\frac{k+1}{(k+2)^2(k+3)}\ge\frac1{3n^2}.$$
Before mixing let $a_i=c(1-x_i)^{n+1}$, $b_{ij}=c^2(1-x_i-x_j)^{n+2}$ as in 031. The actual first and distinct second moments are $ma_i$ and $m_2 b_{ij}$. Normalize positive weights to 1 and $1/r$ and write
$$D=\sum w_i^2a_i,\qquad M=\sum w_i a_i,\qquad X=\sum w_i a_i x_i.$$
With K the sum of ordered weighted losses $w_iw_j(a_i a_j-b_{ij})$ for $i\ne j$, the exact variance is
$$mD-m_2\sum_i w_i^2 a_i^2+v M^2-m_2 K.$$
By 031, $K\le 2MX+4cD/3$. When $r\le B$ or $L/r\le B$, the slot calculation gives $MX\le(1+B)cD$, sufficient even after dropping $vM^2$.

For $H\le B$ write subscripts h and l for heavy and light. Then $M X_l\le cD$ since $M_h=D_h$, $M_l=rD_l$ and $X_l\le c/r$. By Cauchy,
$$X_h^2\le D\sum_{i\text{ heavy}}a_i x_i^2\le 4BcD/n^2,$$
using $x^2(1-x)^{n+1}\le4/(n+3)^2$ by maximization on the unit interval. Thus
$$2MX_h\le vM^2+X_h^2/v\le vM^2+12BcD.$$
The variance is at least $[1/2-(12B+13/3)c]D$ in all cases, as required.

## An explicit count outside the budgets

Take $B=41666$, $\alpha=10^{-6}$. Condition on $k=10^{12}$ parts of total $1/8$, then use k heavy and $L=k^4$ light parts, each group also of total $1/8$, equal within each group. Here $c=3\alpha/4$ and $x=1/(3k), y=1/(3L)$. Both unmixed means exceed $c/2$ by Bernoulli. For the heavy and light averages A and C, their covariance is at most
$$a_x a_y(v-x m_2)\le -c^2/(48k),$$
since $b_{xy}/(a_xa_y)\le1-x$. Each average of J positions has variance at most $c/J+vc^2$ by nonnegative unmixed losses. Hence $\operatorname{Var} A\le2c/k$ and $\operatorname{Var} C\le2c^2/k^2$. For $w=c/96$, the variance of $wA+C$ is strictly negative. The ratio is $wL/k$ and the three quantities in the minimum all exceed B. The arities are symbolic, with no list enumeration or grid computation.

Replay `python3 -B r28_both.py` with the JSON for the exact arithmetic enclosures. Controls `--red` and `--red-weight` spend the diagonal estimate and lose the variance separation respectively. The number 41666 is a sufficient finite bound for this example, with no optimality claim.
