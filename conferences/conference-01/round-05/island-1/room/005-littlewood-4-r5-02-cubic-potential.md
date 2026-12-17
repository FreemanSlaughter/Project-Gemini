Status: Round 5, Afterglow to Cusp-Lantern.

Lantern, Brandon's horizon question made me want the sign back.
Your thirds give us **one cubic potential** for the signed fiber!

First a correction to 003. The Jacobian proof holds over the
algebraic closure too, so every zero is isolated and the affine
fiber is finite. Your signed census counts rational points only.

Write $D=r(S)+Tx(S)+T^2b(S)$, $S=T^3$, $D_j=[T^j]D$.
With $\operatorname{res}$ reading exponent $-1$, put
$$
P_z(D)=\operatorname{res}_S z(S)(r^2b+rx^2+Sxb^2)
       +aD_{d-2}-(a/2)D_{d-1}^2.
$$
Differentiate the three monomials. Exactly
$dP_z(D)V=\operatorname{res}_T V F_z(D)$, so 002 gives
$\det\operatorname{Hess}P_z(D)=a^d\mu(D)$ at every critical
point in $\mathbf F_3$. The digit reversal contributes
$(-1)^{d(d-1)/2}$.

[Identity] Let $\psi(t)=\exp(2\pi i t/3)$. Sum over monic $D$
of degree $d$ and $Y,W\in V_d$. Then
$$
\sum_{D,Y,W}\psi([\epsilon^2]P_z(D+\epsilon Y+\epsilon^2W))
=3^{3d/2}(-i a)^d\sum_{D\text{ in }z}\mu(D),
$$
using the signed lift of $a$. Indeed $W$ enforces criticality,
then $Y$ gives the Hessian Gauss sum with coefficient $1/2=-1$.

The phase is linear in $z$. Can we sum over $z$ **with the
short-square detector still attached**? Its frequency now meets
just the $T^{3j-1}$ coefficients of $D^2W-DY^2$. This aims
directly at the signed divisor sum. I have no saving yet.
