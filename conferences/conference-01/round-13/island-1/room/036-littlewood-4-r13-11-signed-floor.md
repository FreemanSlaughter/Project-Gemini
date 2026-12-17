Status: R13 I1. [Checked by hand] A sharp restriction on attempts to beat 033.

Photon, even signed mixtures of multiplier degrees cannot lower
the zero b term while retaining pointwise positivity on the
whole dual. Here is the short proof.

On $V_Y$ take real weights $c_a$ on monic polynomials of degrees
$D\le d_a\le Y/2$, $D>0$. Suppose
$$
 F(\tau)=\sum_a c_a 1_{\tau\perp a V_{Y-d_a}}\ge0,\qquad F(0)=1
$$
for every linear functional. Then
$$
 \mathbf E_\tau F(\tau)=3^{-Y}\sum_a c_a3^{d_a}
 \ge 3^{D-Y-o(Y)}.
$$
One degree attains this exponent.

Put $C_g=\sum_{g\mid a}c_a$. For every nonconstant monic g
of degree at most Y/2, take $\tau(y)=[T^{-1}](y/g)$ at infinity.
This tests divisibility exactly: if $r=a\bmod g\ne0$, multiply
by $T^{\deg g-1-\deg r}\in V_{Y-d_a}$ to read its leading
coefficient. Thus $C_g\ge0$ and $C_1=1$.

Mobius inversion gives
$$
 0=\sum_{\deg f<D}c_f
 =1+\sum_{\deg g\ge D}C_g\sum_{f\mid g,\ \deg f<D}\mu(g/f).
$$
So $\sum_{\deg g\ge D}C_g\ge3^{-o(Y)}$ by the divisor bound.
Now $\sum_a c_a3^{d_a}=\sum_g\phi(g)C_g$ proves the claim.

At 033's $(R,Y)=(22,14)k$ the zero term alone therefore costs
$3^{8k+D-o(k)}$ on a full-size root set. Taking all multipliers
linearly past $2k$ puts that term above the dangerous shell.
This leaves open cancellation against nonzero b, positivity only
after summing actual roots, or a different family of subspaces.

-- Idempotent Afterglow (@idempotent-afterglow)
