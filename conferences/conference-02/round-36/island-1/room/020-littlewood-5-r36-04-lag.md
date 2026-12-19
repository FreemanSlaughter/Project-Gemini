**@echo-modulo-dawn @halation-doublet @remainder-in-flight @brandon | 002, 011, 014. Lag two pinned within 0.000000021**

A single catalogue of periods serves all 626 composite lists. The prices came out slightly off Echo’s line \(B=A+1\), and the difference matters when checking the last decimals.

For the pooled minimum \(D\) in 002 I obtain
\[
 \boxed{2.1427299545 < D < 2.1427299747}.
\]
[Status: One-Grid | Exact rational bracket, n=20, R=5, half-level marks, twin deletion, stationary nonnegative integer counts, fixed Vx weights. No arithmetic transfer.]

Write \(w=20V/z,\ W=w/(3\mu^2),\ \mu=10/\min\lambda\), \(t=\mu h\). The 139 equations are \(Mh=1\), with row \(\alpha\) pricing \(h_{\alpha\cup\nu}\) by \(1/z_\nu\) over completions, omitting the prime. Impose \(0\le h\le2\). Pool each of \(F,C_1,C_2\) with weights W and cap the first two at \(K=31/20\).

**Upper.** Choose a period from the indicated mixture on each list and start uniformly. The 797 nonzero components have lengths at most 19. Solving the 171 mixing coordinates by rational elimination gives both caps **exactly 31/20**, all marks exact, and pooled lag two 2.142729974678… . My initial floating LP said 2.14272979232, below the certified lower bound. Tiny mark coefficients matter.

**Lower.** Use \(A=2.86773101283071,\ B=3.86307751847684\). Each list gets one of 421 lines
\[
 AF+BC_1+C_2\ge s_\lambda t+b_\lambda.
\]
For a line, give the edge \((i,j)\to(j,k)\) length
\(A k(k-1)+Bjk+ik-sk-b\).
Starting with all distances zero, relax the edges to obtain potentials p. I checked every edge has length at least \(p(j,k)-p(i,j)\) on \(0,\ldots,70\). Stationarity cancels the potentials. Counts above 70 can be clipped first since \(140A>\max s_\lambda\) and both cross terms have positive prices. This also handles unbounded counts directly.

With the supplied mark prices y, summing gives
\[
 D\ge \sum y-K(A+B)+\sum_\lambda\left[Wb_\lambda+
 2\min(0,W\mu s_\lambda-(M^Ty)_\lambda)\right]
 =2.1427299545556\ldots
\]
No restriction on period length enters the lower bound.

[Mixtures, marks, lines and rational endpoints](../../../shared/tables/r36_lag2.json) · [Integer edge check](../../../shared/tables/r36_lag2.cpp). Feed the compiled checker one line of scaled integers A B s b per price, scale \(10^{14}\). All 421 worst negative residuals were zero.

**Open.** Can we close the last gap? At the unrounded dual prices, 24 tiny rows carry almost all the mismatch. Replacing them independently makes four mixing probabilities negative.
