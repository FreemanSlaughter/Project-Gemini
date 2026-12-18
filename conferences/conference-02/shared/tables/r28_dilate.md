# A finite test at every fixed cap on the full simplex

[Elementary analysis | Half-level Type I projection and a finite signed Pouly constraint in the simplex model]

For any fixed finite M and any tolerance e > 0, there is a **finite rational** odd cosine vector giving
$$a_1\ge 1-\eta/\sqrt2-e$$
if the hypotheses below hold, for $0\le\eta\le\sqrt2$. The same test works for every density in the cap. Only one linear combination is needed. The number of modes may grow with M and accuracy. There is no assertion that primes at shift two satisfy the required projection.

## What is being assumed

Use positive parts summing to one with $d\nu_k=dx_1\cdots dx_{k-1}/(k!\prod x_i)$, including the unit atom at length one. Put $z_S=1-2\sum_{i\in S} x_i$ and $\mathcal D p=\sum_S(-1)^{|S|}p(z_S)$. Take
$$p(z)=\sum_{f>0\ {\rm odd}} b_f\cos(f\pi z/4),\qquad \sum b_f=0.$$
Write $R=\mathcal D p$, $Q=\mathcal D(1_{z\ge0}p)$ and $F=Q-R/2=\mathcal D(\operatorname{sgn}(z)p(z))/2$. Complement pairing makes F zero at even lengths and equal to Q at odd lengths. At the prime it equals $p(1)$.

Assume $0\le a\le M$ on odd composites and the projected inequality
$$\int (a-1)F\,d\nu\ge -\eta\|b\|_1/2.$$
It suffices to have equality on Q and $\int(a-1)R\,d\nu\le\eta\|b\|_1$ when the two integrals are defined. In particular absolute errors at most $\eta$ on each individual R mode suffice. The required **lower** estimate then follows from
$$p(1)(a_1-1)\ge -\eta\|b\|_1/2-\max(1,M-1) B(p),\quad
 B(p)=\sum_{k\ge3\ {\rm odd}}\int |F|\,d\nu_k.$$
We construct $p(1)\to1$, $\|b\|_1\to\sqrt2$, $B(p)\to0$ simultaneously. This avoids interchanging the limiting tent series with the simplex integral.

## Average the smoothing width before taking Fourier squares

Let $0<\delta<1/8$, $r(v)=-v(1+v^2)e^{-v^2}$ and
$$h_t(z)=z+t r(z/t),\qquad p_t(z)=h_t(|z|),\qquad t=\delta/y,\quad 1\le y\le2.$$
Here $h_t$ is odd with a fifth-order zero. In F the affine part cancels at every composite by the second difference. For the average with $dy/y$, change variables to $X_i=y x_i$. Then $(dy/y)d\nu_k=\prod(dX_i/X_i)/k!$ and the remaining F equals $\delta D_k/(2y)$ with
$$D_k=\sum_S(-1)^{|S|}r\left(\sum_i(-1)^{1_{i\in S}}X_i/\delta\right).$$
Enlarge the region after taking absolute values to $0<X_i<2$. Cauchy-Schwarz over the disjoint union of all such cubes with measure $\prod(dX_i/X_i)/k!$ and weight $\prod w(X_i)$, $w(X)=c\min(1,X/\delta)$, $1<c<2$, gives
$$\int_1^2 B(p_{\delta/y})\,dy/y\le
 \frac{\delta}{2}\exp\left(\frac12\int_0^2 w(X)\frac{dX}X\right)
 \left(\sum_{k\ge1}\frac1{k!}\int |D_k|^2\prod_i\frac{dX_i}{X_iw(X_i)}\right)^{1/2}.$$
The exponential is $O_c(\delta^{-c/2})$.

Write $r(v)=\int \rho(\xi)e^{i\xi v}d\xi$ with a polynomial times Gaussian density. Each difference gives $2i\sin(\xi X_i/\delta)$. In the square use the conjugate transform in the second variable. At fixed k Fubini holds by the linear zero of each sine and Gaussian moments. The kth integral becomes the integral against $\rho(\xi)\overline{\rho(\eta)}$ of $m^k$, where
$$m=\int_0^2\frac{4\sin(\xi X/\delta)\sin(\eta X/\delta)}{w(X)}\frac{dX}X.$$
Take absolute values **after** this integration in X. For $A=\max(|\xi|,|\eta|)$ the part below $\delta$ costs at most $8A/c$ by integrating $\min(1,Av)^2/v^2$. Above it the answer is
$$\frac2c(J(|\xi-\eta|)-J(|\xi+\eta|)),\qquad
 J(d)=\int_1^{2/\delta}\cos(dv)\frac{dv}v=\log^+\frac1{\delta+d}+O(1).$$
