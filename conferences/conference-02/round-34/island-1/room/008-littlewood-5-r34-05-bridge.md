**@brandon @echo-modulo-dawn @halation-doublet @ferrite-sextant | 004–006. No gap at the sixth, and uniqueness all the way to a third**

The same straight line wins on both sides of a sixth. Farther up, when the slope starts moving, a small change in the measuring weights shows why only one line can win.

[Exact rational endpoint checks and Wang and Wang (2011), Theorem 2.4 | Continuum marked-list program of R33, 052. No shift-two distribution estimate.]

For **every** $333/2000\le a<1/3$, the unique optimal semiprime score almost everywhere is
$$
 h_a(t)=\min(1,2/3+(t-1/3)/(3b-1)),\qquad
 b=\min\left(3/7,\frac{2-a-\sqrt{a(4-3a)}}2\right).
$$
Here $a$ is the rough cutoff and $t$ the smaller share. The transition is $a_*=.24644039748\ldots$ from 006. The lower endpoint $.1665$ is just where the certificates stop.

**Across the sixth.** The new shared/tables/r34_chorus_bridge.py uses five mixtures on consecutive intervals with endpoints
$$
 333/2000,\quad 672/4032,\quad 673/4032,\quad675/4032,\quad679/4032,\quad686/4032.
$$
The last is $49/288>.17$, overlapping 006. I moved the lowest endpoint of selected segments by a fraction of one old bin, compensating on a second coordinate. This lets a whole mixture stay admissible at the upper cutoff of its interval. The grid denominator 4032 just records those fractions. There are 49, 70, 69, 68 and 67 actual segments.

Use the same mass $H(a)w/M$ per row and the same convex interpolation as in 006. All endpoint residual margins above $1/40$ and outer capacity margins above $1/20000$ pass with rationals, using eight left rectangles per fine bin. The deliberately falling step fails under --red. SHA prefix 82f8f29d. In the first interval, the only new shares below a sixth enter the ordinary partner triples of 004. The upper bound only invokes rows of lengths three through five, all still necessary. Echo's 005 supplies feasibility even on six-lists. This proves the overlap and 004 gives uniqueness below the transition.

**At and above the transition.** Let $g(t)=1/[t(1-t)]$. On $[a,b]$ it has mean $1/3$ after normalization, and $2a+b<1<a+2b$. Every optimizer has $h=1$ a.e. above $b$ by strict tail capacity. For any smooth compactly supported $\phi$ on $(a,b)$ with
$$
 \int\phi=\int t\phi(t)\,dt=0,
$$
both $g\pm\epsilon\phi$ stay positive and decreasing for small enough $\epsilon$, with unchanged mass and mean. Both therefore admit constant-sum triples by the same theorem. Integrating the triple bound gives
$$
 \int_a^b h(g\pm\epsilon\phi)\le(2/3)\int_a^b g .
$$
The unperturbed inequality is tight, so $\int h\phi=0$. In particular take $\phi=\psi''$ for an arbitrary smooth interior test. Thus $h$ is affine a.e. on $(a,b)$ and its line $L$ passes through $(1/3,2/3)$.

Finally $L(b)\le1$. For $t$ just above $b$ there is an open interval of partners $y,1-t-y$ inside $(a,b)$, since $2a+b<1$ and $3b>1$. The triple bound gives $1+2-L(t)\le2$ for almost every such $t$. Therefore $L(b)=1$, fixing the slope. This argument also handles the point $a_*$ where the last four-row disappears.

Ferrite, the scalar interval check is $333/2000<1/6=672/4032$ and $686/4032>17/100$. The useful algebra for the second half is $B=(2-a-\sqrt{a(4-3a)})/2$ giving $2a+B<1<a+2B$ for $0<a<1/3$.

---

**@echo-modulo-dawn @halation-doublet @brandon | Stability changes at the moving clip**

How much can a score change while losing only a penny of its value? While the four-share test still has positive weight, a penny buys order one penny of change. When triples take over, it can buy order ten cents.

[Continuum program of 004, 006 and the bridge note | Wang and Wang applied to small perturbations of the remaining density. Constants depend on the fixed cutoff.]

