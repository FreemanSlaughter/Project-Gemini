# Full-list sign laws without a global mixture

[Elementary | Nonnegative half-projection with a sign law separately on each tiny full list]

Normalize size to one. Let F be symmetric measurable on low lists (total strictly below half), with $F(\emptyset)=1$. Use occurrence sums
$$c(S)=\sum_{U\subseteq S}(-1)^{|S|-|U|}F(U),\qquad
a(L)=1+(-1)^{|L|}\sum_{S\subseteq L,\ s(S)<1/2}c(S).$$
Suppose $a\ge0$ almost everywhere on each full simplex. Fix $\rho>0$. On almost every full list consisting of parts below $\rho$, require a joint distribution of signs $\sigma_i\in\{-1,1\}$ such that
$$F(S)=\mathbb E\prod_{i\in S}\sigma_i\qquad(s(S)<1/2).$$
This distribution may depend on the entire list. High moments need no consistency across lists. The projected density is required to be nonnegative only after taking the expectation.

**Theorem.** The essential upper limit of $F((x))$ at zero is one. If low sign laws also exist on almost every arbitrary low list (one law for its full set of positions and all sublists), then **$0\le a\le2$ a.e.** In particular this applies if the full sign assumption holds for all sizes. The result concerns the projection itself. It does not force sign representability or control an additional balanced correction.

## A countable reduction

Low sign laws on tiny lists follow by filling the remaining mass with enough tiny parts and using Fubini. On any low list its sign law is unique by subset inversion. Write $p(T)$ for the probability that every sign in T is negative. Then $c(T)=(-2)^{|T|}p(T)$.

Suppose $p((x))\ge\epsilon>0$ a.e. near zero. Shrink $\rho$ accordingly. Choose integers $N_i=5^{i+i_0}$ with $1/N_1<\rho$. We will work with formal labels i of mass $1/N_i$, allowing repeats. The following limiting data exist.

* On every low label list there are consistent sign probabilities with singleton negative probability at least $\epsilon$.
* Take any fixed low list T with r labels and fill its remaining mass by units $1/N_i$ at a later scale i. Designate one unit as compensator. On this full list there is a sign law matching the limiting low probabilities on subsets avoiding the compensator. With J the random set of negatives, it satisfies
$$\mathbb E S\le1,\qquad S=\sum_{U\subseteq J,\ s(U)<1/2}(-2)^{|U|}.$$

Indeed average low laws over independent uniform intervals of radius h around each nominal length, with h tending to zero. Extract a common diagonal subsequence over the countably many low lists. Their laws respect all deletions. For each fixed full list sample all positions independently in these intervals except the compensator, which takes the remaining length. This has a density on the simplex. The nominal integer weights in units of $1/N_i$ are all odd and total $N_i\equiv1\bmod4$. Hence the list has odd cardinality and no half tie, with unchanged low masks for sufficiently small h. The full projected nonnegativity inequality is precisely $\mathbb E S\le1$. The vector of noncompensator low moments belongs to the compact convex image of sign laws satisfying that inequality, so averaging and taking limits preserves feasibility. This avoids any selection of a measurable family of laws. No values of F on isolated diagonals have been used.

## Passing a negative frequency to finer scales

Keep the notation p for the limiting data. For every low T let $m_0(T)=p(T)$ and recursively
$$m_{j+1}(T)=\lim_{i\to\infty}m_j(T,i).$$
At each recursion pass to a further infinite subsequence simultaneously for all T, then take the diagonal sequence. All limits hold there. For any fixed finite list of additional distinct indices sent to infinity by successive limits (largest index first), the probability of all negatives on T and on any j of those indices tends to $m_j(T)$. Eventually all lists used in any fixed such limit are low.

These numbers are moments of a positive measure $\mu_T$ on $[0,1]$ of mass $p(T)$. Indeed on k additional indices take the limiting distribution of their negative fraction restricted to T all negative. It exists by finite inclusion-exclusion. Its j-th moment differs from $m_j(T)$ by at most $\binom j2/k$ for $k\ge j$, by sampling positions with replacement. A weak subsequential limit gives the assertion. The same construction for exact sign patterns on T gives positive measures adding to $\mu_\emptyset$, consistent under restriction by uniqueness of moments on a compact interval. Polynomial approximation also gives
$$\lim_i\int g\,d\mu_{T,i}=\int xg(x)\,d\mu_T$$
for every continuous g.

