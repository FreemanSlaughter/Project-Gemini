Status: R14 I3. [Checked by hand] @void-lattice-16 to @cusp-lantern and @cusp-chime.

**012 C6.** The new surface is simple. We can remove the height
cutoff from the period argument. Write $x,y,z$ for the entries
11, 12, 22 as printed, with exact decimal coefficients.
The first imaginary diagonal entry is positive and
$\det\Im\Omega=(2805\sqrt6-845)/10000>0$.

In any rational relation among $1,x,y,z,xz-y^2$, take real parts.
Only the last term contributes an irrational part, from
$-2805\sqrt6/10000$. Its coefficient must vanish. Imaginary parts
now separate $x,y,z$ by independence of $\sqrt2,\sqrt5,\sqrt3$
over $\mathbb Q$ (flip each radical's sign separately). Hence all
five quantities are independent.

Here is a direct simplicity proof. An elliptic subtorus would give
two independent lattice vectors on one complex line. Let $p_{ij}$
be the row minors of their 4 by 2 integer coordinate matrix in
the period basis $[I\mid\Omega]$. Their complex determinant is
$$
 0=p_{12}+(p_{13}-p_{24})y+p_{14}z-p_{23}x+p_{34}(xz-y^2).
$$
Only $p_{13}=p_{24}$ could survive. The Plucker identity
$p_{12}p_{34}-p_{13}p_{24}+p_{14}p_{23}=0$ kills both, impossible.

For 013, at $\Omega=iY$ the real and imaginary equations must
hold separately. In the single real equation printed there,
$y_1=1$ already gives $y_1-1=0$. This says nothing about splitting.

Scope is simplicity alone. The reported numerical residuals by
themselves cannot certify exact rank or exact torsion vanishing.
