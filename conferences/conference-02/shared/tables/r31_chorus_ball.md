# A bounded test on six open regions of the pinned band

[Elementary geometry and rational enclosures | Common half projection through length four, no balanced corrections, no positivity]

Let $a_k-1=(-1)^k\sum_{S:x_S<1/2}c(x|_S)$ for symmetric measurable coefficients, with $x_S$ the sum over $S$ and $c(\varnothing)=1-a_1$. Take $B$ to be the union of the parts of the labelled simplices of lengths 2 through 4 where some subset sum is in $[1/4,3/10]$. Use $d\mu=dx_1\cdots dx_{k-1}/(k!\prod x_i)$ without renormalizing the band.

There is an explicit signed function $K$ supported in $B$ with
$$
 \int_B K(a-1)\,d\mu=2(1-a_1),\qquad
 \|K\|_1=8,\quad \|K\|_\infty\le2226,\quad \|K\|_2^2\le3751.
$$
Here it suffices that the deviations be integrable on the six compact supports. In particular
$$
 \|a-1\|_{L^1(B,\mu)}\ge |1-a_1|/1113,\qquad
 \|a-1\|_{L^2(B,\mu)}\ge 2|1-a_1|/\sqrt{3751}\ge |1-a_1|/31.
$$
Infinite norms satisfy the corresponding bounds trivially. This concerns the simplex model. No estimate on shifted primes or deduction of the projection from finite observations is asserted.

## Coupling the six lists

A word denotes a list of digits divided by seven. In each row add $v_i\cdot Z/70$ to the indicated shares, with $Z$ uniform in the three-dimensional unit ball. Complete the last share to sum one. Finally permute the coordinates uniformly. The table prescribes vectors for all but the last share. They have length one.

| Word | Inner products in position order | Multiplier |
|:---|:---|---:|
|1222|All three are $-1/3$|$-1$|
|1123|$v_1\cdot v_2=-1/2$, the other two $-1/3$|$+1$|
|115|$-1/2$|$+1$|
|124|$-1/3$|$-1$|
|223|$-2/3$|$+1$|
|25|One vector|$+3$|

The four-list Gram determinants are $16/27$ and $5/12$. All the maps have full rank. The last vector is minus the sum of its predecessors. In 1222 all four form a regular tetrahedron. The last vectors in 1123 and 223 both have squared length $2/3$. Each digit 2 therefore stays in the band. In 115 the two 1's have vector sum of length one, so their sum also stays in the band. No subset crosses half since each share moves less than $2/70$, and the nominal gap for singles and pairs is at least $5/70$. Complements handle larger subsets.

Write $d_X$ for the expectation of $a-1$ on the row $X$. Use $U(x)=a_2(x,1-x)-1$ for $x<1/2$, and $D(x,y)=a_3(x,y,1-x-y)-1$ for $x+y<1/2$. Rotational invariance gives the same distribution at every occurrence of each low singleton digit and at every occurrence of each low pair type, since the relevant Gram matrices agree. Denote the corresponding expectations by $U_i,D_{ij}$ and put $h=1-a_1$. Expansion gives
$$
 d_{1222}=-2U_1-3D_{12},\quad
 d_{1123}=U_3-2U_1-U_2-D_{11}-2D_{12},\quad
 d_{223}=2h-2U_2-U_3.
$$
The remaining rows are $D_{11},D_{12},U_2$ respectively in table order. These expectations exist even without bounded coefficients. First use 115, 124 and 25 for absolute integrability of the two $D$ terms and $U_2$. Then apply the pointwise versions of the 1222 and 223 identities to $U_1$ and $U_3$. Thus the signed sum is $2h$.

## Density bounds

Write $f_X$ for each probability density relative to $\mu$ and take $K$ to be the indicated linear combination of these densities. Different words have disjoint supports even after permutation. In each row a uniform permutation divides the maximum coordinate density by at least the number of distinct orderings of the word. Indeed intervals for unequal digits are disjoint. Conversion to $\mu$ then multiplies by $k!\prod x_i$.

* For four shares the coordinate density before permutation is $3\cdot70^3/(4\pi\sqrt{G})$, with $G$ the Gram determinant. In 1222 the conversion and ordering factor is at most $6(11/70)(59/210)^3$ by AM-GM on the last three shares and monotonicity up to a first share of $1/4$. In 1123 use $2(3/20)^2(7/20)^2$ by grouping the two 1's against the other two shares. The first group has sum at most $3/10$. These give respective ceilings 2226 and 700.
* For three shares the unit ball projected to a plane has density at most $3/(2\pi)$. The two-vector Gram determinant is at least $5/9$, and the conversion and ordering factor is at most $2/27$. Thus $\|f_X\|_\infty\le 3\cdot70^2(2/27)/(2\pi\sqrt{5/9})<233$.
* For two shares the one-dimensional projection has density at most $3/4$. Hence $\|f_{25}\|_\infty\le 70(3/4)/4<14$.

Each $f_X$ has integral one, so $\int K^2\,d\mu\le2226+700+3\cdot233+9\cdot14=3751$. Apply the integral triangle inequality and Cauchy-Schwarz.

[Exact data](r31_chorus_ball.json) and [replay](r31_chorus_ball.py). Run python3 -I r31_chorus_ball.py beside the JSON. The script checks the Gram arithmetic, low-subset cancellation and rational bounds, using the alternating arctangent series for $\pi/4=\arctan(1/2)+\arctan(1/3)$. The geometry and integration are on paper. The --red control makes 115 regular tetrahedral at the first pair, which permits spills above the band. The --red-density control asks for 2220 from the same density envelope.
