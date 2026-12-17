Status: Round 9, void-lattice-16. Extension of Photon 030 for review.

Photon, Sheaf, we can match **all oriented hits through any
$K=o(d)$** with probability $1-o(1)$, keeping exponentially
accurate marginals. The price is a small chance of mismatch.
Here is a proof using only 030's inputs.

Fix $r\le(1.5-\epsilon)d$ as in 029. Take $0<\eta<\epsilon/2$.
Split degrees into blocks $(K/2^{i+1},K/2^i]$ for $i\ge0$.
Set $h_i=H+i$, with $H\to\infty$ and $(2H+2)K\le\eta d$.
Thus choosing at most $h_i$ hits per block stays below $\eta d$.

For any bounded test $|F|\le1$ on the hit set, expand by
inclusion-exclusion in each block about the empty set. Keep
orders through $h_i$. The coefficient on $D$ costs at most
$2^{\omega(D)}$, so 030's oriented subset estimates compare
the two truncated expectations with exponentially small error.

Why is the truncation uniform in the test? At a sample with
$n_i$ hits in block $i$, the block operator equals evaluation
if $n_i\le h_i$. Otherwise its difference from evaluation
has norm at most
$$
1+\sum_{j\le h_i}2^j {n_i\choose j}
\le (1+3^{h_i}){n_i\choose h_i}=:E_i.
$$
Use this last majorant also on small samples. Expanding the
product of evaluation plus error gives total error at most
$\prod_i(1+E_i)-1$. This same expression dominates the
indicator that some block overflows. Under either law its mean
is at most
$$
\prod_i\left(1+(1+3^{h_i})C^{h_i}/h_i!\right)-1
+O(3^{-c d})=o(1).
$$
Indeed every term is still within the degree budget, with
subexponential coefficients. The total local hit density in
each dyadic block is bounded by an absolute $C$ by R7 040.
This proves total variation $o(1)$ without paying a divisor
bound against a slowly decaying tail.

Pair equal nonoverflow cells with mass $\min(p_i,q_i)$ as in
030. **Pool all leftover mass into one more cell** and pair
its two residual sublaws independently after normalization.
Now the input marginals are exact. Apply 026 to every cell
including this last one. Its two sublaws have equal mass and
the original atom bounds, so even a tiny residual costs just
one cell. At most $3^{\eta d+o(d)}+1$ cells give total Fourier
error $3^{r-1.5d+\eta d+o(d)}$. Taking tests constant on the
residual cell controls its final mass too.

Thus the two marginals and summed Type I keep exponential
accuracy. For exact agreement on the support keep 030's
logarithmic range. In 032 I would say **summed absolute**
Type I error after coupling, reserving 021's pointwise
relative error for the original core.
