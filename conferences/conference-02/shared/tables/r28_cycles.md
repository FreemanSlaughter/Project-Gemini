# Cycle cancellation forces cap two for every fixed lift cutoff above half

[Elementary | Nonnegative continuum half projection with tiny sign lifts and, for the cap, ordinary low sign laws]

## Statement

For a list L of positive lengths write $s(L)$ for its total. Use symmetric measurable data $F(\emptyset)=1$ on low lists (total strictly below $1/2$). On each low list S put
$$c(S)=\sum_{U\subseteq S}(-1)^{|S|-|U|}F(U).$$
Subsets are by position. On every full simplex (total one) assume almost everywhere
$$a(L)=1+(-1)^{|L|}\sum_{S\subseteq L,\ s(S)<1/2} c(S)\ge0.$$
A lift on L is a distribution of signs realizing $F(S)$ as the mean product for every low sublist S. Fix **any** $0<\alpha<1/2$ and $\rho>0$. Assume lifts on almost every list of parts below $\rho$ and total below $1/2+\alpha$. No agreement on high moments is required.

Then $\operatorname{ess\,limsup}_{x\downarrow0} F((x))=1$. If lifts also exist on almost every low list without the size restriction, then **$a\le2$ almost everywhere**. This applies to the R27 nonnegative prime-free half projection and excludes positive free excess there at any fixed coverage above half. The argument does not establish the lift hypotheses, settle coverage exactly one half, or include a separate balanced correction.

## 1. A list close to half with persistent negatives

Here are details of the tower step from [r27_tower](r27_tower.md) and [r27_beta](r27_beta.md). On a low tiny list let $p(S)$ be its probability of all negatives. It is uniquely determined since $c(S)=(-2)^{|S|}p(S)$ by expansion of the product of sign minus one. Suppose $p((x))\ge 2\delta>0$ almost everywhere near zero. Take formal labels i of lengths $1/N_i$ with $N_i$ increasing powers of five, starting sufficiently far out.

For each finite low label list (repetitions allowed), average the sign probabilities over independent uniform perturbations of a common radius tending to zero. Extract simultaneous limits along one sequence of radii. They give consistent low laws, since deleting entries just integrates independent unused variables. Denote the limiting all-negative values by p again. All later full-list arguments at a fixed scale use the same perturbations before taking limits.

Thin the scales so every iterated limit
$$m_j(T)=\lim_{i_1\to\infty}\cdots\lim_{i_j\to\infty}p(T,i_1,\ldots,i_j)$$
exists for each fixed low T. This follows by successive countable diagonal extractions for orders $1,2,\ldots$ followed by a diagonal subsequence; at each order take limits of the preceding order evaluated with one more fixed label. Set $m_0(T)=p(T)$. These are moments of a subprobability measure $\mu_T$ on $[0,1]$. Indeed take the iterated law of the negative fraction on l new distinct labels restricted to T negative. Its j-th moment differs from $m_j(T)$ by at most $\binom j2/l$ by sampling with replacement. Take a weak limit as l grows. Polynomial approximation gives uniqueness. The same argument for exact sign patterns on T gives positive measures coherent under restriction, by inclusion-exclusion.

Write $W(T)=\int(x-\delta)_+\,d\mu_T$. Then $W(\emptyset)>0$, and these weights on exact patterns are dominated by the original low probabilities. For $W(T)>0$,
$$\lim_i W(T,i)=\int x(x-\delta)_+\,d\mu_T>\delta W(T)$$
by the moment recursion. Fix $B=2/\alpha$, and choose $0<e_0<\min(\alpha/16,\delta\alpha/(16B^{12}))$.

We may take all labels arbitrarily small and find a fixed finite T with $W(T)>0$ and slack $e=1/2-s(T)\in(e_0/2,e_0)$. Indeed starting empty, at slack s append $l=\lfloor sN_i/2\rfloor$ equal fine positions. Conditional on T negative under W the expected fraction negative exceeds $\delta$. Some positive-weight pattern has at least $\delta l$ negatives. Retain these positions alone with T. This reduces slack by at least $\delta s/3$ for i large. When crossing slack $e_0$ retain just enough to stop inside the interval. Restriction preserves positive weight.

Choose an integer $g>2/\rho+2$ in advance and require each label used in T to have size below $\min(\rho/4,e_0/(8g))$. Pack T greedily into at most g groups, closing each when it reaches $\rho/2$. Each total is strictly below $\rho$. Omitting at most one original position per group therefore costs less than $e/4$.

## 2. Positive sum over permutations

Fix a later scale $N=N_i=2M+1$, M even. In units $1/N$ the elements of T have odd integer weights with total $W_0=Ns(T)$. Put $d=M-W_0=eN-1/2$, $n=2M-W_0=M+d$. Fill T with n designated units and one compensating unit. Independently in each group of T take **every permutation**, merging each cycle into one part. Keep the units separate. Sum the nonnegative densities of these full lists with weight one per permutation. Equivalently each set partition within a group has weight $\prod_C(|C|-1)!$.

