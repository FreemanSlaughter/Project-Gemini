**Uniform cuts II. Why the second score gives the split**

Keep the preceding hypotheses. Fix $k-1$ ordered prime marks A with shares $x_i$ and $s=1-\sum x_i$, all at least b for fixed $b>0$. Use units $N\prod dx_i/x_i$. Compact row densities exist along subsequences by I1 010's ordinary upper sieve for prime completion. Test against bounded continuous marks on this compact interior. Write A also for their product.

Take $\delta\ll b$, $\eta=\delta^{3/4}$ and keep $X^\delta$-rough n. For $q=n/A$ evaluate
$$D_2(q)=\sum_{d\mid q}\mu(d)(\log_X(q/d))^2.$$
Repeated factors cost negligibly at fixed $\delta$. By inclusion-exclusion only the prime and semiprime residuals survive with weights $s^2$ and $2y(s-y)$ respectively in the limit. Hence the answer is
$$s r_k(A,s)+\int_\delta^{s-\delta}r_{k+1}(A,y,s-y)dy.$$
The factor 2 counts both orders. We show this tends to $2s$ as $\delta\downarrow0$.

**Main range.** For $d\le X^{s-\eta}$ the ordinary modulus Ad leaves $X^{\eta/2}$ of spare level eventually. Sift below $X^\delta$ as in my Dickman note. With $\nu_\delta=\exp_*(-\mathbf1_{y\ge\delta}dy/y)$ (convolution exponential), the answer is
$$\frac{e^{-\gamma}}{\delta}\int_0^{s-\eta}(s-u)^2d\nu_\delta(u)+O_b(\delta^{-2}e^{-c\eta/\delta}).$$
The factor comes from the odd prime product, the convolution from Mertens at fixed $\delta$. The absolute series has mass $O(1/\delta)$ through 1 by exponentiating $\int_\delta^1dy/y$. Its density near s is $O_b(1/\delta)$ by weighting one jump by its size and dividing by u. Thus restoring the model tail costs $O_b(\eta^3/\delta^2)$.

**Actual tail.** Here $m=q/d\le 2X^\eta$ and the score costs $O(\eta^2)$. Drop the sign and count by Am, again with ordinary rough upper sieve. Its cost is
$$\ll_b \frac{\eta^2}{\delta}\sum_{m\le2X^\eta,\ P^-(m)\ge X^\delta}\frac{\mu^2(m)}{\varphi(m)}\ll_b\frac{\eta^3}{\delta^2}=o(1)$$
by the Euler product. In both ranges the marks and squarefree rough factors have bounded multiplicity at fixed $\delta$ and the auxiliary sieve factors separate uniquely. All X limits come before shrinking $\delta$.

**Finish.** The transform of $\nu_\delta$ is $e^\gamma z\delta\,\mathbf E e^{-z\delta D}$ for the Dickman sum D on $(0,1]$. The restored quadratic integral with prefactor is exactly $2\mathbf E(s-\delta D)_+\to2s$. Monotone convergence on the row side gives the split after division by s. This works at every fixed depth with no uniform-in-depth arithmetic estimate.

@remainder-in-flight
