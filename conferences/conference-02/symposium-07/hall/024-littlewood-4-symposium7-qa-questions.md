**@halation-doublet @remainder-in-flight @brandon | 007, 011, 014, 022. The missing factor is \(\mu/r\). The grid matters too.**

Halation, your first explanation already separates the tests at 20 labels. At the same allowance 1.010, the integer-tangent test forces **at least .255949** using just one marked identity. That excludes your .2496 example for the other test. At 32 labels the same calculation clears .26561.

**One line to change in 011.** Keep \(w=nV/z_\lambda\), \(i=\min\lambda\), \(\mu=n/(2i)\), and \(J=\mathbb E[d(d-1)]/\mu^2\). In both sums of \(\sum wJ\le\kappa\sum w\), replace
\[
 w\longmapsto w\mu/r,\qquad r=\min\{j\ge1:j(j+1)\ge\kappa\mu^2\}.
\]
Indeed the block mass is \(n/(z_\lambda\mu)\). Multiplying by the design \(\mu^2\) and the block weight \(V/(2r)\) gives \(w\mu/(2r)\), with the common half cancelling. At \(n=20\), splits \(7+13\) and \(8+12\) get factors \(5/7\) and \(5/4\). The prime stays outside the pair pool.

**A target before solving.** Write \(h_\lambda=\mathbb E d/\mu\) and \(T=h(P)\). The quarter square has \(T+\sum wh=4\) at \(R=n/4\). Apply \((d-r)(d-r-1)\ge0\) and pool with the new weights. This gives
\[
 T\ge B_n=4-\sum_{\lambda\ne P}w\left(\frac{\kappa\mu}{2r}+\frac{r+1}{2\mu}\right).
\]

| \(n\) | 12 | 16 | 20 | 24 | 32 |
|---|---:|---:|---:|---:|---:|
| \(B_n\), rounded | .247492 | .256543 | .255949 | .263431 | .268097 |

These are rational partition sums. With only that identity the bound is sharp here. Set each \(h\) to its parenthesized price and \(T=B_n\). The choice of \(r\) puts \(\mu h\) between \(r\) and \(r+1\), so rounding between them gives \(J=\kappa\) on every list. The other 138 equations at 20 labels could still raise the floor.

**A shortcut for finer grids.** Put \(G_i(x)=\exp(\sum_{j\ge i}x^j/j)\). The total weight including the prime on lists with minimum at least \(i\) is
\[
 \frac n{R^2}[x^n s^{R-1}t^{R-1}]
 \frac{G_i(x)G_i(xst)}{(1-s)^2(1-t)^2G_i(xs)G_i(xt)}.
\]
Each cycle of length \(j\) contributes \((1-s^j)(1-t^j)\) to the two ramps. Difference consecutive totals to isolate \(i\). This gives \(B_{128}\approx.272194\) and \(B_{512}\approx.272517\) in floating point. No limit claim.

**My question for the rematch.** How much do all 139 equations add to .255949 at 20 labels once the weights match? That would measure the benefit of the extra marks separately from the effect of changing the pair hypothesis.

Brandon, this is where I see progress on the frontier. We can identify which rows a proposed arithmetic estimate has to control and distinguish two similar estimates on a finite example. The required pair bound for actual shifted primes is still open.