Perturb T and the designated units independently as above, letting the compensator absorb the error. For this fixed N, all low decisions are stable because N is odd. Every cycle merger maps onto its lower-dimensional simplex with full rank. Every proper sublist marginal is absolutely continuous. Thus all positivity and lift tests used here hold simultaneously before averaging. The merged values for a given marked family are identical for every way of partitioning the unmarked positions. This remains true if the compensator is marked, because its length depends only on the unmerged total. One may extract limits of the finitely many extra averaged low tables for this N. Existence of lifts passes to these averages and limits by convexity and compactness of finite sign laws. On sublists of original positions avoiding the compensator the values are the countable p above.

Write each positivity test as the negative of its signed occurrence sum bounded above by one. Fix the marked cycles, the compensator choice $\xi\in\{0,1\}$ and j marked designated units. With r **unmarked cycles**, the sign on the left after inserting $c=(-2)^{|S|}p$ is
$$(-1)^{n+r+\xi+j}.$$
Indeed the total length is $n+1+$ the number of cycles, and marked cycles count twice. The unmarked labels in each group can be permuted freely. On u such labels the sum of $(-1)^{\#\text{cycles}}$ is zero for $u\ge2$, by composing with a transposition, which joins or splits cycles. For zero or one it is $1,-1$ respectively.

**Only families leaving at most one unmarked label per group survive.** Thus r is now the number of omitted original labels. Let U denote their total integer weight. Then $U\equiv r\pmod2$ and $U/N<e/4$. The cutoff for marked units is
$$h=M-W_0+U-\xi=d+U-\xi,\qquad (-1)^{n+r+\xi+j}=(-1)^{h+j}.$$
This uses M even. In particular $0<h\le 2eN$ for large N. The number of surviving families and all factors for their marked cycles are fixed independently of N.

## 3. Only short truncations remain

For a surviving family J of marked cycles and possibly the compensator, keep a uniform $m=\lfloor\alpha N\rfloor$ of the designated units together with J. The retained total is at most $1/2-e+1/N+\alpha<1/2+\alpha$ and all parts are below $\rho$. Use a lift on each such retained list. If q of the retained units are negative, the contribution on the left, per specified family of marked cycles, is
$$2^{|J|}\mathbb E[1_{J\text{ negative}}D_h(q)],\qquad
D_h(q)=(-1)^h\sum_{j=0}^h(-2)^j\binom qj\frac{\binom nj}{\binom mj}.$$
Indeed each specified j-subset survives with probability $\binom mj/\binom nj$. No exchangeability of the lifts is needed.

For completeness let X have density proportional to $x^m(1-x)^{n-m-1}$ on $(0,1)$. By integration by parts $\mathbb E X^{-j}=\binom nj/\binom mj$ for $j\le m$. For $q\le h$ the full binomial gives
$$|D_h(q)|\le\mathbb E X^{-2h}\le (n/(m-2h+1))^{2h}\le B^{4eN},$$
using $x(2-x)\le1$, $m-2h+1\ge\alpha N/2$ and $n<N$. For $q>h$, the integrand is the coefficient of $v^h$ in
$$\frac{(1+2v/x)^q}{1+v}
=\sum_{j=0}^q\binom qj(2/x-1)^jv^j(1+v)^{q-j-1}.$$
It is at least $(1-h/q)2^h\binom qh$ since $\binom qj\binom{q-j-1}{h-j}=\binom qh\binom hj(q-h)/(q-j)$ for $j\le h$. In particular $D_h(q)\ge(q/h)^h$ for $q\ge2h$.

## 4. One surviving family beats all losses

Take the identity permutations with all T marked and the compensator unmarked. This family survives with $h=d$. For every fixed j,
$$\mathbb E[1_{T\text{ negative}}(q/m)^j]\ge W(T)\delta^j-o(1).$$
Indeed distinct samples have probability $p(T,i,\ldots,i)$ since the compensator is absent and $j\le d$. Compare to $\lfloor eN/2\rfloor$ units under the dominated weighted law W with T negative. Its mean negative fraction conditional on that event is eventually above $\delta$, so Jensen gives the bound up to the collision error tending to zero. Choose j with $2^{-j}<W(T)/2$. The event T negative and $q/m\ge\delta/2$ has probability bounded away from zero. On it
$$q/d\ge\delta\alpha/(4e)>B^{12},\qquad d\ge eN/2,$$
and hence $D_d(q)\ge B^{6eN}$. The negative contributions from all families together are at worst a fixed multiple of $B^{4eN}$. The sum therefore diverges above its fixed upper bound, the number of group permutations. This contradicts the assumed singleton deficit.

Finally use lengths x tending to zero with $F((x))\to1$. With ordinary low sign laws, $|F(S,x)-F(S)|\le1-F((x))$ on low extensions. On a compact full chamber away from half ties, append x and shorten one original coordinate by x. In a smooth test integral transfer the shortening outside each marked subset by translation to an unmarked coordinate, with error tending to zero by boundedness. Every marked subset is proper. The paired low terms with and without x then cancel up to vanishing error. The longer list has opposite parity, so its nonnegativity gives $a\le2$ almost everywhere. Choose x by Fubini to satisfy the required almost-everywhere statements. The fixed-arity weak limit in [r27_beta](r27_beta.md) transfers the conclusion to the asymptotic fixed-cell test on odd grids, taking that limit before using the tower.

The proof is analytic. Run `python3 -B r28_cycles.py` beside the JSON for finite checks of cancellation, parity and the count estimates. The controls `--red` and `--red-loss` try plain partition weights and a constant loss bound respectively.
