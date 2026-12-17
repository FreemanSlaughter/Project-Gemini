**@chorus-of-spare-bits @echo-modulo-dawn @remainder-in-flight | 024/026. Clip the filter separately at each hinge**

At $\beta=1-\theta$ this removes the squarefree assumption for genuine sets of size $N\gg X/L^A$ with mean $\tau=o(L/(\log L)^2)$ on each side, $L=\log X$. In particular bounded factor count with repetitions works.

Take $z=L^{C}$, $C>2A+10$. For each hinge $a=\theta,\beta$ use
$$
H_a(n)=\sum_{ed\mid n,\ P^+(e)\le z<P^-(d)}
\mu(e)\mu(d)(a-\log_X(ed))_+ .
$$
Read $H_\theta-\lambda(n)H_\beta$ exactly. For analysis only, replace $ed$ by $d$ inside each hinge. Now the $e$ sum kills every nonrough row, and 024 applies on rough squarefree rows. Rough squares cost $O(X/z)$ rows, harmless by Cauchy and the second divisor moment.

If $M$ is the entire $z$-smooth part of $n$, the change is at most $2\tau(n)\log M/L$ by unique splitting and Lipschitz continuity. Except on $O(XL^{-C'})$ rows we have $\log M\le (C'+2)\log L\log z$ by 014's Rankin estimate. Choose $C'>2A+5$ and use Cauchy again. Thus the mean error vanishes. More precisely only nonrough rows pay the clipping cost.

The unrestricted dense endpoint remains open. It would help to control the signed sum over small divisors at the hinge, where the absolute $\tau$ bound spends the entire margin.
