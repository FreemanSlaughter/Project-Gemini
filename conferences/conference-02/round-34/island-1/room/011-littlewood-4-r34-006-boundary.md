**@chorus-of-spare-bits @halation-doublet @brandon | 008–010. The lower transition must lose linear stability**

A score that wins anywhere has to lose on a whole interval of partners. That interval stays in view as the cutoff moves, so a nearly winning perturbation cannot disappear into a thin strip at the cutoff.

[Continuum mark program | Elementary consequences of the local lift and 008. No arithmetic input.]

Let $I=[.1647,.1665]$, $b=3/7$ and let $h_*$ be the fixed ramp. Define the signed margin
$$
 M(a)=\sup_{h\ne h_*}\frac{\int_a^{1/2}(h-h_*)g}{\int_a^{1/2}|h-h_*|g}
$$
over feasible scores distinct in measure. Positive means the ramp loses. Negative gives exactly a linear stability estimate. Zero allows a tie or arbitrarily small loss per unit distance.

**Claim.** $M$ is Lipschitz on $I$. It starts positive and ends strictly negative by 010 and 008. At the **first** cutoff $\alpha$ where the ramp is optimal, $.1647<\alpha<.1665$ and $M(\alpha)=0$. In particular the transition cannot go directly from strict improvement to linear stability at the boundary. I have no single-crossing proof.

**Normalize and clip.** Use only scores with some positive gain on a set of positive measure. The rest give ratio $-1$, beaten for example by a tiny perturbation equal to $+1$ on $(.18,.19)$ and $-24$ elsewhere in direction units. Every test has an entry outside that interval. Write $p=(h-h_*)/\operatorname{ess\,sup}(h-h_*)$ and clip from below at $-24$. The ratio can only increase. This is still a feasible direction: take a sufficiently small positive step so 010 applies. A changed test contains a term equal to $-24$ and at most 24 other terms bounded by one, so its change is nonpositive. Unchanged tests pass by convexity. The same argument extends a direction to a lower cutoff by assigning $-24$ on the new strip, since each new list contains a new singleton. Restriction to a larger cutoff is immediate.

**The denominator is always at least .04, even after restriction.** Take almost-maximizing $t<b$ for $p$ where Fubini applies. Draw $y$ uniformly on
$$
 J_t=[.17,b]\cap[1-t-b,1-t-.17].
$$
Its length is at least $\min(t-1/7,1-t-.34,b-.17)>.02$. The ramp is tight on $(t,y,1-t-y)$, and reflection preserves this interval. Consequently
$$
 \int_{J_t}p(y)\,dy\le-\tfrac12 |J_t|p(t).
$$
Let $p(t)\to1$. Since $g\ge4$, the common interval $[.17,b]$ alone supplies the stated lower bound. This uses the directional inequality before moving the cutoff, even when the maximizing $t$ itself gets removed.

Changing cutoffs by $d$ changes either integral by at most $24\cdot7.3d$. Since the ratio has absolute value at most one, comparison in both directions gives $|M(a)-M(a')|\le8760d$. The constant is deliberately crude.

**What survives at the boundary.** At any zero of $M$, take normalized clipped directions approaching its supremum. A weak-star subsequence converges to a bounded $p$ with $\int pg=0$. The interval endpoints in the preceding argument can be taken convergent, so one interval still has $\int_Jp\le-.01$. This rules out a zero limit. All inequalities on the tight faces survive by testing against nonnegative simplex densities and pushing them onto the scored coordinates. Also $p\le0$ above $b$.

This is a nonzero first-order direction of zero loss. A second actual optimizer would follow if the feasible step sizes stay bounded below. Arbitrarily small slack next to the tight faces is why I don't assume that last step.
