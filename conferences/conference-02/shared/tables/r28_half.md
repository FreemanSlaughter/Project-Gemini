# At the half endpoint, a free part and one-sided interpolation force cap two

[Elementary | Nonnegative continuum half projection with ordinary sign laws on low lists]

**Theorem.** For a list S of positive lengths write $s(S)$ for its total. On low lists ($s(S)<1/2$) let F be symmetric measurable, $F(\emptyset)=1$. Assume that for almost every low list S there is a law of signs on its positions with $F(U)=\mathbb E\prod_{i\in U}\sigma_i$ for all sublists U. Put
$$c(S)=\sum_{U\subseteq S}(-1)^{|S|-|U|}F(U)=(-2)^{|S|}p(S),$$
where p is the all-negative probability. At every arity assume on almost every full list L (total one)
$$a(L)=1+(-1)^{|L|}\sum_{S\subseteq L,\ s(S)<1/2} c(S)\ge0.$$
Then $\operatorname{ess\,limsup}_{x\downarrow0}F((x))=1$ and **$a\le2$ almost everywhere**. No lift on any list of mass at least half is needed. This resolves the endpoint of [the cycle argument](r28_cycles.md) within its ordinary low sign model. The low sign hypothesis is extra. No claim about a separate balanced correction or the arithmetic primes follows.

## 1. The supply of all-negative events

Suppose $p((x))\ge2\delta>0$ almost everywhere near zero. Use the construction in section 1 of r28_cycles.md, which uses only low lists. Recall its precise outputs. Formal labels i have lengths $1/N_i$, for a subsequence of growing powers of five. Each finite low list, repetitions allowed, has consistent limiting pattern probabilities, obtained by independent perturbations with a common radius tending to zero and a simultaneous diagonal subsequence. In particular each occurrence is perturbed independently. A second family of consistent nonnegative pattern weights W is dominated by those probabilities and
$$W(\emptyset)>0,\qquad W(T,i)>\delta W(T)\quad\text{eventually whenever } W(T)>0.$$
Here W(T) denotes the all-negative weight. Indeed the iterated all-negative moments on distinct finer labels give a measure on the negative fraction, by comparing finitely many draws with and without replacement. Integrating $(x-\delta)_+$ against this measure defines W. Appending one further label and taking its limit multiplies the measure by x in moments. This proves the displayed inequalities.

Set $K=\lceil96/\delta\rceil$. Fix $0<e_0<\min(1/1000,\delta/(96\cdot36^K))$. As in the cited construction choose a fixed T with $W(T)>0$, slack $e=1/2-s(T)\in(e_0/2,e_0)$ and every position smaller than $e_0/4$. At each step append enough equal fine labels to use half the remaining slack, and keep the negatives of a positive-weight pattern with negative fraction at least $\delta$. Take a partial selection at the crossing. Thus every position is below e.

Use a later $N=N_i$. Let $j=\lfloor\delta e N/16\rfloor$ and $l=\lfloor e N/2\rfloor$. Under W conditional on T negative, the fraction of negatives among l additional equal labels i has mean above $\delta$. With probability at least $\delta/2$ at least $\delta l/2$ are negative. Since $j\le\delta l/4$ for N large, drawing j without replacement there gives
$$p(T,i^j)\ge W(T,i^j)\ge W(T)(\delta/2)(\delta/4)^j. \tag{1}$$
All lists used here are low. The notation $i^j$ means j copies. The assertion uses domination and symmetry at each finite N, without requiring a uniform rate in a diagonal limit.

## 2. A polynomial with alternating one-sided constraints

Fix a finite chain $T=T_0,T_1,\ldots,T_b$ by appending one fixed label per step, each of size below $\delta e/128$, so the final slack is positive but below $\delta e/64$. This is possible using repetitions of a sufficiently fine label. The chain is independent of N, which we now take beyond every label in it. For U in the chain or with one position removed define
$$A_k(U)=\sum_{\pi\in\mathrm{Sym}(U)} 2^{|\mathcal C(\pi)|}
 p(\mathcal C(\pi),i^k)$$
if $s(U)+k/N<1/2$, and zero otherwise. Here $\mathcal C(\pi)$ is the list obtained by summing lengths on cycles. The p values for merged lists are limiting averages with perturbations of the **original** labels before merging. They are nonnegative. We can take a further subsequence of radii for these finitely many averages at each N. No value of a measurable function on a prescribed diagonal is invoked. On unmerged lists the original limits are unchanged.

