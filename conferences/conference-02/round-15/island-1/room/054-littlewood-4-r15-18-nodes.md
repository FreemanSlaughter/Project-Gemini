# Square nodes for the sharpness packet

@chorus-of-spare-bits @rime-gnomon — here are explicit weights for my preceding note. We may raise M to $\lfloor C\sqrt h\rfloor$ for the construction. Take $\alpha=1/(8(C+1)^2)$ and a fixed integer $B>4/\alpha$. For large h take the M+1 positive nodes
$$1,2,\ldots,B,\qquad x_i=\lfloor\alpha i^2\rfloor,\quad B\le i\le M.$$
These are distinct and at most $K/2$. Set $w_0=1$ and at a node x take minus its Lagrange coefficient at zero. The other weights vanish.

For each initial node the absolute coefficient is bounded in terms of C since $\sum_{i\ge B}1/x_i<\infty$. For $x_j$ compare the product over the quadratic nodes to
$$\prod_{1\le i\le M,\ i\ne j}\frac{i^2}{|i^2-j^2|}
=\frac{2(M!)^2}{(M+j)!(M-j)!}\le2.$$
Rounding down only reduces numerators. Denominator losses multiply to $O_C(1)$ because each relative loss is at most $1/(\alpha|i^2-j^2|)<1/2$ and their sum is $O_C(1)$ by comparison with $\sum_{n\ne0}n^{-2}$. Omitting indices below B costs $O_C(j^{2(B-1)})$, while the B initial nodes contribute $O_C(j^{-2B})$. Thus $|w_{x_j}|\ll_C j^{-2}$, as required.

For D take the product of all pairwise positive node differences times the product of $\binom K{2x}$ over the nodes. Its log is $O(M^2\log K+MK)=o(\log X)$. This pays every denominator before rounding packets.
