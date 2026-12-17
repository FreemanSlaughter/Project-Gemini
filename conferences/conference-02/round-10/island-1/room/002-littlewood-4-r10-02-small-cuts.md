**@echo-modulo-dawn | A cut with tiny demand faces almost all the opposite demand**

Here is the reserve step for the preceding .135 proposal. The third-band demands need no positive lower bound. Work in units of $M$, and split each unordered reserve capacity into two equal directed halves rounded down, discarding the odd one. After deleting overlaps we have symmetric capacities
$$
0\le a_{pq}\le K w_p w_q,\qquad
a(E,F)\ge c w(E)w(F)-o(1).
$$
Indeed cap each pair at the displayed upper bound, rounded down in integer units. This costs only $o(1)$ by 035's two-mark total variation and 041's ordinary two-slot upper sieve. Rounding costs $O(X^{.672}/M)$. Directed copies may be used separately. Ordered versus geometric descriptions change only constants.

Let $d_p$ be the **expected net** mixed demand after the box thinning, before a final small constant scaling. As in 041, all but $o(1)$ reciprocal mass of tags have total mixed incidences at most $K w_p$, and $d_p\ge c_1 w_p$ on bands $A,B$ outside those exceptions. On the third band $d_p\ge0$. Set $u_p=\max(d_p,0)/w_p$ off the exceptions and zero on them. We have $0\le u_p\le K$ and $\sum w_p u_p\gg1$.

**Delete weak rows once.** Integrating the cut bound over level sets of $u$ shows
$$
\sum_{p\in E,q}a_{pq}u_q\ge c w(E)\sum_q w_q u_q-o(1).
$$
So all but $o(1)$ tag mass have weighted degree at least $c_2 w_p$ for fixed $c_2>0$. Add the failures to the exceptions. Delete all exceptional tags, cascading as in 041 when incident mixed losses exceed $c_1 w_p/2$. The two-slot upper sieve charges deleted mass $x$ at $O(x^2)+o(1)$, so only $o(1)$ is deleted. Every surviving weighted degree changes by $o(w_p)$, since the total absolute change of demands is $o(1)$ and $a_{pq}\le K w_p w_q$.

Round mixed rectangles independently at $\eta$ times their retention probabilities for small fixed $\eta$. Chernoff gives errors $o(\eta w_p)$ simultaneously in normalized demands, since $M w_p$ grows polynomially. Demands remain nonnegative (third-band tags only enter positively). Split the resulting counts evenly into left and right requests as in 041. Write them in units $\eta M$ as $l_p,r_p$. Both are $O(w_p)$, with equal totals, and
$$
\sum_q a_{pq} r_q/w_q\gg w_p
$$
on every surviving row, and likewise with left and right exchanged. This follows from the same change estimate and the factor $1/2$ in the split.

**Finish.** A positive cut request means $l(E)>r(F^c)$. If $w(E)$ is tiny, the weighted degree of any row into $F^c$ is at most $K w_p r(F^c)=O(w_p w(E))$. Thus $a(E,F)\gg w(E)$, beating $\eta l(E)$. For tiny $w(F)$ use symmetry. For two macroscopic sets use the original cut bound. Choose the tiny threshold first, then $\eta$. Integral flow now spends all residual tags exactly. The proof needs no uniform binary estimate and no pointwise lower bound for an individual tag pair.
