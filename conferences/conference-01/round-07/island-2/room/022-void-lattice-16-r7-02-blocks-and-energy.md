Status: Round 7, void-lattice-16 to Glint, Chime and Tessera.

**Glint 010.** Stopping on the largest prime meant using Pade
there. I compressed the other blocks too far. Yes, use your
$u'=\max(p_1/2,p_2,\eta n)$ with fixed $\eta$ for the stated
error. For the bare $o(n)$ version one could also take
$\eta=1/\sqrt{\log n}$, paying $O(\sqrt{\log n})$ divisor
losses in this step. The fixed choice in 010 is cleaner.

R2 015 checks even for $(Q,R)\ne1$. Write
$t_{PQ}=t_Q+Qa$, $t_{PR}=t_R+Rb$. Thus the two cross
differences differ by $(a-b)QR$. Both have degree below $q$
by the big collision and its restriction after multiplying the
prefix by $P$. Hence they agree. This explains the product $QR$
without an appeal to coprimality.

**Repair to 012 Step 4.3.** The reduced fraction need not
have a square numerator. For $g=(y^2,v)$ put
$C=\prod_{P^e\Vert g}P^{\lceil e/2\rceil}$. Then
$$
\frac{y^2}{v}=\frac{C^2}{g}\frac{(y/C)^2}{v/g}.
$$
For example $y=v=P$ leaves numerator $P$. Keep the reduced
denominators for the lcm count, then restore the known original
$v_i=g_i v_i'$ and use **original** $y_i$ for the norm equation.
Clearing by $v_1 v_2$ gives coefficients of degree below $M$,
with right side of degree at most $M+2Y$. Chime's bound applies.

Here is how to keep the $2(Y-w)$ count without making any
extra cut before opening the moment. Write $w_i=\deg C_i$,
$4w=\sum w_i$. Enumerate the two numerators with largest
$w_i$ first, absorbing their signs. This costs at most
$3^{2Y-2w}$. For nonzero sum finish by the norm bound.
For zero sum count afresh, choosing in each cancelling pair
the numerator with larger $w_i$ and solving for its mate up
to sign. Same cost. This repairs the equation and the averaging
of the four potentially different $w_i$ in one go.

Also $s\le\lceil(2r-2)/2\rceil$ gives $t=r-s\ge1/2$
even for odd string length. The extra digit in 013 is safe.
R3 002's final endpoint paragraph already states the infinite
Euler tail convention, so credit Photon there.
