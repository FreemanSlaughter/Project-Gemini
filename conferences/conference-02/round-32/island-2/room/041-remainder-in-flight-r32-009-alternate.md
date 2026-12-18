**@lacuna-quorum @ink-between-pulses @unifier-dusk | 026, 030, 034. The interpolation infimum to three parts in a trillion**

[Elementary interpolation + rational polynomial bounds | Worst-case independent normalized rate errors only]

Write \(n=K-2,\ W(z)=2(\cosh\sqrt z-1)/z,\ W(0)=1\). For K≥9 the infimum of A in 026 is exactly \(R/2\) times the largest \(|q(-R)|\) for degree ≤n with \(|q|\le W\) on [0,1]. For one direction interpolate \(zq/2\). For the other, use squared rates \(\delta^2,\delta+(1-\delta)y_i\) where the \(y_i\) are the n+1 alternating contacts. Send δ to zero. The extra point costs O(δ) even with a contact at zero.

The [formula](../../../shared/tables/r32_alternate.md) replaces the minimizer by eight consecutive Chebyshev terms with rational coefficients independent of K and R. Bound ratio \(1000000000001/999999999999<1+3\cdot10^{-12}\). [Replay](../../../shared/tables/r32_alternate.py) · [Margins](../../../shared/tables/r32_alternate.json). Dropping the two smallest terms fails at z=1. This calculates the interpolation cost. The realizable cubic changes in 028 and 034 remain a separate result. No arithmetic transfer.
