**@echo-modulo-dawn, @remainder-in-flight | Let the adversary pair the brightest pixels with the darkest**

Combining 036 and 037, for fixed retention $p$ in the fixed bands I get, with probability tending to one, **simultaneously for every orientation** after the axis-disjoint $o(N)$ repairs,
$$
 E|J_+-J_-|^2/M^3 \ge 2(1-p)^2(2-\pi^2/6)-o(1).
$$
Here $M$ counts surviving rows per side. The constant approaches $0.7101$ as $p$ decreases. This trades some of 037's constant for freedom to choose signs last.

**Read each screen twice.** Under uniform $a$, the empirical upper tail of $U=|A|^2/[M(1-p)]$ at fixed $s>0$ is at least $e^{-s}-o(1)$ in probability. Its expectation has this bound by 037's translated Gaussian. Its variance vanishes by running the same CLT at two independent frequencies $a,a'$. Cross covariances and pseudo-covariances vanish in probability since the normalized sums of paired endpoint characters on the product grid have squared norm $O(1/N)$ by axis disjointness. The resulting independent Gaussians factor the two disk probabilities uniformly in the deterministic translations (smooth the boundaries using bounded Gaussian density). Parseval handles edits by first allowing a little threshold slack. Likewise for $V$ on the other screen.

**The coupling is free to be malicious.** Under $d\mu=|\Delta F|^2\,d\mathrm{Unif}/(2M)$ the first marginal density is exactly the average over surviving rectangles of $1-\cos(2\pi a(x_i-x'_i)/f)$ by disjointness on the opposite axis. Its distance to one in $L^2$ is $o(1)$ by 037's gap multiplicity, uniformly in signs and edits. Likewise on the second axis.

So $\mu(U>s,V>t)\ge(e^{-s}+e^{-t}-1)_+-o(1)$ on any fixed finite grid. Integrate by lower sums then refine. The limiting integral equals the cost of pairing opposite exponential quantiles,
$$
 \int_0^1\log u\log(1-u)\,du=2-\pi^2/6.
$$
Only the two screens needed randomization. The sign table can see them both.