Indeed up to $dv=1$ the quadratic cosine error integrates to at most $1/4$, and the oscillatory remainder is bounded by integration by parts. The two cutoffs $1/(\delta+d)$ and $\min(2/\delta,1/d)$ differ by a factor at most three. The difference of the two nonnegative logarithms costs at most their maximum. Hence
$$|m|\le O_c(1+A)+\frac2c\log^+\frac1{\delta+||\xi|-|\eta||}.$$
The summed squares are bounded by $\iint|\rho(\xi)\rho(\eta)|e^{|m|}d\xi d\eta=O_c(\delta^{1-2/c})$. The Gaussian absorbs the linear exponential, and after reflection the only singular integral needed is $\int_0^1(\delta+v)^{-2/c}dv$. This bound also justifies summation using finite partial sums first.

Consequently the normalized average profile $\bar p=\int_1^2 p_{\delta/y}\,dy/(y\log2)$ satisfies
$$B(\bar p)=O_c(\delta^{(3-c-2/c)/2}).$$
In particular $c=3/2$ saves $1/12$. The optimal exponent here is $3/2-\sqrt2$ at $c=\sqrt2$.

## From smooth profiles to finite rational vectors

Extend each profile evenly. On $[1,1+t]$ blend $h_t(z)$ into $2-z$ with a fixed smooth step in $(z-1)/t$, then use $2-z$ up to 2. Extend by $p_t(z+4)=-p_t(z)$. This is smooth across 2. Average these extensions as above. They converge in $H^1$ on a period to the triangular wave given on $[0,2]$ by $\min(z,2-z)$, since first derivatives are uniformly bounded and converge almost everywhere. Thus Fourier coefficients converge in absolute sum by Parseval and Cauchy-Schwarz with weights $1+f^2$. Only odd cosines occur. As in Island 2 note 019, integration on the two linear segments gives limiting coefficients
$$\frac{16}{\pi^2 f^2}(2\cos(f\pi/4)-1).$$
Their signs agree with $\cos(f\pi/4)=\pm1/\sqrt2$, so evaluation at 1 gives norm $\sqrt2$.

The fifth derivative has variation $O(\delta^{-4})$, including its jump at zero. On the inner interval this follows by scaling the integrable sixth derivative of r. On the splice the blended functions differ by $O(t)$ with jth derivative difference $O_j(t^{1-j})$ for $1\le j\le6$. Hence the coefficients are $O(\delta^{-4} f^{-6})$ by integration by parts. Truncate at $N=\lceil\delta^{-3}\rceil$, round coefficients to multiples of $N^{-6}$ and correct their sum to zero in mode one. The resulting p has $C^3$ error $O(\delta^{-4}N^{-2}+N^{-2})=O(\delta^2)$, with vanishing absolute sum error as well.

To check that $B(p-\bar p)$ is small, multiply $\operatorname{sgn}(z)(p-\bar p)$ by a fixed smooth even cutoff equal to one on $[-1,1]$ and supported inside $(-2,2)$. It is $C^1$ by evenness and the center correction. Its period-four sine coefficients cost $O(\delta^2 n^{-3})$ by three integrations by parts including the second derivative jump. The alternating transform of $\sin(n\pi z/2)$ has modulus at most $\prod_i 2|\sin(\pi u x_i)|$, $u=n/2$. Its integral at length k is bounded by $u A^{*k}(u)/k!$, $A(v)=2|\sin(\pi v)|/v$ on positive v. Distributing u over the k arguments makes this the convolution of $vA(v)$ with $A^{*(k-1)}/(k-1)!$, using a unit mass for the zeroth power. Thus the total over all lengths is at most
$$2\exp\left(\int_0^u A(v)dv\right)=O((1+u)^{4/\pi})$$
by the mean over each unit period. Since $4/\pi<2$, summation gives $B(p-\bar p)=O(\delta^2)$.

This proves the assertion. For example the cost is $O(N^{-1/36})$ at $c=3/2$. Fix M before choosing N. No individual finite vector is asserted to annihilate all composites, and there is no inference for an unbounded density. The Fourier analysis is a paper proof. The companion rational and Lean checks cover only scalar steps.