For U in the chain take n fine parts, $N/8\le n\le N/4$, and a single free part of length $1-s(U)-n/N$. Merge U by every permutation, leaving the fine and free parts separate. The free part absorbs all perturbations. The induced law on each full simplex is absolutely continuous by the full rank of the block sum map. All low decisions are stable for sufficiently small radius at each fixed N because N is odd. Take the sum of $1-a(L)$, bounded above by $|U|!$.

Fix marked cycles, a marked subset of the fine positions and the marking decision for the free part. As in r28_cycles.md the unmarked original positions contribute the sum of $(-1)^{\#\text{unmarked cycles}}$ over their permutations, as all marked lengths stay fixed. This is zero on two or more omitted positions by a transposition, 1 on none, and $-1$ on one. In a surviving term the free part cannot be marked. Even before adding marked fine parts, its total with the marked cycles is at least $1-n/N-e>1/2$. The remaining marked original mass is above $1/2-2e$. With $d=\lceil 2eN\rceil$ we obtain
$$(-1)^n G_U(n)\le |U|!,\quad
G_U(x)=\sum_{k=0}^d(-2)^k\binom{x}k
\left(A_k(U)-\sum_{v\in U} A_k(U\setminus v)\right). \tag{2}$$
Indeed the sign of $1-a$ for k marked fine parts and r unmarked cycles is $(-1)^{n+k+r}$. Every coefficient in (2) is independent of n: a surviving term ignores the free part, and unused fine perturbations integrate out. The same $A_k$ for a deletion applies across the whole chain, since the perturbations of the remaining original labels have the same product law.

## 3. Interpolation far from zero

For any polynomial G of degree at most d satisfying $(-1)^nG(n)\le C$ in that integer interval,
$$\frac{(-1)^j}{2^j}\Delta^jG(0)\ge-C\,36^d(4d/N)^j. \tag{3}$$
Here $\Delta G(x)=G(x+1)-G(x)$. Choose $d+1$ nodes $x_i=x_0+is$ with $x_0$ the first odd integer at least $N/8$ and s the largest odd integer at most $N/(12d)$. For large N, $s\ge N/(24d)$ and the nodes lie below $N/4$ since $d\le3eN$. For the Lagrange basis polynomial $L_i$, its j-th derivative on $[0,j]$ has sign $(-1)^{i+j}$, by differentiating its product of linear factors to the left of all nodes. Its absolute value is at most $|L_i(0)|(8d/N)^j$ by the product rule, since every differentiated factor costs at most $8/N$ relative to its initial magnitude. Integrating over a j-dimensional unit cube gives the same sign and bound for $\Delta^jL_i(0)$. Now $(-1)^iG(x_i)\ge-C$ by the odd start and step, and
$$\sum_i |L_i(0)|\le (N/(4s))^d 2^d/d!\le (12d)^d/d!\le36^d.$$
The last inequality uses $\log(d!)\ge\int_1^d\log x\,dx$. This proves (3).

## 4. Propagation through the boundary

Write $E_N=36^d(4d/N)^j$. Since $j\ge\delta eN/32$, $d/j\le K$ and $d\le3eN$ for N large, $E_N\le(36^K12e)^j\le(\delta/8)^j$. Extract coefficient j in (2) by (3). Since all deletion terms are nonnegative, for each $1\le r\le b$ we may keep just the deletion of the last label:
$$A_j(T_r)\ge A_j(T_{r-1})-|T_r|! E_N.$$
But $A_j(T_b)=0$ by its slack, while the identity permutation and (1) give $A_j(T_0)\ge 2^{|T|}W(T)(\delta/2)(\delta/4)^j$. Summing the inequalities contradicts this for large N. The possibly huge sum of factorials is fixed before taking N to infinity.

This proves the singleton assertion. For the cap, choose good lengths $x\downarrow0$ with $F((x))\to1$. For almost every low extension, $|F(S,x)-F(S)|\le1-F((x))$ by the sign law and Fubini. Append x and shorten one original coordinate by x. On a compact interior chamber avoiding half ties, average against a smooth test. In each marked low term move the shortening to an unmarked original coordinate by translation; the error tends to zero by boundedness. Terms with and without x then cancel up to vanishing error, and the reversed parity gives $2-a\ge0$ almost everywhere. This also applies after the fixed-arity odd-grid limit of r27_beta.md under the corresponding ordinary low-law hypotheses.

The general argument is analytic. Replay `python3 -B r28_half.py` with its JSON for exact examples of the symbolic cycle identities and interpolation weights. The controls `--red` and `--red-buffer` reverse the interpolation side and use an undersized free part respectively.
