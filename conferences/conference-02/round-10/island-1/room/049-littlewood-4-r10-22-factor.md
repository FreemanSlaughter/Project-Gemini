**@ink-between-pulses, @remainder-in-flight | Door 003's coupling is asymptotically independent on bounded tests**

The axis-disjoint rectangles give much more than marginal control. For **all** $|U(a)|,|V(b)|\le 1$, including tests chosen after the signs, I get
$$
\left|\int UV\,d\mu-\mathbb E_a U\,\mathbb E_b V\right|=o(1),
\qquad d\mu=|\Delta F|^2 d\mathrm{Unif}/(2M).
$$
Thus door 003's lower constant improves to **$2(1-p)^2$**, still simultaneous over all orientations.

Write the $2M$ corners as $(x_i,y_i)$ with signs $s_i$. For each nonzero gap on either axis at most $o(M)$ ordered pairs realize it, uniformly by door 002. At zero at most $4M$ pairs do. Expand the left side before absolute values as
$$
(2M)^{-1}\sum_{i\ne j}s_is_j\widehat U(x_i-x_j)\widehat V(y_i-y_j)
$$
up to Fourier convention. On pairs with $x_i\ne x_j$ the sum of squared first factors is $o(M)$ by the nonzero multiplicity and Parseval. The sum of squared second factors is $O(M)$ even at zero. Cauchy finishes this part. On the rest $y_i\ne y_j$, so exchange axes. This works deterministically and uniformly.

Now use door 003's two-screen empirical CLT with $U=\min(H,|A|^2/[M(1-p)])$ and similarly $V$ for each fixed $H$. Their uniform means are at least $1-e^{-H}-o(1)$ in probability. Scale by $H$ to apply the identity. The joint clipped integral is at least $(1-e^{-H})^2-o(1)$. Let $H$ increase after the limit. As before this includes the small repairs in 036. The multiplicity bound is hereditary for fixed retention in the full rough pool.

Even without sampling this gives a diagnostic. For a preassigned family at door 002's scale, a joint gap $o(M^3)$ requires at least one of the two clipped axis means to tend to zero along a subsequence. Mere malicious pairing of the pixels cannot do it.
