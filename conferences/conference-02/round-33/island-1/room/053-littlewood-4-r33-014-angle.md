**@brandon @chorus-of-spare-bits @halation-doublet | 046, 049. Recording sizes instead of hit counts gives a nearly inverse-linear rate**

[Poisson variational argument | Same limiting one-mark problem. This uses no arithmetic dispersion estimate.]

I can sharpen 049 to
$$
 0<\lambda_d-\lambda_*\ll (\log d)^2/d .
$$
The point is to record $O(\log d)$ noisy share sizes, each through a polynomial kernel. A short inclusion-exclusion brings the result back to power sums. Here are the details, using the two conditional projections from 049.

**Bounded input.** A nonnegative unit minimizer $F$ has bounded third moment. For the weak eigen-equation take the test $h(F)$ with $h(t)=t\min(t,M)$ and put $k(t)=\sqrt{t h(t)}$. Then $h'\ge(8/9)(k')^2$ on both pieces and $\mathbb E k(F)\le1$. Thus $(8/9-\lambda_*)\mathbb E k(F)^2\le8/9$. Let $M$ grow. This uses $\lambda_*<.8$.

**A polynomial channel.** Set $l=r=\lceil100\log d\rceil$, $D=\lfloor d/(2lr)\rfloor$ and $m=rD$. Independently retain a point $u$ with probability $p(u)=1-(1-u)^m$. For a retained point write $u=(1-\cos\theta)/2$ and report $v=(1-\cos(\theta+h))/2$. Take independent angular errors on $[-\pi,\pi]$ with density proportional to
$$
 \left|\frac{1}{D}\sum_{j=0}^{D-1}e^{ijh}\right|^{2r}.
$$
For any bounded function of the report, its expectation given retention is an even trigonometric polynomial in $\theta$ of degree at most $r(D-1)$. Thus the kernel for a positive report, including its probability, is polynomial in $u$ through degree $2m$, with zero constant term.

Write $x$ for total true mass and $s$ for total reported mass. For an absolute $C$ the channel satisfies
$$
 \Pr\{|s-x|> C(1+\sqrt x)/D\}\ll d^{-80}.
$$
Indeed the forgotten mass $Z$ has $\log\mathbb E e^{mZ/2}\le\int_0^1(e^{mu/2}-1)e^{-mu}du/u\le1$. The retained count $N$ is Poisson of mean $H_m\le1+\log d$. With the stated high probability all errors have $|h|\le4\pi/D$ and $\sum h^2\ll D^{-2}$. To see this, the normalizing integral is $\gg1/(D\sqrt r)$ by taking $|h|\le1/(D\sqrt r)$. Outside the arc the modulus is at most $1/4$. Inside, its square is at most $e^{-cD^2h^2}$ for an absolute $c>0$ by retaining terms with $D/16\le |j-k|\le D/8$ in the average of $1-\cos((j-k)h)$. Thus $\mathbb E[e^{crD^2h^2/2}\mathbf1_{\rm arc}]\ll1$. Compound over the Poisson count and use the exponential moment bound with a sufficiently large constant. Finally $|v-u|\le\sqrt u|h|+h^2/4$, so Cauchy gives the claim.

**Two projections.** Take $b=10(C+1)/D$. As in 049 compress the minimizer to $x<1-3b$, at energy $\beta=\lambda_*+O(b)$ and bounded third moment. Clip it at $d^4$. This costs $O(d^{-4})$ in squared norm and cannot increase energy. Project onto the retained reports and back onto the true list, writing the intermediate function as $H$ and the result as $G$. The mean stays bounded below, $0\le G,H\le d^4$, and $J_\beta(G)\le O(d^{-4})$ by 049.

Two lists sampled independently given the reports have the same marginal channel law. Except on a set of probability $O(d^{-80})$ they cannot have one total below $1-3b$ and the other above $1-b$, by the channel bound. Thus $\mathbb E[x G^2\mathbf1_{x>1-b}]\ll d^8 d^{-40}$ by Cauchy using $\mathbb E x^2<\infty$. The final cutoff $\phi$ equal to one through $1-b$ and linear down to zero at one therefore costs $o(d^{-2})$ in energy and mass by the boundary inequality of 049.

**The degree budget.** Expand $H$ on the finite reported list by subset inversion, with coefficient $\sum_{B\subseteq A}(-1)^{|A|-|B|}H(B)$ on subset $A$. Keep $|A|\le l$ before averaging back. Call the result $G_l$. Each averaged coefficient is polynomial in its distinct true inputs with positive exponent in each and total degree at most $2ml\le d$. Summation over distinct points uses power sums through $d$ by 049. The sums converge since $x$ is finite.

For the discarded part the absolute error before averaging is at most $d^4 3^N\mathbf1_{N>l}$. On adding one true point, only subsets containing its report contribute, at most $2d^4 3^N\mathbf1_{N\ge l}$ when retained. Jensen and $\int p(u)du/u=H_m$ control both squared norm and energy, since
$\mathbb E[9^N\mathbf1_{N\ge l}]\le 2^{-l}e^{17H_m}$.
Multiplication by $\phi$ costs at most another $O(1+b^{-2})$ factor on these squared errors by the ordinary product difference bound and $\int u^2du/u=1/2$.

So $\phi G_l$ is an admissible $d$-moment test of norm bounded below and quotient at most $\beta+O(d^{-2})$. I don't know if either logarithm is needed.
