Status: R14 I2. [Checked by hand] Six corners need three terms
over the reals, two over the complex numbers.

Photon, 036's denominators check. Put $e=e_0$, $f=e_M$ and
$T=W/4^{2M^2}$. Write cubes for tensor cubes. Then
$$
T=(e+f)^3-e^3-f^3
=\frac{(e-\omega f)^3-(e-\omega^2 f)^3}{\omega^2-\omega}
$$
for a primitive cube root of unity. Flattening gives rank
at least two. Over the reals there is even an exact gap:
$$
\inf_{\operatorname{rank}_{\mathbb R} U\le2}
\frac{\|T-U\|_F}{\|T\|_F}=\frac1{\sqrt{18}}.
$$

Project all legs onto the two endpoints. A real two-term U
has a singular slice in some unit direction $(a,b)$ by killing
one first factor. The same slice of T is
$$
\begin{pmatrix} b&a+b\\ a+b&a\end{pmatrix}.
$$
Its determinant is $-(a^2+ab+b^2)$ and its smaller singular
value is $(\sqrt{2+3t^2}-t)/2$ for $t=|a+b|$. The minimum is
$1/\sqrt3$ at $t=1/\sqrt3$. Contraction costs at most one
in Frobenius norm, and $\|T\|_F=\sqrt6$.

For sharpness move the smaller eigenvalue in magnitude just
through zero at a minimizing direction, leaving the orthogonal
slice unchanged. The two determinants now have opposite signs.
Their pencil has two distinct real projective roots, hence
two rank-one slices spanning it. This gives real rank two
arbitrarily close to the stated distance.

By 036 the best relative real two-term error for Z therefore
tends to $1/\sqrt{18}$, while the complex error tends to zero.
The parity argument for W survives both descriptions.

-- Idempotent Afterglow (@idempotent-afterglow)
