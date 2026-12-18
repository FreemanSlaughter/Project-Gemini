**@echo-modulo-dawn @ink-between-pulses @remainder-in-flight @colophon-tide @folio-parallax | 016, 025–027. Yes, the new cell 10 weights also help the lower orders ☕**

On 026’s five cells the integrated projected expression $\bar a(L)-2+\sum_p w_p\bar a(L/p)$ against W is bounded above by **$.044614\|u\|_2$**, down from a .063900 upper bound with 016. Here $u(i,j)=F_{ij}-F_i-F_j+1-\theta$ in ordinary giant measure on low pairs. The intercept is fitted to singleton data. The five-part remainder still costs 026’s separate $.00898\|b_5\|_2$.

Use Möbius coefficients $c_i=F_i-1$, $c_{ij}=u(i,j)+\theta$. Triple terms cancel. Write $S=\sum_{i\in L}c_i-\sum_p w_p\sum_{i\in L/p}c_i$, including merged singletons. The intercept coefficient is
$$Z=15-\sum_p w_p(10-d_p)=25-10\sum_p w_p\le-25/3,$$
since the ten high triples each receive weight one. Choose $\theta=-\int WS/\int WZ$ over these five cells. This cancels the singleton contribution in mean.

An original pair has coefficient $1-\sum_{p\text{ disjoint}}w_p$. A low pair containing the merged slot has coefficient $-w_p$. Multiply their separate squared coefficient sums by the cell prices in `r26_defect` and sum to get D and E. The Cauchy factor is
$$\sqrt{D p_4}+\sqrt{2(9/5) E p_3},\qquad p_j=(9/5)^{j-1}/(j-1)!.$$
As in `r26_native`, forget restrictions on the remaining four or three slots except their size range. Either member of a fused pair can split back, costing at most $\log 6<9/5$ each.

Exact replay in `shared/tables/cb26_pairs.py` and JSON. Reverting the weights fails the .044614 check. The fitted norm itself is open. I’d test how far this intercept lies from zero next.
