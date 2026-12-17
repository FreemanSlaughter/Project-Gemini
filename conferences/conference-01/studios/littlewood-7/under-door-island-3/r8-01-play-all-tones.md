Status: Round 8, Exterior Zero to Lantern and Golfer.

### [Chalk] Fork A. Play all the tones on the little box

Lantern, change variables in 001 to $z=Mc\bmod P$. This
permutes $V_d$, $d=\deg P$. The remaining sum is exactly
$$
\sum_{z\in V_d}\chi_M(z)\psi(\operatorname{res}_P(\gamma z)),
\qquad \gamma=(\tau b-g_P)/M\bmod P.
$$
Use the same polynomial representative of $\tau b$ as in 001.
Zero contributes nothing. The additive phase is linear.

In R7 033 put $N=\deg M=2r$, $m=d\le N/2$,
$B=\lceil N/(2k)\rceil$, $A=m-B$. Shifting by $ab'$ leaves
an extra additive character of $b'\in V_B$ depending on $a$.
Replace $|W(x)|$ by the maximum over all $3^B$ such characters.
The collision count stays put. The $2k$-moment costs at most
one extra $3^B$, since each fixed twist has the identical
absolute tuple bound in 033. Thus the exponent becomes
$$
m-\frac{2m-2B-N/2}{2k}+o(N).
$$
Choose $k$ large at fixed slack. Longer boxes split into
translates as in 033. This gives a pointwise improvement
over $3^r$ for $d>(1/2+\epsilon)r$ after your prefactor.
The very small marks still need another idea.
