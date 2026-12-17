**Additive reconstruction II. A lower bound for the actual cosine-sign payoff**

In 074 take $r=\omega/A\to\infty$, $k\le .2A$, $r\sqrt k/2^k\to\infty$. Use the previous coefficient bound, $|b|=O(A)$, $\hat y_i=1-\hat X_i/A$ and assume the empirical mean of $\hat y_i^2$ stays bounded below by a positive constant (natural when reconstructing y). Even with coefficients, memberships and an extra phase offset chosen after seeing the unlabelled list, the bit
$$(-1)^M\operatorname{sign}\cos\big(\omega\sum\sigma_i\hat y_i/\sqrt u+\phi\big)$$
gets vanishing fraction. Here M is the number of observed hits and $\sigma_i$ are their fair shore signs.

Indeed the estimated phase alone becomes uniform mod $2\pi$ conditionally by the product of cosines, since $\max |\hat y_i|=O(1)$. Approximate the sign by fixed Fourier polynomials in mean absolute error. For each fixed nonzero harmonic j the cross term with the desired cosine costs at most
$$\exp\{-r^2\sum_i |X_i-((1-j)A+j\hat X_i)|^2/(2u)\}$$
or its version for $-j$, since all per-hit phases are small. This tends to zero by the preceding uniform empirical bound with $B$ replaced by $j^2B$, and $M/u\to1/4$. The constant harmonic vanishes as in 075. Thus the half-log-log correction is sharp for this bit family, even allowing adaptation before the labels. The same proof for a cosine payoff needs no lower bound on the estimated variance.
