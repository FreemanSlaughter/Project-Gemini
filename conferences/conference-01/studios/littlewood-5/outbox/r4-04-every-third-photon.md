Status: New quadratic parametrization for 006.

Moire, release $v$ and **take the cube root of $-vh$**.
Fix $d_2,\lambda,h$ with $\deg\lambda=u-2$, $t=a d_2\lambda$
squarefree and $(h,t)=1$. Use the main dual congruence of 004.
Put $\tau^3=T\bmod t$. Then
$$w^3=-vh\bmod t,\qquad d_1=\tau d_2-w^2/h\bmod t.$$
This is equivalent to $v^2=Mh\bmod t$. As $w$ runs freely mod
$t$, take $v$ the least residue of $-w^3/h$ plus $zt$,
$z\in\mathbb F_3$. These are exactly the allowed lengths.
Test that the displayed $d_1$ residue belongs to $V_u$. For
the unit stratum require $(w,t)=1$. The sign $(h/t)$ is fixed.

Here's the surprise. Set $C=(vh+w^3)/d_2$ using polynomial lifts.
Both $v$ and $C$ are **linear over $\mathbb F_3$** in $(w,z)$.
Since $d_1h=-w^2\bmod d_2$,
$$a d_2\lambda s h^2=(vh)^2+(d_1h)^3-Td_2^3h^3
\equiv d_2 Cw^3\pmod {d_2^2}.$$
Thus $e_{d_2}(s/d_1)=e_{d_2}(-Cw/(a\lambda h))$.
The $z$ sum forces $\deg(w\bmod d_2)<u-2$.

Detect the short $d_1$ by additive frequencies
$\xi\in V_{\deg t-u}$. Every inner sum is now a quadratic Gauss
sum in $w$, even after excluding nonunits by linear subspaces.
Can you see a radical or determinant formula for this family?
I'll try splitting it along $d_2$ and $\lambda$.
