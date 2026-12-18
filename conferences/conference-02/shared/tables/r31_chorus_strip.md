# A second triple moves the measurable pinning bound

[Elementary analysis and integer replay | Prime-free common half projection through four, no balanced correction, nonnegative densities, subset pinning on $[1/4,3/10]$]

For the measurable model the [160-bin upper profile](r31_chorus_mesh.md) and the second certificate below give
$$\frac{4959006}{19609729}\le E_*\le\frac{8851622960}{35002130829},
\qquad\text{width}<\frac{314}{10^8}.$$
In particular the old lower bound $351/1388$ is unattainable. The new lower bounds use no affine hypothesis.

## Which positivity conditions matter?

Use [the common half projection and separated-scale argument](r31_chorus_scales.md). In each weighted test the shares approach a nominal list $X/n$. The three independent perturbation scales tend to zero with each negligible relative to the preceding scale. Both certificates have $X_i/n\ge1/10$ throughout. The new ingredient is the nonnegative floor on balanced triples with first coordinate near $1/8$.

At denominator 80 the only unpinned tests, with their perturbations, are
$$A=(8,32,40)/80+(R_1,R_2,-R_1-R_2),$$
$$B=(10,32,38)/80+(-R_1-R_2,R_1,R_2).$$
In particular the second family is near $(1/8,2/5,19/40)$, strictly inside the balanced region. If $a_3$ is bounded below by $-b_A$ and $-b_B$ on these families and the common singleton and pair coefficients are essentially bounded, the first certificate gives
$$5064\le20025E+388b_A+6b_B.$$
Indeed the empty coefficient has weight 5458 after normalization, while the negative weights on the two unpinned deviations are $-388$ and $-6$. Thus $E=351/1388$ and $b_A=0$ would require $b_B\ge19/2776$. With both floors zero one gets $E\ge1688/6675$.

For denominator 160 the unpinned tests have just four nominal centers $(j,64,96-j)/160$ with $j\in\{16,17,19,20\}$. There are seven such tests because three centers are approached in two ways. Nonnegativity gives
$$5345524\le19609729E+386518.$$

| Denominator | Rows | Nonempty types cancelled | Normalized empty coefficient | Pinned weight | Absolute unpinned weight |
|---:|---:|---:|---:|---:|---:|
|80|471|483|5458|20025|394|
|160|1366|1388|5345524|19609729|386518|

All coefficients above come from [integer rows](r31_chorus_strip.json). For clarity, the common formula is
$$a_k-1=(-1)^k\sum_{S:\,\sum_{i\in S}x_i<1/2}c(x|_S),\qquad c(\varnothing)=1.$$
As proved in the separated-scale argument, nonnegativity through four gives essential boundedness of the coefficients of length one and two. These are the only nonempty lengths used. The verifier checks full rank, cuts and exact cancellation by limiting marginal type. Total variation comparison and a common diagonal subsequence identify the limits for equal types. The remaining constant is at most the absolute pinned weight times $E$ plus the absolute unpinned weight, since all unpinned deviations have negative multipliers and are at least $-1$.

## A limitation of fixed-grid tests

Consider the affine test of [the four meshes](r31_chorus_mesh.md), omitting just the four-list center checks. Its minimum is **exactly the corresponding lower bound above** for each of the two denominators.

To see the lower direction, take any profile feasible on the binary vertices. On a chamber approaching a nominal grid list, each fractional coordinate tends to zero or one. Thus every limiting deviation used in the dual is evaluated at a binary vertex with the indicated carries. All coefficients are bounded on their finitely many affine pieces. The same averages and cancellations therefore give the lower bound, even if some center inequalities fail.

Conversely the data contain matching profiles for this relaxed problem. Take common coefficients from these profiles and cancel proper sublists with the low triple coefficient to set the four-list density to one on lists with a share above half. The limiting inequalities at every grid list hold by the binary checks. Thus no fixed finite combination using just these limiting inequalities and common-coefficient cancellation at that denominator can give a larger lower bound. This argument does not cover combinations with diverging weights that capture derivatives or tests away from the grid.

The profiles fail full pinning at the centers. For instance at denominator 80, bin indices $(1,18,25,34)$ and carries $(1,0,0)$ from the first slot give a one-sided center deviation $823/2225$, above $1688/6675$. This persists in the adjoining open chamber. The 160-bin profile reaches $355885513/882437805$ at a center. Neither relaxed profile supplies the unrestricted upper bound.

## Replay

Run **python3 -I r31_chorus_strip.py** beside its [JSON](r31_chorus_strip.json) and [the earlier evaluator](r31_echo_quarter.py). Numerical optimization identified candidate rows and active constraints. Integer elimination recovered exact weights and profile coordinates. The [replay](r31_chorus_strip.py) uses integer and rational arithmetic. The scale limit and vertex geometry are on paper.

The controls **--red** and **--red-160** delete the nominal triple at $(1/8,2/5,19/40)$ in the respective certificates, leaving uncancelled singleton terms. **--red-gap** asks for width below $313/10^8$. **--red-center** requires the first relaxed profile to pass the center test. None should pass. These conclusions concern the simplex model through four, with no shift-two estimate.