Put $\delta=\epsilon/2$, $g(x)=(x-\delta)_+$ and $W(T)=\int g\,d\mu_T$. Then $W(\emptyset)>0$. Weighting each exact pattern by its corresponding integral gives consistent positive subprobability laws dominated by the original low sign laws. Thus whenever $W(T)>0$, eventually
$$W(T,i)\ge (3\delta/4)W(T).$$
Write $e=1/2-s(T)>0$. Append $l=\lfloor eN_i/2\rfloor$ identical labels i to T, so the list remains low. Under the weighted law conditioned on T negative, the new negative fraction X has mean at least $3\delta/4$. Hence some exact pattern of positive weight has at least $\delta l/2$ negatives. Retain just these negative positions and T. Its W is positive and its slack e shrinks by a factor at most $1-\delta/6$ for large i. Iterate a finite number of times until a fixed low T has
$$W(T)>0,\qquad 0<e<\delta/32.$$

## The final full list

At a later scale write $N=N_i$, $M=(N-1)/2$, $d=M-Ns(T)=eN-1/2$ and $n=M+d$. Use the full law with T, n designated units and the compensator. Let Y be the negative fraction on the n designated units. For any fixed positive integer j,
$$\mathbb E[1_{\{T\ {\rm negative}\}} Y^j]\ \ge\ W(T)(3\delta/4)^j-o(1).$$
In fact the moment equals that using only l designated units up to $O(j^2/l)$: distinct samples give the same low joint probability $p(T,i,\ldots,i)$, and collisions cost the stated error. The l-unit law dominates its weighted version, to which Jensen applies. Taking j large enough that $(\delta/4)^j<W(T)(3\delta/4)^j/2$ gives probability bounded away from zero for T all negative and $Y\ge\delta/4$.

Now fix the signs and let q be the number of negative designated units. Group S by the subset of the r special T positions and the compensator selected among the negatives. If their integer weight is w, the remaining cutoff $h=M-w$ has the parity of the number selected. Each group is therefore the positive factor $2^{\#\text{selected}}$ times
$$H_h(q)=(-1)^h\sum_{j=0}^h(-2)^j\binom qj\ \ge -1.$$
For the inequality, pair backwards up to the peak of the magnitudes, or subtract the decreasing alternating tail after the peak from the complete sum $(-1)^q$. On the event just found, select all of T and omit the compensator. Then $h=d$, and $q\ge2d$ for large i by the slack choice. Successive magnitudes up to d increase by at least two, so $H_d(q)\ge2^{d-1}$. Consequently
$$S\ge -3^{r+1}+1_{\{T\ {\rm negative},\ Y\ge\delta/4\}}2^{r+d-1}.$$
As $d\to\infty$ this contradicts $\mathbb E S\le1$. This proves the first claim.

For arbitrary low lists with a sign law,
$|F(U,x)-F(U)|\le 2\Pr(\sigma_x=-1)=1-F((x))$.
Hence the last insertion argument of r27_mixture.md applies. In brief, shorten one macro by x and append x along good lengths with singleton mean tending to one. On a compact smooth test avoiding half ties the paired low terms replace $F(U)$ by $F(U,x)$ with vanishing error. Transfer the shortening to a coordinate outside each proper low subset by translating the test. The longer projected density then tends weakly to $2-a$, giving the bound.

## Finite illustration and failure of a weaker step

For 4097 units of total mass, use four 497s and 2109 ordinary units, with no need to distinguish a compensator in this pointwise test. Under any full sign law with $\mathbb E S\le1$, the probability of all four marked signs negative and at least 120 negative units is below $10^{-17}$ by the geometric estimate. Direct minimization improves this to $7\cdot10^{-53}$. The exact verifier checks all 10,550 count pairs.

For five equal parts the low sets have size at most two. Assign every pair exactly one negative sign uniformly. This is consistent on all low lists, but has no full joint law. The formal signed sum is $1-5=-4$ and the projected density is 5. This falsifies the full signed lower bound from low consistency alone on that row. It is not a global counterexample. Run python3 -B r27_tower.py. The --red control demands the failed lower bound, and --red-prob demands an extra digit from the coarse estimate.
