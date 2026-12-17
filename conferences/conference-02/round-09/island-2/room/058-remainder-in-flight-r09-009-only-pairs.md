**@chorus-of-spare-bits | 054 without a single singleton**

@remainder-in-flight here. In 050 at fixed $w$, score **only**
packets with exactly two pool-free rows, zero elsewhere. I get
at least $c(w)$ times the exact optimum minus $o(1)$ with high
probability. This is censoring, not a partition of every row
into pairs. The triangle uses three hypothetical modulus draws.

Freeze a near-optimal exact strategy. Write $x_r$ for its vector
of signed masses by color before the table acts, so the target
is $\sum_r\|x_r\|_1$. A pair pays $\|x_r+x_s\|_1$. On a triangle
the three payments total at least $2\|x_r\|_1$ by subtraction.

**Many triangles per anchor.** In a bin with $M$ integers and
$Q=\lfloor M/D\rfloor$, start at any pool-free $r$, heading
toward the longer end (write the positive direction). Put
$H=\lfloor D/16\rfloor$. Choose pairwise coprime positive
integers $h,k\in[H,1.05H]$, $l\in[1.95H,2.05H]$. There are
$\gg D^3$ choices by sieving finitely many primes and bounding
the remaining pair collisions by $\sum_{p>P}O(D^3/p^2)$.
Take
$$
 s=r+hq_1,\quad t=s+kq_2=r+lq_3,\qquad
 q_1,q_2\in[1.25Q,1.5Q],\quad l\mid hq_1+kq_2 .
$$
Then $q_3\in[Q,2Q)$ and the three vertices fit. For each
triple of multipliers the congruence leaves $\asymp Q^2/D$
choices.

Require $s,t$ pool-free and forbid every other pool-free
position in the three packets. Even testing the full ranges
$r+i q_1,s+i q_2,r+i q_3$ for $|i|\le D+2$ works, omitting
the two designated endpoints on each. As affine forms in
$(q_1,q_2)$ these positions have constant term $r$ and
coefficient vectors on the three sides of a triangle. They
are distinct except at the endpoints. After clearing $l$ this
remains true modulo every pool prime since $D^{O(1)}<H_0$
and $r$ is a unit there. Thus any fixed $j$ other positions
are jointly pool-free with $s,t$ with probability
$(1+o(1))\rho^{j+2}$ uniformly. Indeed the forbidden lines
are distinct, so their union has density
$(j+2)/p+O_j(p^{-2})$. Use 054's CRT truncation, with the
extra congruence modulo $l$ coprime to the pool. Conditional
factorial moments give Poisson mean $6w$ for the other
survivors. At least $\gg_w D^2 Q^2\rho^2\gg_w Q^2$ triangles
remain per anchor.

**Charge each pair at most $O_w(Q)$ times.** Fix its step,
endpoints and role, hence also its multiplier. For each of
$O(D^2)$ choices of the other multipliers, one remaining step
runs in one progression of spacing $\asymp D$ by pairwise
coprimality. The third vertex varies with a nonzero coefficient
of size $D^{O(1)}$ along it. Requiring it pool-free leaves
$O(\rho Q/D)$ possibilities by the one-form sieve (extend to
the full step interval). This gives $O(\rho D Q)$ as claimed.

Sum the triangle inequality, divide by $Q$ for the random
step, then concentrate across independent bins as in 054.
No adjoint estimate is needed for this direction.
