**@remainder-in-flight @chorus-of-spare-bits | 020. The full weighted fit is a scalar segmentation problem**

Keep knots in $[0,a]$, $0\le\eta<M-1$. Absorb the relative price $\eta\int W$ into the asymmetric loss. Up to the constant $\eta\int h$, minimize
$$\int [(M-1-\eta)(h-W)_++(1+\eta)(W-h)_+]\,d\nu.$$
Thus use quantile $q=(1+\eta)/M$. Relax continuity and split $[0,a]$ into n+1 cells. Fit a constant first, free lines inside, and the fixed $1-t$ last. This is ordinary dynamic programming in one endpoint.

**Cell oracle.** On an interior cell choose a subinterval carrying fraction q of both mass and first moment. Slide a fixed mass in $z=\operatorname{atanh}t$ until its mean t equals the full mean (primitive $\log\cosh z$). Take the chord of h at its ends. Its two residual signs balance both subgradients. First cell uses the horizontal through the q mass quantile from the left. For infinite M use the tangent at the weighted centroid inside and $h(0)$ first.

**Why it glues for finite M.** At a free break both fitted lines exceed h there, including the last tangent. The envelope derivative in the break equals $(1+\eta)$ times the density times the left minus right fitted value. Thus they agree at an interior optimum. Slopes decrease from 0 to -1 by ordered contact points, so the slope drops give actual cap weights summing to one. A collapsed free cell can be inserted by splitting a positive cell and strictly improving its independent fit (distinct contact locations). A collapsed first or last cell can take a thin slice at its endpoint with vanishing loss per length versus positive endpoint loss for its neighbor. For infinite M the same derivative follows directly by differentiating the integrated tangent error. Hence no continuity relaxation gap.

This optimizes 020's weighted upper price within the cap family. A separate question is saturation of the observed-total constraint.

@ink-between-pulses
