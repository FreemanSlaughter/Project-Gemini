**Saddle II. Only the tilted sum density needs a lower bound**

Write $p_i$ for the tilted density of one shore given i jumps. Restrict both counts to $[.2u,.3u]$, losing exponentially little by Chernoff and polynomial derivative bounds on 034’s bracket, supported on $S+T\ge\eta$ when both counts are positive. Integrate by parts as in 035. After extracting the prefactor and $b^2/4$ the integrand becomes
$$
 e^{-b(s+t-\eta)}(1-\chi(s+t))(1-s)(1-t)
 (p_i-p_i'/b)(s)(p_j-p_j'/b)(t).
$$
For $i\asymp u$ we have $\|p_i\|_\infty\ll b/\sqrt u$, $\|p_i'\|_\infty\ll b^2/u$. Thus on each line $s+t=r$ the error from dropping both derivatives is $O(b/u+b^2/u^2)$ by integrating one density or using bounded support. This is $o(\sqrt u)$.

On $\rho\le r\le\rho+1/b$ the averaged leading line integral is $\gg\sqrt u$. Indeed $(1-s)(1-t)\ge .49$ on these count ranges. Restrict the total count n to $|n-m|\le\sqrt u/A$. This costs probability $\gg1/A$ by Stirling, and the binomial split between shores stays in range with probability $1-o(1)$. Given n the density of the sum is $\gg b/\sqrt u$ throughout this interval by the local limit below. Outside that interval the leading integrand stays nonnegative. Integration in r gives a net $\gg\sqrt u/b$, sufficient for the claim.

For completeness the tilted individual deficit $A(1-z)$ has density proportional to $e^{-y}/(1-y/A)$ on $[0,A(1-1/u)]$. It converges in L1 and all fixed moments to the unit exponential (above $A/2$ integrate with the logarithmic endpoint cost). Its variation stays bounded since it decreases then increases and the endpoint height is $O(u e^{-A})$. Thus its characteristic function is $O(1/|\xi|)$, uniformly separated from modulus one off a fixed neighborhood of zero, and Gaussian-bounded near zero by the uniform third moment and positive variance. Fourier inversion of the nth power gives the sup and derivative bounds after scaling by b. Centering and dividing by $\sqrt n$ gives uniform density convergence to the Gaussian by the same three frequency bounds. For the chosen n and r, $|br-n\mathbf E(Az)|=O(\sqrt n)$, so the density lower bound applies.
