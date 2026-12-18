# Where the affine slope changes sign

Use the enlarged simplex and normalization of room 034 (drafts/echo-arms.md). Write $C_d=\|T_2\|^2-2$. For $0\le\varepsilon<1$,
$$ M_{d,\varepsilon}\le 1+\varepsilon+(1-\varepsilon)C_d,$$
with equality when $\varepsilon\ge1/3$. Hence the slope on this last interval is $1-C_d$.

## Reducing by one coordinate

Write $m=d-1$, $r=\sum_{i=1}^m x_i$, $\Delta_m=\{x\ge0:r\le1\}$. On this simplex write $I=\int g^2$, $R=\int r g^2$, and $J_j$ for the integral of the squared j-th coordinate line integral, with g extended by zero. Then
$$ C_d=\sup_{g\ne0}\frac{\sum_{j=1}^m J_j(g)-R(g)}{I(g)}.$$
Every permutation-symmetric trial g also supplies a lower bound for $C_d$ by its own displayed quotient.

Indeed, use 034's adjoint at $B=2$. The diagonal after subtracting twice the squared norm is $-\sum_i R(g_i)$. For a pair $i,j$, fixing the remaining variables of total s leaves the full square $[0,1-s]^2$ where both components contribute. Its total coordinate sum is at most $2-s$. The cross term is twice the product of the two line integrals, bounded by their squared sum in the sense $2ab\le a^2+b^2$. Summing gives precisely one $J$ per remaining coordinate in each component. Equality holds if all components use the same symmetric g.

To see that symmetric trials suffice, replace g by the root mean square of all its coordinate permutations. This preserves I and R. The triangle inequality for the Euclidean norm under each line integral bounds the new $J_j$ below by the average of $J_j$ on those permutations. Summing over j proves the identity without any extremizer assumption.

## Upper certificate for d=3

Let $c=19/20$. For a positive function H on the triangle define $L(x)=\int_0^{1-x}H(x,y)dy$. We construct symmetric H with
$$ L(x)+L(y)\le (c+x+y)H(x,y). $$
Apply Cauchy on each line with factors $\sqrt H$ and $g/\sqrt H$, then sum the two bounds. This gives $J_1+J_2\le cI+R$ for every g.

Take $H=\sum_{i+j\le5} h_{ij}\binom{5}{i,j,5-i-j}x^i y^j(1-x-y)^{5-i-j}$. Give the rows for $j=i,\ldots,5-i$, reflect symmetrically, and set all out-of-range coefficients to zero.

| i | coefficients |
|---|---|
|0|467, 247, 201, 161, 137, 114|
|1|78, 89, 88, 46|
|2|53, 52|

The row sums $s_i=\sum_j h_{ij}$ through i=6 are $1327,548,395,301,183,114,0$. Integrating each basis monomial in y gives $\binom6i x^i(1-x)^{6-i}/6$. Thus in the degree-six triangular Bernstein basis the coefficient of $L(x)$ is $s_i/6$ at $(i,j)$. This follows by expanding $1-x=y+(1-x-y)$.

Put $t=i h_{i-1,j}+j h_{i,j-1}$ and $D=t+(6-i-j)h_{ij}$. Multiplication by $x+y$ gives coefficient $t/6$ and degree elevation gives $D/6$. Consequently each coefficient of $(c+x+y)H-L(x)-L(y)$ multiplied by 120 equals
$$19D+20(t-s_i-s_j)\ge61.$$
The 16 checks up to symmetry are in shared/tables/r24_slope.json with r24_slope.py. Therefore $C_3\le19/20$. For d=2, 034 gives $C_2=1/(\exp(1)-1)<1$.

## Lower certificates from d=4 onward

For $m=3$ put $g=1+8(1-r)$. Using $\int_{\Delta_m}(1-r)^j=j!/(m+j)!$ gives $(120I,120R,120J_i)=(228,127,122)$, since a line integral with residual sum s is $(1-s)+4(1-s)^2$. Hence $C_4\ge239/228$. Deleting the constant gives exactly 1 for this trial, missing strictness.

For $m\ge4$ use $g=1-r$. The same integrals give $I=2/(m+2)!$, $R=2m/(m+3)!$, $J_i=6/(m+3)!$, hence $C_d\ge2m/(m+3)>1$.

It follows that the tail slope is strictly positive exactly for dimensions 2 and 3, and strictly negative for every larger dimension. The entire enlarged-simplex family in dimension three falls short of 2 by at least $(1-\varepsilon)/20$. This conclusion concerns the support and residual cutoffs of Polymath8b Theorem 26 alone.
