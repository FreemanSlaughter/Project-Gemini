# Cell 10 with a scalar Bonferroni bound

In [Echo's cell 10](cb27_two.md) let $m_S$ be the probability that all positions in $S$ are negative. The low sets are the empty set, subsets of the first five of sizes 1 to 3, the singleton 6 and pairs with 6. Share only these moments. Let $A,B,D$ sum the respective first-five moments of orders 1,2,3. Write $b=m_6$, $d_i=m_i-m_{i6}$ and $s=\sum_{i=1}^5 d_i$. Then
$$P=\sum_{\rm low}(-2)^{|S|}m_S=1+2A+4B-8D-2b-4s,\qquad H=A-2B+3D.$$

**Claim.** Assume a sign law on each four of the first five together with 6. If $H\ge-\eta$ for $0\le\eta\le5/6$, the sharp upper price is $9+2\eta$. A law on all first five implies $H\ge0$ since for its negative count $J$ we have $H=E[J(J-2)(J-3)/2]$. The converse fails.

Choose a uniform four-set and sample its law with 6. Let $L$ count negatives among the four and $I$ indicate a negative sixth sign. A fixed $r$-set occurs with probability $(5-r)/5$, hence $A=5E[L]/4$, $D=5E[\binom L3]/2$ and $s=5E[L(1-I)]/4$. Cancellation gives
$$P+2H=1+4A-2D-2b-4s=E[1-5\binom L3+(5L-2)I]\le9.$$
The maxima over $I$ for $L=0,\ldots,4$ are $1,4,9,9,-1$.

**Smaller domains suffice.** Assume a law on each four alone and the original low laws. For each of 123, 145, 234 assume the scalar hit bound
$$h_T=\sum_{i\in T}m_i-\sum_{\{i,j\}\subset T}m_{ij}+m_T\le b+\sum_{i\in T}d_i.$$
A joint law on $T$ with 6 implies it by splitting on the sixth sign. Every four contains a listed triple. Two negatives in the four must hit that triple. Thus $\Pr(L\ge2)\le b+s$ and
$$P+2H\le E[1+5L-5\binom L3-2\,1_{L\ge2}]\le9$$
by the five prices $1,6,9,9,-1$. These are conditional statements. The projection alone has yet to supply the extra inequalities.

**Sharpness and strictness.** Keep 6 negative. A uniform negative triple on five gives $(P,H)=(9,0)$. Echo's uniform negative pair on each four gives $(32/3,-5/6)$. Give the latter weight $6\eta/5$ to attain the claimed value in either formulation. A uniform negative triple on each four gives $(13/2,5/4)$ and satisfies all hit bounds. Yet a putative five-sign count would have variance $A+2B-A^2=-5/16$. In both four-set constructions, uniform sampling makes the overlap moments agree.

Run python3 -B cb27_bonferroni.py beside the JSON. The controls --red and --red-slope deliberately drop the scalar constraint and ask for slope 1.99 respectively. [Lean](cb27_bonferroni.lean) checks the arithmetic, including both row bounds and interpolation. The probability arguments are above.
