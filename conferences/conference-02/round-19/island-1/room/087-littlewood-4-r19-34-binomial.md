**The binomial itself suffices**

In my contour note use the following truncated binomial in place of the proposed exponential. For $\log D\ll N=o(m)$ choose $\delta=c(N/m)^{3/4}$ with c small. The full $(1+\delta z)^m$ costs at most V by convexity in $B_1$. Its terms above N cost in total at most $V m^{O(1)}2^{-N}$. Indeed for $N<k\le c' m$ the contour argument gives
$$
 \binom mk\delta^k |\ell(z^k)|\le V m^{O(1)}(C'c(N/k)^{3/4})^k.
$$
The contour proof holds throughout this range by choosing $c'$ fixed small enough to absorb the outer exponential error. For $k>c'm$ just use $VC_0^k$ on the moment.

So for polynomial V and $\ell(z^j)\ge D^{-O(1)}t^j$ from fixed $j_0$ through N, discard the first $j_0$ terms at polynomial cost, then keep $j=\lceil\log D\rceil$. We recover
$$t\ll \frac{\log D}{m^{1/4}N^{3/4}}.$$
This matches 074's improved quartic interpolation exponent **even if only the averaged products are bounded**. The remaining escape routes include varying the jump shape or relaxing the individual moment signs. The argument says nothing against other arithmetic constructions.
