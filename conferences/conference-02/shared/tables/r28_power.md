# Two counts suffice at the half endpoint

[Elementary | Nonnegative continuum half projection, decreasing nonnegative occurrence coefficients and conditional variance for positive counts on tiny low lists]

**Theorem.** In [024](r28_predict.md) discard the summability hypothesis entirely. Even the conditional singleton test can be restricted to nonnegative weights. The essential limit of the singleton occurrence coefficient at zero is zero, and the projected density is at most two almost everywhere.

Here are the precise assumptions. On lists of positive lengths of total below $1/2$ (low lists) let p be symmetric measurable with $p(\emptyset)=1$ and $0\le p(S)\le p(U)$ for sublists $U\subseteq S$, almost everywhere at every arity. All sets refer to labelled positions. On almost every full list L of total one require
$$a(L)=1+(-1)^{|L|}\sum_{S\subseteq L,\ s(S)<1/2}(-2)^{|S|}p(S)\ge0,$$
where s denotes the total. For some fixed $\rho>0$, impose the following on almost every low list of parts below $\rho$. Use formal commuting variables $X_i^2=X_i$ with $X_B=\prod_{i\in B}X_i$. Define the linear functional $E_T X_B=p(T\cup B)$ for every conditioning set T. Require
$$E_T[(b+Z)^2]\ge0,\qquad Z=\sum_{i\notin T}w_i X_i,\quad w_i\ge0,\quad b\in\mathbb R.\tag{1}$$
Only two nonzero weight values are needed. No joint sign law is assumed. This concerns the nonnegative projection itself. It neither controls a separate balanced correction nor asserts these hypotheses for primes.

## Preserving the growth rate with a finite batch

Suppose the singleton conclusion fails. Use [021's support-point construction](r28_chorus_sentinel.md) to take scales $1/N_i\to0$ with perturbed singleton values at least $2\delta$, where $0<\delta\le1/4$. To recall, choose the lengths rationally independent with 1 from support points of the bad set, perturb occurrences independently in that set with shrinking radii and take simultaneous limits of averages for every fixed low list of the labels. Then thin for all iterated limits
$$m_k(T)=\lim_{i_1}\cdots\lim_{i_k}p(T,i_1,\ldots,i_k),\qquad m_0(T)=p(T),$$
with the last limit taken first. Thinning successively by order and diagonalizing works since there are countably many lists and all values lie in $[0,1]$. In particular $\lim_i m_k(T,i)=m_{k+1}(T)$. Condition (1) passes to all these tables, because each fixed inequality is linear and the appended labels can be included in T.

For every fixed T, (1) applied to the mean of L new distinct labels, followed by iterated limits and then $L\to\infty$, gives $m_k m_{k+2}\ge m_{k+1}^2$. The diagonal has weight $1/L$. Thus if $m_1>0$ the ratios $r_k=m_{k+1}/m_k$ increase weakly to $h(T)=\lim_{k\to\infty}m_k(T)^{1/k}$. Otherwise put $h(T)=0$. By monotonicity under insertion h cannot increase, and $m_k(T)\le h(T)^k$ with $0^0=1$. Initially $h(\emptyset)\ge2\delta$.

Fix T with $h=h(T)\ge3\delta/2$, slack $s=1/2-s(T)>0$, and a weight $0<u<\delta$. Choose a **fixed** K so $r_K>h-u\delta/4$. For every sufficiently late i,
$$f_i=\frac{m_K(T,i)}{m_K(T)}>h-\delta/4.$$
Take $l=\lfloor s N_i/2\rfloor$ slots of label i. Write $h_j=h(T,i^j)$ for insertion of j copies. We claim
$$r_K+u f_i\le\max_{0\le j\le l}(h_j+u j/l).\tag{2}$$

Indeed take Z to be u times the average of the l slots plus the average of L further distinct finer labels. Use $m_K$ conditioned on T as the functional E. For each $d\ge0$,
$$E[Z^d(b+Z)^2]\ge0.$$
Expansion of $Z^d$ has nonnegative coefficients on the square-free monomials. On conditioning by such a monomial, the corresponding variables in Z can be replaced by one and their weights absorbed into b. This is precisely (1). Take iterated limits in the L fresh labels and send L to infinity at each fixed d. Repeated draws among the fresh labels have vanishing weight. The resulting moments $B_d$ satisfy $B_d B_{d+2}\ge B_{d+1}^2$, with $B_0=m_K(T)>0$ and $B_1/B_0=r_K+u f_i$. Consequently $B_d\ge B_0(r_K+u f_i)^d$.

For the upper bound, fix the exact set of j old slots used in a monomial with b old draws and $d-b$ fresh draws. There are at most $j^b$ ordered old draws with this support. The moment equals $m_{K+d-b}(T,i^j)\le h_j^{d-b}$. Hence
$$B_d\le\sum_{j=0}^l\binom lj\sum_{b=0}^d\binom db(uj/l)^b h_j^{d-b}
\le 2^l\max_j(h_j+uj/l)^d.$$
Taking d-th roots with i and l **fixed** proves (2). There is no uniform prediction in K and no interchange of the two limits in 024.

The left side of (2) exceeds $h+u(h-\delta/2)\ge h+u\delta$. A maximizing j must therefore satisfy both $j/l>\delta$ and $h_j>h-u$. The latter conclusion holds also for every smaller batch by monotonicity.

## Closing the tower

Use $u=\delta/2^{t+2}$ at step $t=0,1,\ldots$. The total loss is at most $\delta/2$. At each step take $j=\lfloor\delta sN_i/16\rfloor$ copies for i sufficiently late. This is below $\delta l$, and consumes between $\delta s/32$ and $\delta s/16$ of slack. Thus, for any sufficiently small $e_0$ fixed as in [017](r28_half.md) and [021](r28_chorus_sentinel.md), we reach a fixed T of slack $e\in(e_0/2,e_0)$, using only parts below $\min(e_0/4,\rho/4)$, and still $h(T)\ge3\delta/2$.

At this T fix K once more with $r_K>\delta$. For all late i use $l=\lfloor eN_i/2\rfloor$ and $w_b=m_K(T,i^b)$. We have $w_1>\delta w_0$. The single-count case of (1) gives
$$w_b(w_{b+1}+(l-b-1)w_{b+2})\ge (l-b)w_{b+1}^2.$$
By [022's ratio induction](r28_private.md), for $j=\lfloor\delta eN_i/16\rfloor\le\delta l/4$,
$$p(T,i^j)\ge w_j\ge m_K(T)(\delta/2)^j.$$
This contradicts the grouped cycle bound in 021. Specifically its extra part per group isolates all marked cycles, the identity permutation contributes at least $2^{|T|}p(T,i^j)$, every other contribution is nonnegative by $p\ge0$, and interpolation bounds their sum by $C_T(\delta/8)^j$ with fixed $C_T$. Nothing in that bound uses a sign law beyond nonnegativity and boundedness of the surviving p values.

Finally insert a good length x tending to zero and shorten an original entry by x. At fixed arity n, all terms marking x together cost at most $2\cdot 3^n p((x))$. The remaining terms converge weakly on each open chamber by translation in a compactly supported test, transferring the shortening to an unmarked original entry in each term. Full parity reverses, so the nonnegative padded densities converge weakly to $2-a$. This gives the asserted cap outside the null set of ties.

Replay `python3 -B r28_power.py` with its JSON for 4,590 exact support coefficients and illustrative finite degree cutoffs. Controls `--red` and `--red-gap` lose the new-slot multiplicity and the strict growth gap respectively. The general theorem is analytic.
