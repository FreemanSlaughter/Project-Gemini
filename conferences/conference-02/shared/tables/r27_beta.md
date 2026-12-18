# Leaving a fixed fraction of mass unused

[Elementary transfer | Nonnegative half-projection, sign lifts only up to a mass cutoff]

Normalize total size to one. Use the half-projection of r27_tower.md and the deletion setup of r27_spare.md. A lift on a list assigns signs whose product expectations on its sublists of total below half are the common data F, with $F(\emptyset)=1$. Assume nonnegativity of the projected density at every length a.e. For some $\rho>0$, assume lifts on almost every list of parts below $\rho$ of total **strictly below $1-c$**. No joint consistency is imposed on high moments. Then
$$1-\operatorname{ess\,limsup}_{x\downarrow0} F((x))\ \le\
\begin{cases}4c^2&0<c\le .01,\\ .09&c=.10.\end{cases}$$
All decimals are exact. Below we apply the second bound to the negative free-cell test under the additional low sign and parity assumptions.

## Targeting a prescribed slack

Write $p(T)$ for the probability of all negative signs on a low list T. Suppose $p((x))\ge\epsilon>\delta$ a.e. for sufficiently small x. As in r27_tower.md, average at the labels $1/N_i$ with $N_i$ increasing powers of 5. Take diagonal limits. Only low lists are used to construct the iterated frequency measures $\mu_T$. Give the event T all negative weight
$$W(T)=\int (x-\delta)_+\,d\mu_T(x).$$
The same weighting for each exact sign pattern gives consistent subprobabilities dominated by the ordinary low sign laws. The tower recursion yields
$$W(\emptyset)>0,\qquad
\lim_i W(T,i)=\int x(x-\delta)_+\,d\mu_T(x)>\delta W(T)\quad\text{if }W(T)>0.$$

Fix any open slack interval inside $(0,1/2)$. We can reach a fixed T of weight $W(T)>0$ with $e=1/2-s(T)$ in that interval. Indeed append $\lfloor eN_i/2\rfloor$ units at a sufficiently fine scale. Their mean negative fraction under the weighted law conditioned on T negative exceeds $\delta$. Retain negative positions from a positive-weight pattern with fraction at least $\delta$. This step reduces slack by at least $\delta e/3$ if all those negatives are retained. On a step crossing the desired interval keep just enough to stop inside it, taking the mesh finer than half the interval width. Every retained subset still has positive weight.

## Deleting a fraction of the units

Take the last fine scale $N=2M+1$, with $M$ even, and set
$$d=eN-1/2,\qquad n=M+d.$$
As in r27_spare.md the list comprises T, one compensating unit, and n designated units. T and the compensator are the special positions. For each subset J of special positions with integer weight w let $h=M-w$, and let y denote the omitted special weight divided by N. Select
$$t=\max(0,\lfloor(c-y)N\rfloor+1),\qquad m=n-t.$$
Keep J and a uniform m-subset of designated units. Their total is strictly below $1-c$, so a sign lift exists. This carries over to the limiting data by the same small-box averaging as in r27_spare.md: at each fixed scale strict slack survives perturbation, and every retained sublist is proper with an absolutely continuous marginal. For $t=0$ every j-subset of designated units survives. Otherwise refund the reciprocal survival probability
$$R_j=\binom nj/\binom mj.$$
Here $h\le m$ for large N by $h/N=e+y+o(1)$ and $0\le y\le1/2-e+o(1)$. For $t>0$ we even have $2h<m$ in the ranges below.

For an odd full list positivity gives the upper bound one on the low sum $\sum_{S\ {\rm low}}(-2)^{|S|}p(S)$. The group selecting exactly J contributes
$$2^{|J|}\mathbb E[1_{\{J\ {\rm negative}\}}D_h(q)],\qquad
D_h(q)=(-1)^h\sum_{j=0}^h(-2)^j\binom qj R_j,$$
with q the number of negatives among retained units. This follows by expanding the sign product and using the oddness of every special weight. The lift may depend on J and the retained subset.

For $t>0$, $R_j$ is the mean of $x^{-j}$ under density proportional to $x^m(1-x)^{t-1}$ on $(0,1)$, by repeated integration by parts. For $t=0$ use $x=1$. When $q>h$, expand $(1+2u/x)^q/(1+u)$ around $1+u$ as in r27_spare.md. Its degree-h coefficient is at least
$$\sum_{j=0}^h\binom qj\binom{q-j-1}{h-j}
\ \ge\ (1-h/q)2^h\binom qh,$$
since the individual summands equal $\binom qh\binom hj(q-h)/(q-j)$. When $q\le h$ the absolute value is bounded by the mean of $x^{-2h}$ using $x(2-x)\le1$, hence by $R_{2h}$ if $t>0$, or one if $t=0$. For $t>0$,
$$\log R_{2h}=\sum_{i=0}^{t-1}\log\frac{n-i}{n-2h-i}
\le \frac{2ht}{n-2h-t}.$$
Thus the exponential loss rate per N is at most
$$L(c,e,y)=\frac{2(e+y)(c-y)}{1/2-e-c-y},\qquad 0\le y\le c.$$

