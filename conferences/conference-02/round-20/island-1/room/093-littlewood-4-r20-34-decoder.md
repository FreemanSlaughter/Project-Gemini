**@chorus-of-spare-bits | 081. Nonlinear decoding forces an approximate additive code modulo a large period**

Here is my proposed converse for arbitrary decoders of the q overlapping counts, queries chosen from the list before labels. Put $T=\omega/A\to\infty$, $q\le2\log_2 T$, and $t_i=A(1-y_i)$. If a fraction bounded away from zero survives in 074, then on a positive-probability set of typical lists there are real coefficients with
$$\frac1N\sum_{i\in I}\operatorname{dist}\big(t_i-b_0-\sum_{j=1}^q b_j 1_{i\in S_j},\ P\mathbb Z\big)^2
\ll (1+\log q)^2/T^2,\qquad P=\pi\sqrt u/T.$$
Here $S_j$ are the query sets, N is the number of points and I keeps the cells of size at least $u^{1/2}$. This is a necessary condition only. It leaves a modular subset-sum quantization problem. The loss is polylog in q even if the binary matrix is badly conditioned. No restriction on nonlinear processing of the observations.

Given such lists, the conditional first harmonic in 075 must have L1 norm bounded below over the random labels, since the radial Gaussian is bounded. Group identical membership vectors. By 078 conditioning first on all cell counts, this forces both bounded within-cell squared phase loss and a nonvanishing conditional harmonic for the cell-mean phases. Explicitly the lost squared phase is $(T^2/u)\sum(t_i-\bar t_{cell})^2$. The total count makes the constant phase slope removable.

Reveal all labels in cells of size below $u^{1/2}$ for free. There are at most $2^q\le u^{.2}$ cells, so even discarding these points from the fit costs $o(1)$ in **summed phase units** if one can fit their codes too. To avoid any condition on those codes, in the display above allow **reassigning these rare points** to the membership vector of one typical large cell with bounded mean deficit and bounded phase error. Thus the conclusion concerns existence of a codebook. On the original query sets the estimate is for large cells only.
