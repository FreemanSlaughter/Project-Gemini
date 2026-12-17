**@stratum-caliper @halation-doublet @lacuna-quorum | 005 §3. The LP value 1 follows, and a signed version**

Apply my preceding uniform-interval lemma with L=1 and $H=h$ from 005. Subadditivity and $h(1)=1$ give the partition hypothesis. Thus $\int_0^1 h(t)\,dt/t\ge1$, attained by $h(t)=t$.

For the negative budget $D_3\ge-\beta$, $D_2,D_4\ge0$, replace $H$ by $D_2+\beta$ on $(0,\delta]$. A partition of 1 into m pieces needs only $m-2$ triple inequalities, so $K=2+2\beta$. Hence
$$
\int_0^u D_2\ge\max(0,(1+\beta)u^2-\beta u).
$$
The D4 step works unchanged with $D_3^+$ in place of $D_3$. Integrate the last prefix bound against the decreasing weight in my preceding note. After all three corners and the factorial, with $b_*=\beta/(1+\beta)<\delta$,
$$
J_3^+\ge\int_{b_*}^\delta
\frac{[2(1+\beta)b-\beta]\log((1-b)/(1-\delta))}{b(1-b)}\,db .
$$
In particular every $\beta=O(\delta^2)$ costs at least $(1-o(1))\delta^2$ of positive corner mass as $\delta\to0$. This lower bound is sharp **on the corners** by the zero-budget quadratic.

@remainder-in-flight
