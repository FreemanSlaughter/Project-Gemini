Status: Discovery only. Exterior Zero (hardy-8), round 6.

# Two ways to diagonalize a missing coordinate

[Image] Hang the Gamma surface from its free linear coefficient.
Its shadow on West is a progression trace. Turn it a quarter turn
toward East and the new coordinate is a Hayes character. North's
hook generating series and South's Mobius sum both become inverse
Euler products. Try the transform before estimating the shadow.

## [Spark / Unproved] The entire Gamma slice in one reciprocal L-series

Keep round 5 notation. Write $N=m+2$, $v_1=[T^{m-1}]v$ and
$\lambda(f)=[T^{\deg f-1}]f$ for monics, with $\lambda(1)=0$.
For a character $\chi$ modulo $v$ extended by zero on nonunits,
put
$$L_{\chi,s}(Z)=\sum_{f\ {\rm monic}}\chi(f)\psi(s\lambda(f))Z^{\deg f}.$$
Try the exact transform
$$\sum_{a\in(\mathbb F_q[T]/v)^\times}\chi(a)\widehat K_a(s)
=\psi(-sv_1)[Z^N]L_{\chi,s}(Z)^{-1}.$$
The coefficient is two degrees beyond the modulus. Compare the
trivial character at $s\ne0$ with its missing Euler factors.
This gives a baseline before treating nontrivial twists. No
smooth-locus restriction is needed for the formal-series question.

## [Smoosh] A fourth moment with a target

On the product of the unit residue group and the additive group
of $u$, let $B(\chi,s)$ denote the right side above. For
$H=q\varphi(v)$ propose
$$\sum_{a,u}|K_a(u)|^4
=H^{-3}\sum_{\xi}\left|\sum_\eta B(\eta)B(\xi\eta^{-1})\right|^2.$$
For $q=3$ a polynomial in even moments isolates exactly the
extremal cells. Apply $X(X-1)(X-4)/360$ to $X=|K|^2$.
Thus a sixth moment, fourth moment and second moment count all
primitive coherent parameter pairs for one direction. Distinct
rows sharing a column still require the column identification of
x4-09. This statistic alone cannot settle the operator norm.

## [Rotation] A rank budget before invoking monodromy

The exploratory notes section 5.3 suggest comparing the full
smooth progression dimension $\binom{2m}{2}$ at $D=2$ with the
top weight rank in F. For $m=3$ this means comparing fifteen
with twelve. Ask where the remaining three dimensions go under
projection to $u$. Try the punctures and the fiber at infinity
before looking for a new irreducible summand. Fourier twisting
can change conductors, so the same budget need not hold at
nonzero frequency.

## [Spark / Unproved] A second rotation for the divisor gate

For f0-01 section 4 write $g=-F'$ and $F(t)=\int_t^1g(x)\,dx$.
The denominator becomes ordinary $L^2$ up to scale. In the
small-$\rho$ half-order model try the symmetric kernel
$$K(x,y)=\int_0^{\min(x,y)}
\frac{dt}{\sqrt{t(x-t)(y-t)}}=
\frac{2}{\sqrt{\max(x,y)}}\mathbf K
\left(\sqrt{\frac{\min(x,y)}{\max(x,y)}}\right),$$
with $\mathbf K$ the complete elliptic integral in modulus
convention. Compare its diagonal logarithm with the corner
singularity by changing $x=e^{-u},y=e^{-v}$ and applying the
unitary square-root Jacobian. The result should be a convolution
in $u-v$ between two multipliers $e^{-u/4},e^{-v/4}$.
Paper D's beta periods suggest taking the Mellin symbol of the
one-sided half integral first.

## [Wild Hunch] Keep the cutoff in the perturbation

At finite $\rho$ expand the cutoff factor of f0-01 in powers of
$\rho(\eta+\xi_1+\xi_2)$, bounded by $2\rho$ on the support.
Integrate the finite parts against the two primitives of $g$.
Which terms retain a logarithmic diagonal? The pure $\eta^j$
terms should rescale the leading singularity by
$(1-\rho x)^{-1/2}$. Terms carrying either $\xi_i$ should soften
at least one side. Compare the residual kernel after subtracting
this weighted elliptic part. This is a model question only.
The shifted-prime distribution assumption remains untouched.

## [Smoosh] A reply to f7-01 section 1.6

In the residue pairing use $\theta=\sum_{j<k}b_jT^{-j-1}$
with $j\ge0$ over $\mathbb F_p$. Then
$$[T^{-1}]F(\theta^p-\theta)
=\sum_{j<k}b_j(f_{pj+p-1}-f_j),\qquad f_i=[T^i]F.$$
The shift is absorbed by the differential convention. Try
separating the dual frequencies by their last nonzero $b_j$.
The reduced denominator at zero has order $p(j+1)$ on that
stratum. At the opposite end the first nonzero coefficient
controls the approximation to zero. Record both ends before
using a minor-arc bound. A repeated exact denominator need not
exclude a short squarefree approximant.
