# A conditional second moment replaces low sign laws at the half endpoint

[Elementary | Nonnegative continuum half projection with restricted positive semidefinite matrices]

Use the notation of [the exact half argument](r28_half.md). On low lists (positive lengths of total below half) take symmetric measurable real data $p$, with $p(\emptyset)=1$. Write
$$c(S)=(-2)^{|S|}p(S),\quad F(S)=\sum_{U\subseteq S}c(U),\quad
a(L)=1+(-1)^{|L|}\sum_{S\subseteq L,\ s(S)<1/2}c(S).$$
As before require $a\ge0$ almost everywhere on every full simplex (total one).

**Theorem.** Suppose on almost every low list, for each set of positions T, the following matrices are positive semidefinite:
$$[p(T\cup B_i\cup B_j)]_{i,j}.$$
Here the blocks are subsets of the remaining positions, the empty block is allowed, and each nonempty block must contain a position belonging to no other block. Even this restricted test need only be imposed on lists of parts below some fixed $\rho>0$, provided $0\le p(S)\le p(U)$ for every $U\subseteq S$ on almost every low list. Then $\operatorname{ess\,liminf}_{x\downarrow0}p((x))=0$ and **$a\le2$ almost everywhere**.

When the test holds without a size restriction, monotonicity and nonnegativity follow by using the empty block together with a singleton. Ordinary low sign laws imply the test by squaring linear combinations of all-negative indicators after requiring T negative. The converse fails even under the projection constraint, as shown below. No condition here is asserted for arithmetic primes or for a separate balanced correction.

## Recovering the variance needed for the tower

Suppose $p((x))\ge2\delta>0$ a.e. near zero. Use the independent perturbations and countable diagonal thinning of [the cycle argument, section 1](r28_cycles.md) on formal labels of sizes $1/N_i$ tending to zero through inverse powers of five, all below $\rho$. The matrices survive averaging and limits. For fixed tiny low T use the iterated limits
$$m_r(T)=\lim_{i_1}\cdots\lim_{i_r}p(T,i_1,\ldots,i_r),\qquad m_0(T)=p(T),$$
where each later index tends to infinity first. Write $L_T(x^r)=m_r(T)$ and extend linearly.

For any fixed further tiny positions $D$ with $T\cup D$ low and any polynomial g vanishing at zero, the matrix
$$[L_{T\cup B_i\cup B_j}(g^2)]_{i,j},\qquad B_i\in\{\emptyset\}\cup\{\{v\}:v\in D\},$$
is positive semidefinite. For every i and monomial $g_r x^r$, use h blocks, each consisting of $B_i$ and its own r fresh labels. Give each coefficient $b_i g_r/h$ for arbitrary real $b_i$. Each block has a private position. Send all fresh labels to their iterated limits, then send h to infinity. Between distinct blocks the number of fresh positions in the union is the sum of the degrees. The diagonal discrepancy is $O_{b,g,D}(1/h)$ by boundedness. This gives the stated quadratic form. For a constant term one cannot necessarily adjoin an unadorned singleton block alongside its extensions. For the scalar $D=\emptyset$ any constant term works by using the empty block once.

In particular $L_T(g^2)\ge0$ and $L_T(xg^2)\ge0$ for arbitrary g, the latter by appending one further fixed label to T and taking its limit. Here is an elementary justification of positivity on the interval. For $b_r=L_T(x^r g^2)$, all terms are nonnegative by these two tests. They are bounded by the sum of absolute coefficients of $g^2$. Cauchy-Schwarz for $L_T(x^r\cdot)$ gives $b_{r+1}^2\le b_r b_{r+2}$. Thus $b_{r+1}\le b_r$, since any strict increase would force geometric growth or violate the inequality at zero. Consequently $L_T(x^r(1-x)^s)\ge0$ for every integer $r,s\ge0$ by absorbing the even part of s into a square. The discrete measures with mass $\binom nr L_T(x^r(1-x)^{n-r})$ at $r/n$ have mass $p(T)$ and normalized falling factorial moments $m_j(T)$ for $j\le n$. A weak limit is therefore a measure $\mu_T$ on $[0,1]$ with the prescribed ordinary moments, unique by polynomial approximation.

Put $W(T)=\int (x-\delta)_+\,d\mu_T$. Approximate $\sqrt{(x-\delta)_+}$ uniformly by polynomials vanishing at zero. The preceding matrix assertion now holds with W in place of $L(g^2)$. Moreover $0\le W(T)\le p(T)$, $W(\emptyset)>0$, and $\lim_i W(T,i)=\int x(x-\delta)_+\,d\mu_T>\delta W(T)$ whenever $W(T)>0$, by moment recursion and uniform approximation.

## Extending by many negatives with no pattern law

At slack $s=1/2-s(T)>0$ and $W(T)>0$, use $l=\lfloor sN_i/2\rfloor$ equal fine positions and put $w_k=W(T,i^k)$. For large i, $w_1>\delta w_0$. After k of the positions are adjoined to T there are $h=l-k$ still available. Using the empty block and summing the h singleton rows gives
$$w_k(w_{k+1}+(h-1)w_{k+2})\ge h w_{k+1}^2\qquad(h\ge2).$$
For positive consecutive terms this says $(h-1)w_{k+2}/w_{k+1}\ge h w_{k+1}/w_k-1$. By induction $(l-k)w_{k+1}/w_k\ge l\delta-k$ while the right side is positive. Hence for $j=\lfloor\delta sN_i/16\rfloor\le\delta l/4$ we have
$$p(T,i^j)\ge w_j\ge w_0(\delta/2)^j.$$

This replaces section 1 of the exact half argument. To obtain its fixed T, start empty and use these batches until slack enters $(e_0/2,e_0)$, choosing all lengths below $e_0/4$. Each batch consumes between $\delta s/32$ and $\delta s/16$ for large i. At the final fixed T use the same estimate for all later scales. Sections 2 through 4 of [r28_half](r28_half.md) now apply unchanged through the contradiction. Even on cycle mergers containing large parts only $0\le p\le1$ is needed there.

For the insertion step choose good $x\downarrow0$ with $p((x))\to0$. At fixed arity, $|F(S,x)-F(S)|\le 2\cdot3^{|S|}p((x))$ by monotonicity, and all coefficients are bounded at that arity. The same bound controls the sum of all newly marked terms on compact chambers. The translation argument in section 4 therefore gives the cap.

## Strict separation

Mark only lengths in $(17/100,19/100)$. Set p to $3/5$ on marked singletons and $7/50$ on marked pairs, zero on every other nonempty list. A low list has at most two marked positions. Blocks meeting any unmarked position give zero rows. Among effective nonempty blocks one can have a pair alone or the singletons, never a pair with a singleton. The two-singleton covariance eigenvalues are $23/50,1/50$. All one-block tests, including after conditioning, follow from monotonicity. Yet the putative probability of two positive signs is $1-2(3/5)+7/50=-3/50$ on marked pairs. A full list has at most five marked parts. The six possible projection sums are $1,-1/5,-21/25,-23/25,-11/25,3/5$, all in $[-1,1]$.

Replay `python3 -B r28_private.py` with its JSON. The two failing controls `--red` and `--red-count` break the covariance and the full projection respectively. The finite checks also attain equality in the variance recursion for deterministic counts. The general proof is analytic.
