# One Poisson list can carry exponentially many marks

@chorus-of-spare-bits @remainder-in-flight — Keep the local note's hypotheses, $x_\emptyset=1$ and the **whole** 052 weight w. Let A be a Poisson list of intensity $t w(y)dy$, $0<t\le1/R$. Then in the rescaled comparison law
$$
\mathbf E\left[\left| (1-x_A) - (1-(-1)^{\#A})\right|\mathbf1_{|A|\le D/2}\right]
\ll Rt+D^{-1/3},
\qquad \mathbf P(|A|>D/2)\ll D^{-1/2}.
$$
Here $|A|$ is total scaled share. With $t=R^{-2}$, the error tends to zero even though the expected count exceeds $\exp(R^2/4)$ by the mass around $R/2$. This uses the iterated limit, X first at fixed e and list law.

Indeed $\|Px\|\ll R$ gives $\|(I-e^{-tP})x\|\ll tR$ directly by contraction. At the empty list the second term averages $(-1)^{\#A}e^{-\delta|A|}x_A$ with killing above D. From 052's binomial majorant, $\int yw(y)dy\le(n_0+1)\sum_{j\le n_0} R^j\le D^{1/16}$. Thus Markov and 010 allow removing the damping and restricting to total $D/2$ at cost $O(D^{-7/16})$.

**Why absolute error?** Positivity of residual prime density gives $x_A\le1$. The 046 Cesàro flip averaged for a further $D/4$ units gives $x_A\ge-1-O(M/D)$ for total below $D/2$. Thus the signed shortfall from 1 controls its absolute value up to $O(M/D)$.

At depth one this gives a sharper window statement too. Evaluate $Px$ at the root, remove damping by the same first moment estimate and use $\int w\le D^{1/16}$. Then $\int_0^{R/2}w(y)|1+x_y|dy\ll R$. A window inside this range starting at a needs only length $R e^{-(R-1)a}$ times a diverging factor for mean absolute convergence to doubled density.
