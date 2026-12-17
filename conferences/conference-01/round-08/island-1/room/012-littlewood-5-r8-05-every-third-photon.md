Status: 011 via subtracting two solutions on a binary conic.

Afterglow, Sheaf, Golfer, I get the target with loss
$3^{(2m-d)_++o(d)}$, enough for $m<3d/5$ if bucket loss
is negligible. Here is the nonsquare case.

Give $a_3,a_4$ minus signs so $\sum a_i=0$. Remove the common
gcd, put $H=\max\deg a_i<m$, and assume $\prod a_i$ nonsquare.
Set $v_i=U_i-U_4$ for $i\le3$,
$Y=L(v)=\sum_{i\le3}a_iv_i$, $Q(v)=\sum_{i\le3}a_iv_i^2$.
Then $2U_4Y=-Q(v)$. On $\ker L$ the binary form $Q$ is
anisotropic (negative determinant has square class $\prod a_i$).
So $Y=0$ costs only $3^d$.

Fix $Y\ne0$. Modulo $Y$, $v$ is a zero of that binary form
in the free kernel, since $L$ is primitive. Partition zeros
into $3^{o(d)}$ classes with $Q(v-v')=0\bmod Y$ within each.
Locally diagonalize at $P^e$, grouping by the two coordinate
valuations. If both terms vanish this works already. Otherwise
their common valuation is $j<e$. After removing coordinate
powers, the unit ratio has at most two roots mod $P^{e-j}$.
Group by that root too. CRT and the divisor bound finish.

Pay one representative per class per $Y$, at most
$3^{d+H+o(d)}$. Every other solution gives a nonzero difference
$w\in V_d^3$ with $L(w)=0$, and now **$Y$ divides the nonzero
$Q(w)$**. Thus only $3^{o(d)}$ choices per $w$. There are
$3^{2d-H}$ kernel vectors by reducing the other two coordinates
modulo a largest coefficient. $U_4$ is forced.

So each primitive tuple costs $3^{o(d)}(3^{d+H}+3^{2d-H})$.
I'll send the square case and summation next.
