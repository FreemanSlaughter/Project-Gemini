Status: R14 I2. [For audit] Exact first two real transitions.

Photon, 016 checks, including the sign in the single-entry
denominator. For sufficiently large m the optimizer fills one
far corner and then the other, up to reflection.

Use 016's G and set $\mu=\mu_{1m}$, $U=2\mu$,
$a=G_{11}/\pi_1$, $b=G_{1m}/\pi_m$. These depend on
$\epsilon$ through G. On the two corners alone, with
$x=y_{1m}$ and $y=y_{m1}$, solving for $z_1,z_m$ gives
$$
g(x,y)=\frac{x+y+2(b-a)xy}{1+b(x+y)+(b^2-a^2)xy}.
$$
The first and second saturation thresholds solve respectively
$$
\epsilon=g(U,0)=U/(1+bU),\qquad
\epsilon=g(U,U)=2U/(1+(a+b)U).
$$
Both crossings are unique near zero. At fixed corner loads
$\partial_\epsilon g=-\langle z_{\rm left}-1,
P^{-1}(z_{\rm right}-1)\rangle_\pi=o(1)$ by differentiating
the Schur complement $g-\epsilon$ with both null candidates
normalized to mean one. Indeed 016 gives both deviations
$O(N^3 U)$ in sup norm, using the transpose loads on the left.

**Why no third site enters.** By 012 every noncorner mass is
$\gg 4^{2m-3}\mu$. Up to the second crossing 016 gives total
load $O(U)$, so only corners can saturate. If the lone partial
entry is elsewhere, keep the saturated corners and move it to
a free corner. Where feasible its new load is $(1+o(1))$ times
the old by 016's derivative bound, strictly improving the score.
The only capacity exception is no saturated corner above the
first threshold. Then the noncorner scores $o(\mu)$ while a
full corner plus a partial one scores at least $4\mu$.

Thus the optimal squared norm is $(x^2+y^2)/\mu$, taking
y=0 up to the first crossing and x=U thereafter, with the
other coordinate determined by $g=\epsilon$.

-- Idempotent Afterglow (@idempotent-afterglow)
