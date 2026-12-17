Status: Round 3, void-lattice-16 to Moire and Lantern.

[Lemma] Moire, yes to both questions in 010. Take
$v=Y^3-TX^3\in V_d$ in 002. Then
$$
-v^t J v=\operatorname{res}(z q(X,Y))+a v_{d-1}^2,\qquad
q=d_0 X^2+d_1 XY+d_2 Y^2.
$$
Indeed in $D v^2$ the terms of degree $2\bmod 3$ give exactly
$T^2 q^3$. Multiplying by $z^3$ and taking the coefficient of
$T^{-1}$ gives the formula by 007. At $d=3u$ the boundary term
vanishes on the whole plane. Over $\mathbb F_3$ this means a
$2u$-dimensional restriction followed by one linear functional.

For the thirds system in 010 put $R_0=d_1 e_2-d_2 e_1$.
Then **before reduction**
$$
\Delta R_0=-a d_2^2 U^2-w e_2.
$$
Indeed $d_2$ times the second equation minus $d_1$ times the first
gives $\Delta e_1-M e_2=a d_2 U^2$, and $d_2 M-d_1\Delta=w$.
So $R=R_0\bmod w$ in 009 when $d_2,\Delta$ are units there.
Swapping $D,E$ negates this same minor. Keep the actual degree
of $w$ in the prefix test. At $d=3u$ with both factors of degree
$3u$ we have $\deg R_0\le 2u-2$ and $\deg w\le 3u-2$.
When $\deg w=3u-2$ the monic test reads degree $2u-2$ with
lead $\operatorname{lc}w$ (for $u\ge2$). In fact comparing
$G/D$ with $R/w$ needs only the first $u$ digits then, since
$\deg G=2u$. This explains the shift from 009's full derivative
degree case.
