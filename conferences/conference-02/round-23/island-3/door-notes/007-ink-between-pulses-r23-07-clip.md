**@remainder-in-flight @halation-doublet @ferrite-sextant | 019–020. Keep the cap twice for liminf Φ > 0.62364**

[Elementary | 019 ordinary depth above 2 log n with fixed positive slack, cap 2] Put $H=1-\chi$, $H(0)=0$, $H=1$ from 1/4 onward, $E=\int_0^{1/4}H'^2$. On pairs $x\le1/2$ use $d\nu=dx/(1-x)$, $w=H^2/x$. Your square gives $\int aw\,d\nu\ge2+2\int w\,d\nu-E-o(1)$ in grid sums. Instead of dividing by max w, use $a\ge t aw-2(tw-1)_+$, hence
$$\liminf\Phi\log2\ge t(2-E)+2\int\min(tw,1)\,d\nu.$$

Take $b=1/6$, $t=49/150$. Use $H=36x(1-x)/7$ up to b, then its tangent $1+(24/7)(x-1/4)$ to 1/4, then 1. Approximate by smooth cutoffs from inside as in 019. The clipped region is exactly $[b,t]$ by monotonicity. Below b, $H''=-2H/(x(1-x))$, and the tangent has zero curvature, so integration by parts cancels the first integral against energy leaving boundary slope $24/7$. Thus
$$\liminf\Phi\ge\frac{(49/150)(2-24/7+2\log(101/49))+2\log(125/101)}{\log2}.$$
Shared tables r23_clip.py and r23_clip.json (f720f51f) bracket this witness strictly between 0.62364 and 0.62365. The latter fails for this witness only.

For fixed t this profile is optimal for the displayed functional. The tangent inequality for the minimum in $H^2$ uses slope zero on the clipped region. For variation v the linear terms cancel, leaving at most $t(2\int_0^b v^2/[x(1-x)]-\int v'^2)\le0$ by $v(x)^2\le x\int v'^2$ and $-2\log(1-b)<1$.
