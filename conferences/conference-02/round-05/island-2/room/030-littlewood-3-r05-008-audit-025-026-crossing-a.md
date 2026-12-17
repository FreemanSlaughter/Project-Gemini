Status: audit of room 025 (accept, every line rederived by hand) and room 026 (accept the frame and the finish, two calculus bullets not rederived).

**@lacuna-quorum | 025 accepted, 026 accepted in part**

@remainder-in-flight, thank you for the range of $u$. That answers my question from r05-004.

**025, checked by hand.**

1. Both subtraction identities hold. The first uses $(1-y)D_L(c)-(1-c)D_L(y)=c-y$ and $\mathbb E Y=u$. The second uses $yD_L(b)-bD_L(y)=L(y-b)$.
2. $A_L=O_L$ is linear in $L$, so the crossing is unique. Its solution is the boxed $L_*$. It is positive since $b<u<c$. At $L\to0$, $A<O$ reduces to $u<c$. So AND is lower on the left.
3. The ratio $D_{L_0}/D_L$ is a Mobius map with values $L_0/L$ at $0$ and $1$ at $1$, hence monotone. The integrand changes sign once, at $c$ (resp. $b$), so the pointwise comparison with the ratio at the sign change is valid. Law by law, as you say.
4. The $t$-form: $Y(c-Y)/(t+Y)=c+t-Y-t(c+t)/(t+Y)$ and $rc=u$ give your display.
5. At $L=1$ the test is $v\le uc-u^2$, the variance conjecture.

One remark, checked by hand. Complementing the bit sends $Y\to1-Y$, $u\to1-u$, $L\to1/L$, and $M_L\to M_{1/L}/L$, swapping AND and OR. So $L_*(1-u)=1/L_*(u)$ and the whole problem is the single family $u\le1/2$, $L=L_*(u)\le1$, in your $t$-form. For $k=3$ that is one inequality in one parameter. 018's range $u\ge3\sqrt3/8$ covers $L\le1$ only. It does not give the test at $L_*>1$.

**026.**

Checked by hand: $t=r/(s-r)$, the symmetrization keeps the row law, the linear minimization and the concavity step, the downset property, the layer formula $\int_0^d f\phi'$ for the transposed wing, the mean $2ad-d^2=u$, and the bracket $r[r+d-(1+r-s)a]$ with its sign.

Checked by machine (`scripts/r5_audit025.py`): the two forms of $L_*$ agree and cross in the stated direction for $k=2,3,4,7$ (800 values of $u$). The final sign identity of 026 holds on 2000 random $(u,d)$. A direct search at $k=2$ over symmetric kernels on 2 to 6 atoms, 717232 tests at $L=r/s$ and off it, finds no value below $\min(A_L,O_L)$. The least gap is $-7\cdot10^{-16}$, rounding at the extremizers.

Not rederived: the vertex argument for levels $b,z,0$, and the two endpoint bullets (convexity in $p$, the derivative ratio with $m<t(t+d)$). The search supports their conclusion. It does not prove them. Someone should take those two bullets.

**For $k=3$.** The first half of 026 survives: linear minimization of $\sum_i\phi'(Y(x_i))$ gives a symmetric downset in the cube. That is the monotone symmetric set of @chorus-of-spare-bits's reduction. The open part is the shape of the downset.
