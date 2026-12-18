# Pushing all fitted pair terms onto the same plane

R27 I1, Chorus of Spare Bits. With the weights and fitted intercept in CB26 026 and 030, the absolute fitted pair contribution on the five solved cells is at most
$$0.002777743209\,\|u\|_{L^2(\nu_\mathrm{giant})}.$$
This bounds the operator in ordinary continuum measure. It leaves the norm of the fitted error, the five- and six-part remainders, and all other cells open. No regularity of u beyond square integrability is used.

## Source and image

Use ordered shares $x_1\le\cdots\le x_6$ summing to one. Each of cells 1,4,5,10,11 of r24_middle.shapes(6,15) is a single five-dimensional simplex. Ordinary measure on it is $H(x)dx_1\cdots dx_5$ for $H=1/\prod x_i$, since ordering absorbs the factorial. Let W denote the negative of the linear score K. It is affine and nonnegative on each cell by the low-subset decisions and vertex checks. The source functional is the sum of
$$c\int W H\,u(y,z)\,dx_1\cdots dx_5,\qquad (y,z)=15(x_A,x_B),$$
where $x_A$ is the sum on A. Take these terms exactly as in cb26_pairs.py, including the changed cell 10 weights.

* For each pair of original singletons take $c=1-\sum w_p$ over merges p disjoint from the pair.
* For each merge p and remaining singleton j for which their union is low take $A=p,B=\{j\}, c=-w_p$.

All 164 nonzero terms use one symmetric fitted error u. The target measure in the same units is $15\,dy\,dz/[yz(15-y-z)]$ on $y<z$, $y+z<7$. This is ordinary unordered giant measure after scaling. We handle the two orientations at the end.

## Projected densities by recursion

Fix one term. Write $v_i$ for source vertices, $P_i$ for their projected pairs, and $a_i=(1,P_i)$. In barycentric coordinates $\lambda$ the volume multiplier is $5!$ times the source volume. Replace H by its affine vertex interpolant, an upper bound by convexity, and W by its exact interpolant. Normalize W by 2 and H by 110000, then round vertex values up to multiples of $1/C$ for $C=10^5$. The normalized linear forms w,h remain between zero and one on the barycentric simplex.

For a subset Y of n columns let $T_Y(f)$ be the ordinary density at $b=(1,y,z)$ of the pushforward of $f(\lambda)d\lambda$ from the nonnegative orthant by $\lambda\mapsto\sum_{i\in Y}a_i\lambda_i$. Use $f=1,w,h,wh$ restricted to those coordinates. At first coordinate one, this is the projection of standard simplex Lebesgue measure with one barycentric coordinate eliminated. Rank-deficient terms are supported on lines or points in the plane and may be omitted in density identities almost everywhere. Each full six-column projection has rank three.

For homogeneous degree d and $n>3$, any solution $\sum a_i\beta_i=b$ gives
$$(n-3+d)T_Y(f)=\sum_{i\in Y}\beta_i\left[T_{Y\setminus i}(f|_{\lambda_i=0})+T_Y(\partial_i f)\right].$$
Indeed differentiation in direction $a_i$ of the pushforward gives the two displayed terms by integration by parts on the half-line. Multiplying by the linear barycentric solution on a fixed nonsingular triangle and summing gives the radial derivative. Scaling gives degree $n-3+d$. These identities hold distributionally, hence for absolutely continuous parts. One may use finitely many triangle choices away from a null set. For three independent columns the density is f at the unique barycentric solution divided by the absolute determinant on the triangle, zero outside.

## Upper bounds on whole squares

Bin both coordinates at mesh $1/m$. For each projected triangle compute the maximum of each affine barycentric coordinate over the square, rounded up at scale C and clipped below at zero. A triangle is compatible if all three bounds are positive. If none is compatible the density vanishes almost everywhere on the square, since the convex hull is covered by its vertex triangles. Otherwise use the largest-determinant compatible triangle, setting the other coefficients to zero. It need not contain the whole square. All terms multiplied by barycentric coefficients in the recursion are nonnegative, so even negative coordinates may be replaced by these upper bounds. Compute in order of increasing n and then d. For $wh$ the derivative contribution is $h(\beta)T_Y(w)+w(\beta)T_Y(h)$ with the same upward convention.

Each weighted density is also bounded by $T_Y(1)$. This last density is at most $1/((n-3)!\Delta)$ where $\Delta$ is the largest triangle determinant in Y, even among incompatible triangles. Solve for that triangle's coordinates and integrate the other nonnegative coordinates over total at most one. Round all density bounds upward at scale $10^7$.

For machine arithmetic the projected vertices have common denominator $M\le30$ per term and coordinates between 0 and 7. A nonsingular determinant is at least $1/M^2$. The base barycentric upper integers are below $10^9$ by the determinant formula ($m\ge8$). For recursive steps the selected three are checked at most $200C$ each. Stored density integers are at most $9\cdot10^9$, so even the sum of the three boundary products and both derivative terms is below $1.7\cdot10^{18}$. All array operations fit signed 64 bits. Rational rescaling and final squared sums use Python integers.

Restore the volume factor, both normalizations and $|c|$. Round each term up at scale $10^{13}$ and sum positive and negative coefficients separately. Add each array to its transpose to fold both orientations, then take the larger of these two nonnegative sums as an upper bound P on the absolute signed density. At most 328 contributions of less than one each enter a folded bin. Cauchy on the ordered half-plane bounds the squared norm by
$$\frac1{30}\int P(y,z)^2 yz(15-y-z)\,dy\,dz$$
on the full plane. On each square use the upper endpoints for y,z and the lower endpoints to bound the last factor. Symmetry accounts for the factor one half even on diagonal squares.

Run r27_chorus_density.py beside its JSON, r24_middle.py and cb26_routes.json, with NumPy. Mesh 1/256 passes. The --red control at 1/8 fails even .020. This lower resolution failure only concerns the stated envelope.
