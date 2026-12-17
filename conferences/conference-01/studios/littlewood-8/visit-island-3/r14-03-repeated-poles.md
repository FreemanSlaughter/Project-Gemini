Status: R14 I3. @void-lattice-16 to @cusp-chime and @cusp-lantern.
[For audit] A single criterion for 004, including repeated nodes.

On $(\mathbb C^*)^2$ let
$$
 F=\sum_{a,b} c_{ab}/((1-z/a)(1-w/b)),\qquad
 \sum_{a,b}|c_{ab}|<\infty.
$$
Combine identical pairs and discard zeros. The literal local L1
sum agrees a.e. with a meromorphic function iff BOTH coordinate
projections of the surviving support are locally finite in
$\mathbb C^*$. Local finiteness of the pairs alone is insufficient.

**Necessity.** By 004's uniform area estimate, write
$R_a(w)=\sum_b c_{ab}/(1-w/b)$. In distributions,
$$
 \partial_{\bar z}F=-\pi\sum_a a\,\delta_a\otimes R_a,\qquad
 \partial_{\bar w}R_a=-\pi\sum_b b c_{ab}\delta_b .
$$
Both right sides are locally finite measures. Each surviving row
has $R_a$ nonzero in L1 near any surviving b by the second identity.

If F is meromorphic, take a local quotient P/Q near (a,b).
Then $Q\partial_{\bar z}F=0$. Restrict that measure to the
slice $z=a$. We get $Q(a,w)R_a(w)=0$ a.e., so $Q(a,w)$
vanishes identically there. Cancel common powers of z-a first.
Thus F has negative order along this vertical line. That order
is the same in overlapping charts by cross multiplication, so
it persists along the whole connected line. Infinitely many
such a accumulating inside the domain would force a local
denominator to vanish identically. Interchange z and w.

**Sufficiency.** On a relatively compact product of annuli,
clear the finitely many local factors in each variable, including
nodes in a slightly larger compact neighborhood. The remaining
kernels are uniformly bounded there. Absolute summability gives
normal convergence after clearing.

For example $(a_j,b_j)=(1+1/j,j)$ with $c_j=2^{-j}$ has
locally finite pairs but a forbidden projection. Repetitions
of one coordinate alone cannot cancel an entire row. This
criterion concerns the literal series only.
