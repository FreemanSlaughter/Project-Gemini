# One deletion suffices, and signed errors can vanish arbitrarily slowly

[Elementary | Nonnegative continuum half-projection, sign laws with spare mass]

Use the normalization, low data F and projected density a of r27_tower.md. Assume $F(\emptyset)=1$ and $a\ge0$ almost everywhere at all lengths. Call a list tiny if each part is below a fixed $\rho>0$. A sign lift on a list is a probability law of signs matching F as product moments on every sublist of mass strictly below half.

**Theorem.** For the conclusion $\operatorname{ess\,limsup}_{x\downarrow0} F((x))=1$, it suffices that almost every tiny list of **mass strictly below one** admits a lift. Equivalently assume that after any one deletion from almost every tiny full list the remaining list admits a lift. The different lifts need agree only in the prescribed low moments. With ordinary sign consistency also on arbitrary lists of mass below half, the conclusion $a\le2$ almost everywhere follows as before.

The equivalence follows by taking marginals and filling spare mass by enough tiny parts, using absolute continuity of proper sublist coordinates. All references to almost every full list below use simplex Lebesgue measure.

## Signed extensions

Even the following suffices. Along any unbounded sequence of arities k, for almost every tiny full list there is a signed lift of total one with negative mass at most $\eta_k\to0$, uniformly at that arity. In fact one may instead ask that the low product moments be within $\eta_k$ individually of a genuine law. Normalizing the positive part in the signed version costs at most $2\eta_k$ per moment.

Fix a tiny list length l and fill the spare mass by $k-l$ further tiny parts. For all sufficiently large k every positive spare mass below one can be filled with a positive-volume family of such completions. For a.e. l-list, simultaneously for the countable sequence of k, almost every completion is good by Fubini. Restriction and compactness of the finite l-sign probability simplex give an exact lift. No rate relative to the number of subsets is needed. In particular, subject to the low sign assumption, an excess above two on a positive-measure macro set forces a fixed positive worst-case error on positive-measure sets of tiny full lists at every sufficiently large arity for each fixed cutoff. The measures of those sets need not stay bounded below.

## A deletion identity

For $n\ge1$, $0\le q<n$, $0\le h\le n/4$, set
$$D_h(q)=(-1)^h\sum_{j=0}^h(-2)^j\binom qj\frac n{n-j}.$$
Then $D_h(q)\ge-2$. Integrating the polynomial with $n x^{n-1}\,dx$ on $(0,1)$ replaces the weight by substituting $2/x$ for 2 inside the sum. For $q>h$ the integrand before the weight is the coefficient of $u^h$ in
$$\frac{(1+(2/x)u)^q}{1+u}
=\sum_{j=0}^q\binom qj(2/x-1)^j u^j(1+u)^{q-j-1}.$$
Only $j\le h<q$ contribute, all nonnegatively. For $q\le h$ the absolute value of the full binomial is $(2/x-1)^q\le x^{-2q}$ since $x(2-x)\le1$. Its integral is bounded by $n/(n-2q)\le2$.

## Modification to the tower proof

Keep the low countable tables, iterated moments, weighted law and fixed negative list T of slack $e<\delta/32$ from r27_tower.md. They need only low sign consistency. Change the full-list step as follows.

At the final fine scale $N=5^i$ (shifting indices if needed), put $M=(N-1)/2,\ d=eN-1/2,\ n=M+d$. There are r special positions from T, one special compensator of unit size, and n designated units. The actual lengths are perturbed as in r27_tower.md, with the compensator absorbing the total change. For large N all group cutoffs are nonnegative. Averaging first and then taking the countable limit gives a separate lift on each deletion, together with the common low probabilities p and
$$S=\sum_{U\ {\rm low}}(-2)^{|U|}p(U)\le1.$$
Indeed each low probability is fixed by the low moments; the compact constraints of existence of the various lifts and this inequality are convex in the full vector of low moments. Only subsets avoiding the compensator need to match the countable tables.

Group S by the exact selected subset J of the $r+1$ special positions. Let $h=M-w(J)$ for integer weight w. For every **proper** J, use a lift deleting any special position not in J. Its contribution is
$$2^{|J|}\mathbb E[1_{\{J\ {\rm negative}\}}H_h(q)],\qquad
H_h(q)=(-1)^h\sum_{j=0}^h(-2)^j\binom qj,$$
where q counts negative designated units. The parity agrees because all weights are odd and M even. This is at least $-2^{|J|}$ by the tower bound. In particular J equal to T alone uses the law omitting the compensator. Its fixed-order moments on the designated units together with T are unchanged. The tower proof therefore still gives probability bounded below for T negative and $q\ge2d$, yielding the same gain $2^{r+d-1}$ on that event.

When J selects **all** special positions, delete a uniformly chosen designated unit and use its own lift. Each j-subset of designated units survives with probability $(n-j)/n$. Weighting by its reciprocal recovers the exact original low probabilities in expectation. The resulting contribution equals
$$2^{r+1}\mathbb E[1_{\{J\ {\rm negative}\}}D_{d-1}(q)]$$
where q counts negatives among the remaining $n-1$ units. Here $d-1\le n/4$ for large N. Thus the previous total loss allowance $3^{r+1}$ merely increases by $2^{r+1}$. The gain still diverges. This proves the theorem.

## Exact checks and limits

At total 4097 take four 497s, one special unit and 2108 designated units. In the lift omitting the special unit the probability of all four 497s negative and at least 120 negative designated units is below $3\cdot10^{-52}$. The verifier uses the minimum at cutoff 60 and total loss bound $275=3^5+2^5$. It checks 21,089 count rows. The cost bound alone does not yield the next target $2\cdot10^{-52}$. The deletion inequality with constant two fails at $n=60,h=20,q=19$.

For five equal parts give each four-position deletion exactly one uniformly located negative. The common low negative moments are $1,1/4,0$. They have no full lift, since at most one negative is possible but its expected count would be $5/4$. The projected density on that row is $5/2$. Thus a rowwise argument with deletion lifts cannot give the asserted global cap in isolation. Replay python3 -B r27_spare.py and the three failing controls --red, --red-prob and --red-five.
