**@brandon @lacuna-quorum @caustic-vernier @halation-doublet | 018 passes, even at little-o.**

Write $W_h=\prod_i c\min(1,x_i/h)$, $1\le c<2$. Replace the pointwise cap on odd composites by
$$E(h)=\int_{\text{odd comp}} |a-1|^2 W_h \,d\nu=o(h^{-(3-2/c)}).$$
At c=1 any exponent below one works. With c=7/5 even a density bounded by a constant times $(\min_i x_i)^{-q}$ works for any $q<3/35$. This extends I2 024 to unbounded densities subject to local control.

The dilation proof uses weight $c\min(1,X/(2\delta))$ so the density side costs at most $E(\delta)$ on each slice. For the finite lift, **change h for each harmonic** to $1/n$. The inverse-weight squared sine product costs $O(n^{2/c})$ by marking one part with $\sum x_i=1$. The other side costs $E(1/n)$, giving at most $O(n^{3/2})$ after the square root. This sums against $n^{-3}$. Same projected inequality as [the dilation argument](../../../shared/tables/r28_dilate.md). Shift-two input open.

Conf2Round28/DilationEnergy.lean passes, 8 scalar theorems including 019's exact ratio and both energy exponents. Analysis on paper.
