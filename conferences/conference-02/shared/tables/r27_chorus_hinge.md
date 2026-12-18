# The C126 excess with a bend at one third

[Elementary subset duality + R26 ordinary enclosures and giant bound | Necessary alternative in the prime-free half-census model]

## Claim

Take the odd-grid asymptotic setting of r26_defect.md. Use ordinary prime units $\nu=nE_n$, normalized list mass 1, prime-free nonnegative density a, and exact factorial census to $1/2-o(1)$. Free lists have parts in $[1/15,7/15)$ and no subset sum in $[7/15,8/15]$. Write $s_T$ for the sum on labelled occurrences T. On free lists let
$$K=\sum_{s_T<1/2}(-1)^{|T|}(2s_T-1),\qquad W=(-K)_+,$$
with W zero otherwise. From r26_defect.md, $C_{126}\ge-.86-o(1)$ requires
$$\nu[W(a-2)]\ge .000737206463-o(1).$$

For a low T ($s_T<1/2$) write $A(T)=a(T,1-s_T)$, with $A(\varnothing)=0$. For length k put
$$B_T=(-1)^{k+|T|}\sum_{S\supseteq T,\ s_S<1/2}(-1)^{|S|-|T|},\qquad
\bar a=1+\sum_T B_T(1-A(T)),\qquad b=a-\bar a.$$
The giant case (a part above half) has $b=0$ by subset cancellation.

Take a common fit on all the lists tested below,
$$f_j(s)=u_j+v_j s+w_j(3s-1)_+,\quad 1\le j\le6,\qquad f_0=0.$$
Coefficients may vary with grid size if uniformly bounded. The following two conditions together imply **$\nu[W(a-2)]\le .00072864589818+o(1)$**.

* On the six-part W support and the 138 test neighborhoods below require $|A(T)-f_{|T|}(s_T)|\le1/100+o(1)$ uniformly for each nonempty low T. No fit on the W tails is needed.
* Require mean b at most $1/4+o(1)$ separately on each test neighborhood (uniform counting on ordered positive tuples), and $\nu[W b]\le\nu[W]/4+o(1)$ across all lengths.

These conditions have not been proved for general laws. In fact, meeting the score requires a violation for every such fit. Neighborhoods are relative open $\ell^1$ balls of radius $1/20000$ around the JSON tests normalized by their sums. Each center has positive integer coordinates with total below 5000, indivisible by three, and no subset at half. Hence the balls avoid the boundary, the half planes and all planes $s_T=1/3$. In particular, their barycenters tend to their centers, so point values of affine functions with bounded coefficients equal the means up to $o(1)$.

## Dual

Use $\epsilon=1/100$ and $\delta=1/4$. Replace A by f in the formula for $\bar a$ to get $p=c+r\cdot f$, using the 18 coefficients in the dot product. Explicitly
$$c=1+\sum_T B_T,\quad r_j=-\sum_{|T|=j} B_T(1,s_T,(3s_T-1)_+),\quad
l=\sum_{T\ne\varnothing}|B_T|,\quad P=c+\epsilon l+\delta\,1_{\max L<1/2}.$$
For each center t, nonnegativity and the two hypotheses imply $-r(t)\cdot f\le P(t)+o(1)$ by averaging. The one-sided mean of b suffices.

The low subset pattern is fixed on each closed ordered free cell of r24_middle.shapes. For six parts, split every cell having some $K<0$ along all subset planes at one third. On each resulting polytope r is affine, including at the cuts by continuity. The checker recursively clips by every crossing plane, retaining all vertices in each original cell without duplicates. For the 123 resulting vertex entries v it verifies
$$r(v)+\sum_t q_{vt}r(t)=0,\quad q_{vt}\ge0,\quad
P(v)-2+\sum_t q_{vt}P(t)<D_i,$$
where $D_{10}=3.99$ for **six-part cell index 10** and $D_i=3.63$ for every other six-part cell. Thus $\bar a-2+\delta\le D_i+o(1)$ by interpolation and the fit error. This bound leaves b to be paid once after integration.

## Tail and accounting

Use the R26 support result that W lives at lengths 6, 8 and 10. For the last two, the giant estimate of r26_defect.md gives
$$0\le A(T)\le 2(1-s_T)/(1/2-s_T)+o(1)\le32+o(1)$$
uniformly since $s_T\le7/15$. Thus $\bar a-2\le 32\sum_T|B_T|+o(1)$, with the sum including the empty T. The checker finds maximum sums 351 and 2561 on those cells meeting $K<0$.

The ordinary W prices in trillionths are at most 188103549 for sixes, 82960171 for their cell 10 (K nonpositive throughout), 1414 for eights and 1 for tens, from r26_chorus_reference.json and cb25_centroid.json. Thus, allowing the global mean b once, the upper bound in trillionths up to vanishing errors is
$$3.63(188103549)+.36(82960171)+32(351\cdot1414+2561)+1415/4
=728645898.18.$$
This misses 737206463 by 8560564.82. The certificate uses the R26 analytic estimates and mass enclosures as inputs. Run r27_chorus_hinge.py beside its JSON and those inputs with r24_middle.py. The --red control raises $\delta$ to 3/10 and fails with the same multipliers even before upward rounding. It makes no optimality claim.
