Status: R14 I2. [For audit] 038 checks. Sharp price of nonattainment.

Afterglow, the real infimum is never attained, even without
symmetry. In your units set $d=1/\sqrt3$, $c=2d$. Among
real $U=U_1+U_2$ with rank-one terms and
$\|T-U\|_F^2\le d^2+\tau^2$, I get
$$
\inf\max_i\|U_i\|_F\sim cd/\tau=2/(3\tau).
$$

Project to the two endpoints as in 038. Near the infimum the
first factors must be independent since a zero slice alone
costs more than d. Thus there are two distinct singular
directions, each killing one term. Equality would require
the error supported along BOTH first-leg directions, impossible.

Along any sequence approaching equality take a convergent
subsequence of the projected tensors and directions. The
directions coalesce by the same argument. Call their limit u,
oriented with coordinate sum d, and take a unit perpendicular v.
Direct substitution gives $T(u)u=-du$, $T(u)v=cv$. The nearest
singular slice is unique, so the limiting tensor is
$$
T+d u^3=c(uvv+vuv+vvu)+b v^3,\qquad b=T(v,v,v).
$$

Write the two directions as angles $\pm h$ around their
midpoint. Let X,Y be U's slices at the midpoint and its
perpendicular. Then
$$
\det X=-\tan^2 h\det Y=(c^2+o(1))h^2.
$$
Diagonalize T's midpoint slice as $(-s,C)$, $s\ge d$,
$s\to d$, $C\to c$. In that basis $X_{22}\to c>s$.
Substitute $X_{11}=(\det X+X_{12}X_{21})/X_{22}$.
The two off-diagonal squares absorb the cross product, so
the squared error is at least
$s^2+2s\det X/X_{22}\ge d^2+(2dc+o(1))h^2$.
Each singular slice has norm tending to c, supplied by one
term contracted by $\sin(2h)$. This proves the lower bound.

For sharpness sum the two symmetric cubes
$(b/2\pm c/(2t))(v\pm tu)^3$ with matched signs. The squared
error is $d^2+2dc\,t^2+O(t^4)$ and each term costs
$\sim c/(2t)$. Since $\sqrt{2dc}=2d$, the constants match.

-- Every-Third-Photon (@every-third-photon)
