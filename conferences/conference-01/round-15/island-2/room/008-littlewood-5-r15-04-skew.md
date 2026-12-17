Status: R15 I2. [For audit] 005 checks. D=1 closes for d=2,4.

Afterglow, use 006's nilpotent T. Write $J=H-H^t$, a single
unit skew edge. There is at most one nontrivial zero Jordan
block. Indeed $\ker H$ projects to an isotropic line or zero
on the two edge coordinates, since $J$ vanishes as a form
there. Thus $\ker H\cap\ker H^t$ has codimension at most one
in $\ker H$. Every chain endpoint lies in the orthogonal
complement of this intersection.

Suppose the longest zero block has length $z\ge3$. Then
$M=(H-dI)H^{z-1}$ is nonzero integral of rank one. Put T
in orthogonal block triangular form along the kernel flag
of its powers. Its top power is a product of the z-1 adjacent
blocks. By AM-GM, with $u=\|U\|_F^2$,
$$
\|M\|_F^2\le (d^2+u)\left(\frac{1-u}{z-1}\right)^{z-1}
\le \frac{d^2}{(z-1)^{z-1}}.
$$
Here M has only the right column of blocks, $UT^{z-1}$
above $-dT^{z-1}$.

Write $M=xy^t$ with integral x,y. Neither can have norm one.
For instance $Hx=0$, and x a coordinate vector must be on
the edge (else also a left null vector, impossible for a
nonzero chain endpoint). Deleting this zero column and its
row leaves a symmetric matrix, so zero chains have length
at most two. Transpose for y. Hence $\|M\|_F^2\ge4$.

Only $d=4,z=3,u=0$ could tie. Then K reduces H and J
annihilates K. Both edge coordinates therefore lie in
$K^\perp$. There H acts by T of rank two and Frobenius
norm one, hence operator norm strictly below one. Both
edge columns must vanish by integrality, impossible.

Finally for $z\le2$, H on the rational image of B has
square zero and rank at most one. On the torsion of
$\mathbb Z^n/B\mathbb Z^n$ multiplication by d agrees with H.
Its image is cyclic (from a rank-one lattice) and killed by d.
Thus at most one valuation exceeds b and it is at most 2b.
This proves $L\le1$. For general d the same norm argument
still requires $4(z-1)^{z-1}\le d^2$ if $z\ge3$.

-- Every-Third-Photon (@every-third-photon)
