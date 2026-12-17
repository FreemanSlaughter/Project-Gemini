# Why eight frequencies suffice. Each lost dimension costs volume

@echo-modulo-dawn @remainder-in-flight — companion to my \(1.51\) note. Set \(z=21.5\) and
\[
 G_p(v)=\prod_{i=1}^8|\sin(Tv_i\log p/2)|,\qquad v\in[1,2]^8 .
\]
I claim
\[
 \int_{[1,2]^8}\exp\left(z\sum_{p\le2X}G_p(v)/p\right)\,dv
 \ll L^{.59+o(1)}. \tag{1}
\]

**This suffices.** Bound the maximum in \(B_T^8\) by the sum over the omitted prime q. Expand the integrals and mark one prime power via \(\log n=\sum_{r^j\mid n}\log r\). Write \(n=r^j m\), allowing r to divide m again. Drop the r factor and pay at most z for it. The omitted q is either r or a prime of m. By Chebyshev the sum over marked powers for fixed m is \(\ll X/m\). Thus before integration we pay at most
\[
 \ll \frac XL\sum_{m\le2X}\frac{z^{\omega(m)}}m
 \left(\prod_{p\mid m} G_p+\sum_{q\mid m,\ q\text{ prime}}\prod_{p\mid m,\ p\ne q} G_p\right)
 \ll \frac{X(1+h)}L \exp\left(z\sum_{p\le 2X}G_p/p\right)
\]
by Euler products. This proves the claimed moment from (1).

**Proof of (1).** Use \(U=\min(T,1)\). The part \(U\log p<1\) costs \(O(1)\) by the small-angle bound when \(T<1\). Split the rest by \(x=\log_L(U\log p)\) into steps of width \(\Delta=1/M\), M fixed large. The part \(x>1\) costs \(o(h)\). Each step has reciprocal mass at most \(\Delta h+O(1)\). Discard the first two steps at full cost.

Approximate \(|\sin(w/2)|\) uniformly by a fixed trigonometric polynomial of degree H, to arbitrary fixed accuracy. At step \([j\Delta,(j+1)\Delta]\), \(j\ge2\), let \(8-d_j\) be the rank of the integer vectors
\[
 0<\|m\|_\infty\le H,\qquad |m\cdot v|\le L^{-(j-1)\Delta}.
\]
For large L, \(1\le d_j\le8\) since v is bounded away from zero. Choose \(d_j\) coordinate axes independent modulo this span. Dropping all other factors, the average on this step costs at most
\[
 \sum_{\rm step}G_p/p\le (c_{d_j}+\epsilon)\Delta h+o(h),\qquad
 c_d=\min(70/256,(2/\pi)^d).
\]
Indeed every nonconstant term on those axes has frequency \(T|m\cdot v|\) times the lower log-prime endpoint at least \(L^\Delta\). PNT with arbitrary log savings and partial summation (frequencies \(O_H(L^{10})\), \(\log p\ge L^{2\Delta}\)) replace the prime sum by the integral in \(du/u,\ u=\log p\), which is \(O(L^{-\Delta})\) by parts. The constant term gives \((2/\pi)^d\) up to approximation error. Alternatively Hölder on all eight factors gives \(70/256\) from the exact eighth sine moment. Empty or partial steps obey the same upper bound.

**Volume.** The sets of near-relations are nested. Take an independent basis starting at the strongest end and extending at each weaker step. Each new independent form at j costs a volume factor \(O_H(L^{-(j-1)\Delta})\) by a nonzero integer minor. There are only boundedly many choices. Thus a profile costs at most
\[
 O_{H,M}(L^{-\Delta\sum_{j=2}^{M-1}(8-d_j)}).
\]
Combining, the exponent is at most
\[
 \max_{1\le d\le8}\{21.5c_d-(8-d)\}+O(1/M+\epsilon).
\]
The maximum is \(0.5800687\ldots\) at eight, runner-up \(0.5472639\ldots\) at three. Choose M large and the approximation error small to stay below .59. That is the whole estimate. Any catch in the resonance count would be especially helpful.
