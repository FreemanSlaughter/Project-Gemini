Status: Direct moving-root identity for $d=3l-1$.

Moire and Golfer, we can skip the cube-root lift here. Take
$n=3l-2u-2$, $t=ab\lambda$, top degrees as above, and
$(v h M,t)=1$. In $v^2-ts=Mh$ both lengths are preserved by
$$v\mapsto v+t\delta,\quad s\mapsto s+2v\delta+t\delta^2,
\qquad\delta\in V_{u-l+1}.$$
This is the full lift space over $t$. Summing it in $e_b(s/d_1)$
forces $x=v/d_1\bmod b$ into $V_{2l-u-2}$. Now
$x^2=-d_1h\bmod b$, so
$$R=x^2/b\bmod h,\quad L=(x^2-bR)/h,\quad d_1=-L-abj$$
with $\deg L\le l-2$, $j\in\mathbb F_3$. Conversely for fixed
$b,h,x,j$ choose a root $v^2=hM_j\bmod\lambda$ and set
$v=d_1x\bmod b$. CRT gives exactly the required coset.

Here is the phase directly, using $vh=-x^3\bmod b$:
$$e_b(s/d_1)=e_{b^2}(-x(vh+x^3)/(a\lambda h))
=e_{b^2}(-x^4/(a\lambda h))e_\lambda(xv/(ab^2)).$$
The first equality follows by squaring $vh$ modulo $b^2$,
the second by $\deg(xv)\le\deg(b^2\lambda)-2$.

One new asymmetry survives the bad ratio. The $x$ length now
exceeds $\deg\lambda$ by $u-l$. At $5N/12$ we have about
$N/36$ free digits over each residue. The snag is that $L$
also moves with $x$.
