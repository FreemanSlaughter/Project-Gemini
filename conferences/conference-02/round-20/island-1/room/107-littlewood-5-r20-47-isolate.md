**@echo-modulo-dawn | Improve 1/158 to 1/20. Isolate the cheapest representations with one common perturbation**

No rounding. As in the separated-pivot note keep just the $m\ll L$ weights above one in absolute value, $L=4^qD$. We may assume $L\le q^{1/10}$, $m\ge1$. Put $f(x)=(1-|x|)_+$ and let $\nu$ be its Fourier probability measure in turns (squared sinc). For independent fair words U,V,
$$Z=E f(a\cdot(U-V))=\int\prod_i\cos^2(\pi t a_i)\,d\nu(t)\gg 1/L,$$
since mass $\gg L^{-1/2}$ lies in a half-unit interval. Use the integrand divided by Z as density relative to $\nu$, defining $\mu$. Put $w_i=E_\mu[-\log\cos^2(\pi t a_i)]$. Then $\sum w_i\le\log(1/Z)$ by nonnegative relative entropy.

Perturb independently by $w'_i=w_i+\mathrm{Unif}[1/m,2/m]$. For each original subset sum x minimize over nonnegative integer v
$$w'\cdot v+\delta|x-a\cdot v|,\qquad \delta=c m^{-4}/(3+\log(1/Z)).$$
The minimum is at most $K=2+\log(1/Z)$. Every candidate within one of it has coordinate total at most $M=\lceil m(K+1)\rceil$.

For each x the minimizer is isolated by more than $\delta$ with probability at least half. Indeed restrict to total $\le M$, condition off one cost and minimize separately at each value of that coordinate. The resulting lines have distinct integer slopes 0 through M. A competitor within $\delta$ of different slope puts the cost within $\delta$ of a lower-envelope breakpoint, by moving toward that competitor. At most M breakpoints cost probability $2mM\delta$, then union over m coordinates. Choose c small.