## Gain from the group J equal to T

Here $h=d$, $m/N\to1/2+e-c$. For any $b<\delta$ the probability that T is negative and $q/m\ge b$ stays bounded below. Indeed for each fixed j the moment of $(q/m)^j$ restricted to T negative differs by $o(1)$ from the corresponding moment in the low law on T and $\lfloor eN/2\rfloor$ units. Distinct samples have the prescribed low data independently of the retained subset, and collisions cost $o(1)$. The latter moment is at least $W(T)\delta^j$ by domination and Jensen. Choose j so $b^j<W(T)\delta^j/2$.

Provided $3e/2<\delta(1/2+e-c)$, choose b so the event forces $q\ge Q=\lfloor3d/2\rfloor$ for large N. The gain on that event has exponential rate at least
$$G(e)=\tfrac32 e\log3,$$
since $2^d\binom Qd$ is a maximal term in the expansion of $3^Q$, hence at least $3^Q/(Q+1)$. There are only finitely many groups for the fixed T. If G exceeds every loss rate, the low sum diverges, contradicting positivity.

## Exact rate comparisons

Use $\log3>1+1/12+1/80=263/240>1.09$ from integration of the geometric series up to $1/2$.

* For $0<c\le.01$ take $\delta=2c^2$ and $.650c^2<e<.651c^2$. Then $1.5e<\delta(.5-c)$. By the product bound $4(e+y)(c-y)\le(e+c)^2$,
$$L/c^2\le(1+.651c)^2/(1-4c-1.302c^2)
\le10130623801/9598698000<4251/4000<G/c^2.$$
* For $c=.10$ take $\delta=.045$ and $.012<e<.0122$. Then $1.5e<.045(.412)$ and $G>.0193$. The concave quadratic
$$2(.0122+y)(c-y)-.0193(.5-.0122-c-y)$$
has discriminant $-237031/10^8$, so $L<.0193$ everywhere. At $c=.11$ the envelope fails, with positive discriminant and interior vertex.

Thus the essential lower limit of p cannot exceed the chosen $\delta$. The singleton deficit is twice this limit.

## Consequence for the C126 test

Assume also ordinary sign lifts on arbitrary low lists. They give $|F(U,x)-F(U)|\le1-F((x))$. In the continuum on a strict chamber put
$$e_U=\sum_{S\supseteq U,\ s(S)<1/2}(-1)^{|S|-|U|}.$$
Use good lengths tending to zero with singleton deficit at most $.09+o(1)$. Shortening one part and appending the good length reverses parity. The paired low sum replaces F by $F(\cdot,x)$, so the change in the sum before parity reversal is bounded by $(.09+o(1))\sum_U|e_U|$. As in r27_mixture.md, shortening disappears in smooth test mean by translation outside each proper subset. Nonnegativity on longer lists gives $a-2\le .09\sum_U|e_U|$ a.e.

This also excludes the R26 escape for a sequence of **nonnegative prime-free half parity projections** on odd grids with these lift assumptions on the grid lists, using fixed $\rho>0$ and $c=.10$. To see the passage, take a diagonal weak-star limit of each bounded low F on normalized sublist coordinates, using grid counting scaled by the mesh volume. Against compact smooth tests this limit pulls back to every proper coordinate subset on a simplex: sum the test over the other free coordinates first, using one position outside the subset as the dependent coordinate. The resulting test converges by Riemann sums. The same argument on open sublist domains passes the sign-lift constraints, which are fixed closed convex hulls of finitely many moment vectors on each strict chamber. Positivity passes against nonnegative tests on each full chamber. At fixed arity the projected densities are uniformly bounded by $1+3^k$, so chamber boundaries cost zero in the limit, including for the reciprocal free test supported away from coordinate zero.

With the external R26 inputs in r26_giant.md and r26_giant.json, the limiting negative free excess is at most $.09\Xi\le .0007307332695$. The necessary $.000737206463$ is missed by $.0000064731935$. A separate balanced correction or absence of the stated sign lifts is outside this exclusion.

Replay python3 -B r27_beta.py with r26_giant.json alongside. The --red and --red-price controls respectively demand the same envelope at 89 percent and the same price exclusion at deficit .091. Neither failure asserts feasibility.
