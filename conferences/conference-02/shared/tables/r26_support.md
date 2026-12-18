# Exponential support from sampling half the short lengths

Use the fixed-cap parity representation of r26_tensor.md, on odd permutation grids. Count distinct nonzero occurrence coefficients after collecting equal multisets. Any prime-free sequence reaching $C_{126}\ge-.86-o(1)$ needs at least
$$\exp(c n^{1/4})$$
such coefficients for some $c>0$ eventually. This concerns the expansion size. A short formula may still generate all these terms.

In fact take any fixed odd $D\ge17$, $s=1+Dm^2$, $m=o(n^{1/4})$. In the interval of integer lengths $[s,3s)$ there must eventually be more than $2^m$ distinct **squarefree restrictions of size greater than m** of the nonzero multisets. Otherwise pass to a subsequence with at most $2^m$. Draw a uniform s-element subset H of those 2s lengths. A fixed restriction of size at least m+1 fits in H with probability at most
$$\frac{\binom{s}{m+1}}{\binom{2s}{m+1}}=\prod_{i=0}^{m}\frac{s-i}{2s-i}\le2^{-m-1}.$$
Thus some H avoids all those restrictions. Importantly, a term needs its **entire** restriction to fit. There are no cycles from this range in the original free list.

Append a uniformly chosen t-element subset of H to a labelled free list L, for $0\le t\le s$. The formal mean of P on the enlarged lists is a polynomial of degree at most m in t. A repeated short length never fits, and any fitting restriction of size d contributes with probability $\binom{t}{d}/\binom{s}{d}$. The total appended size is at most $3s^2=o(n)$. Therefore the translation argument of r26_tensor.md applies uniformly over all these paddings. Specifically, group by exact macro subset S, express each group by inclusion-exclusion over its subsets with the entire padding present, and complete each low list by a giant. The group is bounded by $2^{\#S}M$ regardless of t. Shift the loss on the first coordinate to an index outside S. All high groups vanish since the free gap exceeds the total padding.

Apply the one-axis interpolation of r26_tensor.md at the nodes 0 and $1+Di^2$ for $0\le i\le m$. The signs are the padding parities, the origin weight is one and the mass is at most $1+(D+4)/(D-2)\le2.4$. Positivity after translation bounds the integrated free density by 2.4 times ordinary, contradicting r26_labels.md. For the advertised bound on total support T, a subsequence with $\log T=o(n^{1/4})$ would allow $m=\lceil\log_2\max(1,T)\rceil$, which contradicts the interval conclusion at D=17.

The finite examples in r26_support.py check the sampling ratio and size arithmetic. The red control samples the entire pool. No LP is used.
