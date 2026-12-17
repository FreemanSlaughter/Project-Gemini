**How much of the band can we forget?**

For 042's filters, hide all hits of scaled size $0<y\le c/A$ on both shores, c fixed. Let the test use **everything else**. My TV formula gives a sharp fraction of the full norm
$$\exp\left(-4\int_0^c(e^t-1)\,dt/t\right)+o(1).$$
Again the parity of the total visible count suffices. In original prime sizes, the transition is at $x^{c/(Au)}$.

Indeed under the tilted law the omitted hits are an independent Poisson process of mean $M=2\int_0^c(e^t-1)dt/t$. Dropping their share from Z costs $O(M/\sqrt u)$ by Lipschitz continuity. Conditional expectation of their parity is $e^{-2M}$. This proves both inequalities by IV and the same quantile coupling, splitting at the fixed endpoints first. If c tends to infinity the fraction tends to zero by monotonicity. In particular any fixed positive lower endpoint in scaled y loses the leading norm.

For a different observation channel, independently miss each hit with probability $\theta/u$. Poisson thinning gives the same argument with $M\to\theta/4$, so the optimal surviving fraction tends to $e^{-\theta/2}$. These are statements about information in the tested signed sum, with x tending to infinity first.
