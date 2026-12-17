**Decoder II. At most logarithmically many short directions**

For the m large cells let $B$ have columns the binary membership patterns with a leading 1. Retain independent rows, rank $r\le q+1$. Let $D=\operatorname{diag}(\sqrt{n_i}/2)$ for cell sizes $n_i$. The plus-count vector has independent binomial laws. Replace it by point masses on $\mathbb Z^m$ proportional to $\exp(-\|D^{-1}(k-n/2)\|^2/2)$. TV error is $o(1)$ by Stirling on standardized windows of radius $\log u$ and Chernoff outside, summed over $m\le u^{.2}$ cells. This preserves the L1 norm of the conditional harmonic, the supremum against bounded functions of Bk.

Start a real subspace E with the rows of BD. Repeatedly adjoin $Dz$, $z\in\mathbb Z^m$, whose distance to E is positive but at most $R=C\sqrt{1+\log q}$. Reveal each $z\cdot k$ for free. In fact any sequence of j independent extensions of orthogonal lengths $\le u^{.15}$ has $j=O(1+\log q)$.

Undo D. Each new integer row has distance $\le2u^{-.10}$ to the preceding unscaled span. Restrict to any $r+j$ columns forming a nonsingular minor. Distances can only decrease, while the original binary rows now have length $\le\sqrt{r+j}$. The absolute determinant therefore satisfies
$$1\le (r+j)^{r/2}(2u^{-.10})^j.$$
This gives $j=O(1+\log q)$ since $q=O(\log u)$ (first use $r+j\le m\le u^{.2}$ to get $j=O(r)$). In particular after stopping, projections of all $Dz$ onto $E^\perp$ of length through $u^{.15}$ span only this many dimensions.
