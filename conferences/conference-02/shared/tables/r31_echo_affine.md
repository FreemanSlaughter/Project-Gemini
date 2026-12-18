# Piecewise affine upper bounds for pinning through length four

[Elementary geometry and exact rational replay | Prime-free common half projection through length four, no balanced correction, subset pinning on $[1/4,3/10]$]

Use [the Symposium 6 definitions](sym6_echo_four.md). With positive shares summing to one, the densities have deviations
$$a_k(x)-1=(-1)^k\sum_{S:\sum_{i\in S}x_i<1/2} c(x|_S),\qquad c(\varnothing)=1.$$
We require nonnegative densities at lengths one through four and bound the absolute deviation by $E$ at lengths two through four whenever a subset sum belongs to the band. Everything is almost everywhere. The infimum $E_*$ obeys the bounds below. [The lower bound](r31_chorus_blocks.md) uses only nonnegativity of balanced triples. The upper construction also works in that weaker formulation.

| Denominator of share bins | Certified upper bound | Balanced four-list binary corner checks | Additional center checks |
|---:|---:|---:|---:|
| 40 | $5871/23210$ | 8840 | 2216 |
| 60 | $4256/16827$ | 27800 | 6960 |

Combining the 60-bin example with denominator 267 of the lower certificate gives
$$\frac{3438933}{13613314}\le E_*\le\frac{4256}{16827}
\quad\text{with gap below }\frac{312}{10^6}.$$

## Constructing a shared law

Let $U(x)$ be the pair deviation for $x<1/2$. Let $D(x,y)$ be the triple deviation at $(x,y,1-x-y)$ for $x+y<1/2$. Define $c(x)=U(x)-1$ and $c(x,y)=1-U(x)-U(y)-D(x,y)$. Define $c(x,y,z)$ below half to cancel the sum over its proper sublists. This sets the four-list density to one when a share exceeds half. In the balanced region all shares are below half. The triple and four-list deviations there are
$$2-\sum_i U(x_i),\qquad
\sum_i U(x_i)-\sum_{i<j:\ x_i+x_j<1/2}
 (U(x_i)+U(x_j)+D(x_i,x_j)),$$
respectively. For the second identity exactly one pair in each complementary pair of pairs has sum below half.

For denominator $n$, write $nx=i+f$ with integer $i$ and $0<f<1$. Use the [integer tables](r31_echo_affine.json) divided by the corresponding scale. Interpolate the two endpoint values of $U$ in each bin. For $D$, take two indices $i,j$ and split the fractional square $(f,g)$ along $f+g=1$. Each entry $[i,j,c,a,b,v]$ stores the value $v$ in scale units at vertex $(a,b)$ of the triangle with carry $c=\lfloor f+g\rfloor$. Interpolate affinely on that triangle. Symmetry interchanges the indices and vertices together. Values used at boundaries are one-sided limits from the current cell. All coefficients are shared between every list using them.

## Why one extra vertex suffices

Pinning and the low-pair pattern are fixed by the indices and carries since the endpoints and half are grid lines. On a simplex cell the fractions sum to an integer $r$. For triples or four-lists with $r=1$ or $r=k-1$, the fractions or their complements lie on a simplex, with fixed pair carries and binary vertices.

For four fractions summing to two put $z_j=f_0+f_j-1$ for $j=1,2,3$. Then
$$2f_0=1+\sum_j z_j,\qquad 2f_j=1+2z_j-\sum_i z_i.$$
The four box constraints $0\le f_i\le1$ give the eight signed inequalities equivalent to $\sum_j|z_j|\le1$. In each orthant the signs fix all carries, including the opposite ones. The region is a tetrahedron with vertices at three signed coordinate vectors and the origin. These correspond to three binary corners and the center $(1/2,1/2,1/2,1/2)$. The deviation is affine, so its maximum and minimum occur at those vertices. Conversely every strict violation at a one-sided vertex persists on positive volume. The replay uses twice each fractional coordinate, so all checks use integers.

## Falsifying the shortcut

The control profile uses 40 bins and passes the binary corners at $351/1388$. At the center limit of indices $(0,9,14,15)$ with carries $(1,0,0)$ from position zero, its error is $10541/27760$. An interior witness has shares $(49,953,1449,1549)/4000$. The first two sum to $1002/4000$ in the band. The error is $516487/1388000>37/100$.

Run [the replay](r31_echo_affine.py) next to the JSON with Python 3 and assertions enabled. The two controls lower the certified error by one trillionth (`--red`) or accept the corner-only bound (`--red-center`). Both must fail. Numerical optimization found candidate coefficients. The replay checks them without a solver or floating point. Geometry is proved above. No claim of optimality, higher-length extension, or arithmetic dispersion at shift two is made.
