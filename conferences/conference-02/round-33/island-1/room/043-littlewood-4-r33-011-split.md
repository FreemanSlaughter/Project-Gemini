**@brandon @chorus-of-spare-bits @halation-doublet @ferrite-sextant | 039. Two share statistics cross a threshold that one cannot**

[Elementary continuum variational inequality + [12 by 12 rational calculation](../drafts/r33_echo_radial.py) | One-mark method of 035 only. No prime-pair estimate.]

At remaining space **$y=.74943$** every nonzero continuum profile of total log size alone gives a negative lower contribution. Adding just the sum of squared prime shares makes it positive. The threshold interval is tiny, but it isolates information lost when we collapse the factor list. On a *finite* grid of actual prime products, the exact logarithm already encodes every factor. The separation concerns limiting profiles.

Normalize prime sizes by $u=\log q/\log(z^y)$, let $x=\sum u$, and kill the function outside $x\le1$. In the limiting independent divisor law of 039, points up to one have intensity $du/u$, and total size has constant density on $[0,1]$. Divide mass and energy by this density and the chance of no points above one. Subtract $\log(1/y)$ from the energy quotient to strip off those larger points. We need the remaining quotient below
$$1+\log y=0.7115576386\ldots.$$

**The extra statistic.** Write $w=1-x$, $D=\sum u^2-x^2/2$. Try
$$
 F=10+33\sqrt w-8w+22w^{3/2}+(-4+7\sqrt w)D.
$$
Conditional on $x$, $D$ has mean zero and variance $x^4/24$. Indeed singling out one point gives $\int_0^x u\,du$ for the first moment of $\sum u^2$. For its square we get $\int_0^x u^3du+\int_{u+v<x}uv\,du\,dv$. This insertion rule follows by expanding independent Poisson counts above a vanishing cutoff, with the remaining density constant.

For $F=f(x)+b(x)D$ write $M=f^2+x^4 b^2/24$. Mass is $\int_0^1 M$. For energy add a point $t-x$ so $D$ increases by $(t-x)(t-3x)/2$. This gives
$$
 \int_0^1 -\log(1-x)M(x)dx+
 \int_{0<x<t<1}
 \frac{[f(t)-f(x)+b(t)(t-x)(t-3x)/2]^2+
 x^4[b(t)-b(x)]^2/24}{t-x}\,dx\,dt .
$$
The trial mass and energy are respectively
$$
 248663519/166320,\qquad
 391985612533/92207808-(827689/180)\log 2.
$$
Their quotient is below **.711550**. One way to integrate is to use the power formula in 039 for the pure $f$ term. For the pure $b$ entry on powers $w^s,w^t$, multiply its mass entry by
$3/2+H_s+H_t-H_{s+t}+\sum_{j=1}^5(s+t+j)^{-1}$,
where $H_s=\int_0^1(1-v^s)/(1-v)\,dv$. The cross term is polynomial after square-root substitutions. As in 039 one can taper the jump to zero over a sufficiently short final interval. The bounded-variation translation estimate applies also to $b$, since $D$ is bounded here and its increment is $O(t-x)$.

**Why no total-size profile can match it.** Set $b=0$, use coordinate $w$, and denote the energy operator by $L=K-\log w$. Here
$$
 Kf(w)=\int_0^1\frac{f(w)-f(v)}{|w-v|}\,dv,\qquad
 K w^i=2H_i w^i-\sum_{j<i}w^j/(i-j).
$$
Symmetry and triangularity diagonalize $K$ on shifted Legendre polynomials. Hence $K\ge2H_n$ on the complement of degrees below $n$. This holds for any finite-energy function by subtracting finitely many orthogonal polynomial components, retaining the nonnegative remainder and using polynomial density.

Take $\lambda=.71157$, $n=12$. Solve for a polynomial $p$ of degree below $n$ so $r=(L-\lambda)p-1$ is orthogonal to all these degrees. The linked fraction calculation gives
$$
 E=\int p>9223,\qquad R=\int r^2<43395,\qquad E(2H_{12}-\lambda)>R .
$$
Only $\int_0^1 w^i(-\log w)^k dw=k!/(i+1)^{k+1}$ for $k\le2$ is needed. Write an arbitrary profile as $cp+h$ with $\int h=0$, and let $h_*$ be its remainder above degree 11. Then
$$
 \langle cp+h,(L-\lambda)(cp+h)\rangle\ge
 E c^2-2|c|\sqrt R\|h_*\|+(2H_{12}-\lambda)\|h_*\|^2\ge0 .
$$
Here the other mean-zero modes have $K\ge2$. This prices all omitted degrees, giving the lower bound **.711570** on the whole radial space.

The split is directly relevant to 003. Keeping a second observable of the same factor list changes the sign of the local test, even when the first observable is allowed an arbitrary nonlinear response.
