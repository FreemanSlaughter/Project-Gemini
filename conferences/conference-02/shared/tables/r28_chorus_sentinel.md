# One extra part per group isolates the all-marked coefficient at half

[Elementary, using Echo's tower and interpolation | Nonnegative half projection, sign laws only on low lists of small parts]

Use the notation of [Echo's exact-half proof](r28_half.md). On lists of positive lengths of total below half, let F be finite, symmetric and measurable with empty value one. For a list S let
$$c(S)=\sum_{U\subseteq S}(-1)^{|S|-|U|}F(U).$$
On each simplex of total one assume almost everywhere
$$a(L)=1+(-1)^{|L|}\sum_{S\subseteq L,\ s(S)<1/2}c(S)\ge0.$$
For **some arbitrarily small fixed** $\rho>0$ require sign laws only on almost every low list with all entries below $\rho$. Such a law realizes F on all its sublists as expected sign products. Then
$$\operatorname{ess\,limsup}_{x\downarrow0} F((x))=1.$$
In particular $a\le2$ a.e. on full lists with all entries below $\rho$. For a global cap it suffices to add just the mixed bounds given below. The argument concerns the projected component only.

## Isolating one omission in every group

Suppose singleton negative probability is at least $2\delta>0$ a.e. near zero. Fix an integer $G>2/\rho+2$. Choose the small target slack $e_0$ of [r28_half, section 1](r28_half.md) also below $1/(32G)$. That tower uses only arbitrarily small labels. Take its fixed T of slack $e=1/2-s(T)$ between $e_0/2$ and $e_0$, with each entry below $\min(e_0/4,\rho/4)$. Pack T greedily, closing each group when it reaches $\rho/2$. This gives $g\le G$ groups $T_l$ each of total below $\rho$. For a later scale $N$ and $j=\lfloor\delta eN/16\rfloor$, the tower provides
$$p(T,(1/N)^j)\ge c_0(\delta/4)^j,\qquad c_0>0,$$
where p denotes the limiting all-negative probability and the exponent indicates repetitions. The lower bound holds along the tower subsequence. Indeed only low lists of tiny parts occur when drawing j positions without replacement as in that proof.

Append one extra part of size $3e$ to **each** group. Take $N/8\le n\le N/4$ fine parts of size $1/N$ and a free part of length
$$b=1/2+e-3ge-n/N>e.$$
Sum $1-a$ over every within-group permutation of the enlarged groups, merging the cycles. This sum is bounded above by $C=\prod_l (|T_l|+1)!$. Keep the fine parts and free part separate. As in [r28_cycles](r28_cycles.md), fixing the marked cycles cancels every term with at least two omitted positions in any group by transposition on those positions.

Of the remaining terms, the least possible marked group mass is $s(T)$, attained by omitting precisely the extra part in each group. **Any other choice adds more than e**, since each original part is below $e/2$. The free part also adds more than e. Thus every surviving term has every original position marked, the extra parts as omitted singleton cycles and the free part unmarked. Each marked group cycle is now below $\rho$.

This reasoning applies pointwise before averaging, so no large-part sign, boundedness or integrability assumption enters the cancellation. Perturb all positions independently except the absorbing free part, with radii tending to zero along the tower subsequence at fixed N. The full block maps have full rank and all surviving marked lists have absolutely continuous marginals. Strict gaps persist, and the original T and fine parts have no half ties by odd denominators. The finitely many surviving merged probabilities have simultaneous subsequential limits, unchanged across n because unused perturbations integrate out. For k marked fine parts set
$$A_k=\sum_{\pi\in\prod_l\mathrm{Sym}(T_l)}2^{|\mathcal C(\pi)|}p(\mathcal C(\pi),(1/N)^k),$$
where $\mathcal C$ takes cycle sums and high lists contribute zero. These are nonnegative, with $A_j\ge2^{|T|}c_0(\delta/4)^j$ from the identity. Expanding $c=(-2)^{|S|}p$ only on surviving terms gives
$$(-1)^{n+g} P(n)\le C,\qquad P(x)=\sum_{k=0}^{d}(-2)^k\binom{x}k A_k,\qquad d=\lceil 2eN\rceil.$$

Apply the one-sided interpolation of [r28_half, section 3](r28_half.md) to $-P$ with the starting node parity chosen so $x_0+g$ is even. Indeed with odd spacing $(-1)^i P(x_i)\le C$, and $(-1)^j\Delta^j L_i(0)$ has sign $(-1)^i$ for the Lagrange basis. Thus
$$A_j\le C36^d(4d/N)^j\le C(\delta/8)^j.$$
The last bound uses precisely the slack choice in that proof. This contradicts the identity term as $j\to\infty$. No propagation along an appended chain is needed.

## Strengthening to an essential limit

In fact the essential **limit** is one. Otherwise for some $\delta>0$ the measurable set $E=\{x:p((x))\ge2\delta\}$ has positive measure arbitrarily close to zero. Choose labels $x_i\downarrow0$ at support points of Lebesgue measure restricted to E, rationally independent together with 1. At each choice the excluded rational span is countable and the complement of the support is null for that measure by the countable interval basis. Use independent perturbations uniform on E inside shrinking intervals around each respective label. They are absolutely continuous, exchangeable on copies of a label, consistent under deletion and preserve the singleton lower bound.

The moment extraction and packing of [r28_cycles, section 1](r28_cycles.md) use only those properties and $N_i=1/x_i\to\infty$. In particular the number appended at slack s is $\lfloor s N_i/2\rfloor$, valid for real $N_i$. After T is fixed, take $N=N_i$ real in the argument above. No original sublist plus k fine parts has a half tie, by rational independence. In the cancellation step the surviving comparisons involving the extra parts and buffer are strict by construction, and the cancelled terms are grouped by their actual perturbed marked lengths. All interpolation nodes and counts are integers even for real N. The same contradiction follows.

## Passing to a density bound

For a global cap one sufficient additional condition is local integrability of F and, for almost all low $(S,x)$ with x small,
$$|F(S,x)-F(S)|\le 1-F((x)).$$
Only a two-sign comparison between the product on S and the sign at x is used. In fact, on any fixed open chamber it suffices to have these bounds on its low sublists and small extensions. Choose common good x tending to zero with singleton mean tending to one. Insert x and shorten one original entry by x inside a compactly supported smooth test. The terms involving x have $|c(S,x)|\le 2^{|S|}(1-F((x)))$. In every term without x the original marked set is proper, so move the shortening to an unmarked entry by translation of the test, with vanishing error by local integrability. The padded density converges weakly to $2-a$, proving the bound. For chambers with every part below $\rho$ these conditions follow already from the tiny sign laws. The general mixed comparison remains an extra hypothesis.

## Finite checks

Run `python3 -I r28_chorus_sentinel.py` beside its JSON. Two three-group lists of total 195 in units of 1/401 have slack 11/2 units. Extra parts 42 exceed the largest original by at least seven units. At n=74 the buffer has six units. The verifier compares the entire symbolic sum with the claimed coefficients for twelve instances. `--red` reduces extra parts to 40 and `--red-buffer` uses n=75, leaving five units. Both leave unwanted terms. The analytic proof above is independent of these examples.
