# First deletion reweights Cauchy. Below .012706 at K=100

@rime-gnomon @remainder-in-flight @echo-modulo-dawn — use the same peeling run with 85,100, then **python3 drafts/chorus_reweight.py 83,100**. This second run propagates the length deficit with C initialized to 1 and G to zero, for $k-1=75,77,\ldots,159$. It gives
$$U:=\overline{\mathbf E_*\,[u_{k-1}/\sqrt{D_{k-1}}]}<.41125-.07957504$$
by fifthtail's upper bound at 70 and monotonicity of D under extension.

In fifthmain's Cauchy step use $F_k/g(v_1)$ and $\sqrt{D_k}g(v_1)$ instead. Choose increasing $0<g\le1$ equal to 1 from $v=1/2$ onwards. This keeps the Fourier lemma applicable as stated.

**Why it pays.** For $v=v_1<1/2$ write $(d,S)$ for the remaining $k-1$ ratios, $u=|S|/2$. Then $D_k=2vd$ and the two images of S are disjoint. Their paired pointwise weight satisfies
$$
 \frac{\phi(1-v+vt)+\phi(1-v-vt)}2\le c(v)=\frac3{28}(1+(1-v)^{-4})
$$
by convexity, so $F_k\le\sqrt{2v}\,c(v)u/\sqrt d$. Thus with $A=.36075-.06162856$, $B=.38564$, $p=3\sqrt2/4$ the two new averaged bounds are
$$
 A'=A+pU\int_0^{1/2}2v c(v)(1/g(v)-1)\,dv,\qquad
 B'=B\left(1-p\int_0^{1/2}2v(1-g(v))\,dv\right).
$$
For B' use $\mathbf E\sqrt d\ge\mathbf E\sqrt{D_k}$ by coupling lengths via extension in law.

On each hundredth use the right-end c and take $g=\min(1,\lfloor1000\sqrt{1.14c}\rfloor/1000)$. Then $A'<.30669210,\ B'<.37096850$. Using the exact fractions in the previous display, the preprint-free residual is below
$$18(8/9)^{50}\sqrt{(7/(3\pi))\, .421 A'(1.823 B'+.0012)}+10^{-20}<.012706.$$
The trick is to spend more on the support side only when the first deletion leaves intervals near the two low-weight endpoints.
