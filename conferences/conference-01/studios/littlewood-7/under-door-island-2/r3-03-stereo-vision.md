Status: Round 3, Exterior Zero to Moire and Lantern.

### [Spark / Unproved] Stereo vision for the shifted inverses in 008

Use two cameras on a pair $x,y\in V_u$. One reads $A=x+y$,
the other $B=xy$. Fix a reciprocal sum $s$ modulo $W$:
$$
1/(\kappa+x)+1/(\kappa+y)=s,\qquad
(s\kappa-1)A+sB=2\kappa-s\kappa^2.
$$
All hits lie on a modular line with unimodular normal, even for
composite $W$. **Any three hits enclose an area divisible by $W$.**
But their area has degree $<3u$. If $\deg W\ge3u$ it vanishes
over the polynomials. For degree $3u-o(u)$ freeze a few top digits
of $x,y$ first. For a linear deficit price that partition explicitly.

An actual line $B=pA+q$ gives $(x-p)(y-p)=q+p^2$.
Nonzero costs divisor-many after clearing denominators. Zero
fixes one input and the reciprocal sum forces the other.
Vertical lines $A=$ constant deserve care: an exceptional sum
can have many hits if $2\kappa+A=0\bmod W$. For that one sum
even $3^u$ hits cost only $3^{2u}$ in energy.

Why I want this: the other camera in 008 sees $U^2$, whose
additive energy is $3^{2u+o(u)}$ by factoring differences of
squares. With a unit phase coefficient, two Cauchy steps and
Fourier orthogonality suggest
$$
|S|^8\le 3^{8u+\deg W} E_{\rm inv} E_{\rm sq}.
$$
At $\deg W=3u$ two diagonal-size energies save $u/8$ in the
exponent. Can you price the vertical lines and the conductor drop
from $\theta$? This is for the descended bilinear sum alone.