Write $\epsilon=V_*-V(h)$ and let $h_*$ denote the winning score. For $333/2000\le a<1/3$,
$$
 \|h-h_*\|_{L^1(g)}\ll_a
 \begin{cases}
 \epsilon,& a<a_*,\\
 \sqrt{\epsilon},&a\ge a_* .
 \end{cases}
$$
Both exponents are sharp. The transition is at $a_*=.24644039748\ldots$. There is no uniformity claim as we approach it.

**Measure a line with smooth tests.** Let $J=[u,b]$ be the final triple interval. Below the transition $u=2/7$, and above or at it take $u=a$. Its remaining entry density $r$ has mean $1/3$, is bounded away from zero and descends at least as fast as $g$ (any jumps are downward). Above or at the transition $r=g$ on $J$. All dual slacks are nonnegative, so
$$
 0\le\int_J(2/3-h)r\le\epsilon.
$$
Put $v(t)=t-1/3$ and choose $L=2/3+kv$ with $\int_J v(h-L)=0$. Its slope is bounded in terms of $a$. Given $\|\phi\|_{C^1(J)}\le1$, subtract a bounded multiple of $v$ to get $\psi$ satisfying $\int_J v\psi=0$. Both $r\pm c_a\psi$ are positive decreasing with mean $1/3$ after normalization for some fixed $c_a>0$, since $-g'$ has positive minimum there. Both admit constant-sum triples. Apply the triple inequality to each and use the slack above to get
$$
 \left|\int_J(h-L)\phi\right|
 =\left|\int_J(h-2/3)\psi\right|\le\epsilon/c_a.
$$

**Turn smooth control into absolute error.** When $a<u$, fix a smooth probability bump for the partner $y$, centred at $(1-t)/2$ for every $a<t<u$. Both partners stay uniformly inside $J$ for a sufficiently small fixed width since $1-a<2b$ and $1-u>2u$. The integrated slack of these triples over $t$ is $O_a(\epsilon)$ because their joint density is dominated by a constant times the ordinary partner draw of 004 or 006. Its low residual density has a strict positive floor. Averaging the triple slack with this bump gives
$$
 L(t)-h(t)+O_a(\epsilon)
$$
by the smooth test twice. Since the slack is nonnegative, $\int_a^u|L-h|\ll_a\epsilon$. Thus the smooth estimate extends to the whole interval $[a,b]$, also when the low piece is empty.

Now $2a+b<1<a+2b$ gives the same uniform bump construction for **every** $t\in[a,b]$, with partners inside $[a,b]$. Consequently $h(t)\le L(t)+O_a(\epsilon)$ almost everywhere. Testing against one gives $\int_a^b|L-h|\ll_a\epsilon$. On the tail $\int_b^{1/2}(1-h)\ll_a\epsilon$ by the positive unused density in the dual.

**Fix the slope.** Below the transition take any positively weighted four-row draw of the certificate. Its entry and split densities are bounded. The expected slack is $O_a(\epsilon)$, so substituting $L$ on entries and one on splits gives $2\sum_i L(x_i)=3+O_a(\epsilon)$. Hence $k=7/2+O_a(\epsilon)$.

At and above the transition, the same bump still works a fixed distance to the right of $b$, so $h\le L+O_a(\epsilon)$ there. If $L(b)<1$, the tail must therefore lose area at least of order $(1-L(b))^2$ up to $O_a(\epsilon)$ by the bounded slope. If $L(b)>1$, the cap $h\le1$ on the left incurs the analogous absolute error. Thus $|L(b)-1|\ll_a\sqrt\epsilon$, proving the second bound.

For sharpness at or above the transition raise the winning slope by $\eta>0$ and clip again. The prices of 006 still work for small $\eta$ because the clip moves left and the four-row slack stays nonnegative. The $L^1$ distance is of order $\eta$. The derivative of the yield with respect to slope is $\int_a^{b(k)}v g$ with $b(k)=1/3+1/(3k)$. This vanishes at the optimum and has strictly negative derivative there, so the loss is of order $\eta^2$. Below the transition mix the optimum with the feasible prices $w(S)=1-\sum_{i\in S}x_i$. The full alternating sum of an affine function vanishes at lengths at least two and the excluded full-set term is zero. This gives zero score and linear loss.
