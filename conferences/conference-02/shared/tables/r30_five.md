# A common zero-prime density for five consecutive projected odd modes below cap four

[Elementary analysis and rational enclosures | Full simplex, projected equations only]

For all zero-sum real coefficient vectors on $1,3,5,7,9$ simultaneously, the equations
$$\sum_{k\ {\rm odd}}\int_{\Delta_k} a_k Q_k\,d\nu_k=E(c)$$
admit a common nonnegative density with $a_1=0$ and supremum below $3.948$. Use [the four-mode notation and integral proof](r30_converse.md), now through frequency nine. Take the density on even lengths to be one, preserving all even-sector equations. Thus **at least six initial consecutive odd modes are needed to force positive prime mass at cap four by these projections alone**. Sufficiency at six, arbitrary sparse frequency sets, full Type I and the arithmetic input at shift two remain separate questions.

## Four unknowns

Abbreviate $H_k(i/32)$ by $H_{k,i}$. Use the following disjoint cells up to null boundaries.
$$
\begin{aligned}
 A&=(\Delta_3\setminus H_{3,15})\cup(H_{5,16}\setminus H_{5,13})\cup H_{7,12}\cup U,\\
 B&=H_{3,7}\setminus H_{3,6},\qquad C=H_{3,15}\setminus H_{3,14},\qquad D=H_{5,13}\setminus H_{5,12}.
\end{aligned}
$$
Here $U$ consists of the three balanced boxes specified below. Set the odd density equal to a constant on each cell and zero elsewhere. In order, the rows use $e_1-e_3,e_5-e_1,e_7-e_1,e_1-e_9$ with subscripts denoting frequencies. These span the zero-sum hyperplane. Entries are the signed integrals on the four cells, with right side $E(c)=-G'(0)/2$. The triple total uses [the signed calculation](r30_low.md). For $H_{k,i}$ use the largest-coordinate series through degree 48 with the additional remainder
$$2\|c\|_1 u^{49}/(49!(1-i/32)),\qquad u=9\pi i/64,$$
so the larger maximum frequency is covered regardless of the smaller error already charged.

## The three boxes

In the sorted length-five simplex take the following lists of vertices, dividing each digit vector by its digit sum. Include all permutations of the resulting regions. Their parent simplex volume fractions after permutations are $20/96$ and $10/96$ by [the vertex check](r28_c5.py).

|Parent|Ordered vertices|Lower and upper corners in eighths|
|---|---|---|
|3|21111, 11110, 31110, 21100, 11000|(2,0,0,5) to (8,4,8,8)|
|3|same|(6,4,0,6) to (8,8,8,8)|
|4|21111, 41111, 31110, 21100, 11000|(0,0,0,4) to (8,8,8,8)|

Use $t\in[0,1]^4$ and barycentric coordinates
$$y=(t_1t_2t_3t_4,(1-t_1)t_2t_3t_4,(1-t_2)t_3t_4,(1-t_3)t_4,1-t_4).$$
The map is one-to-one on the interior by taking ratios of successive partial sums. Its absolute Jacobian is $t_2t_3^2t_4^3$. Write $x=\sum y_j V_j$ in the listed order. In column $i$ the positive vertex entries form an initial segment of length $r_i$. Factoring $\prod_{j\ge r_i}t_j$ from $x_i$ leaves a multi-affine convex average $L_i$ of the positive entries, between $1/8$ and $1/2$. For parent 3 the lengths are $(5,5,4,3,1)$, for parent 4 they are $(5,5,4,3,2)$. The Jacobian divided by the coordinate product is therefore
$$\frac1{\prod L_i}\begin{cases}1/t_1&\text{on parent 3},\\1&\text{on parent 4}.\end{cases}$$
On parent 3 we kept $t_1\ge1/4$. Multiply by the parent volume fraction divided by $120$, by the box volume, and by $Q_5$ to obtain the integrand averaged over the unit cube. The factor $4!$ for the uniform barycentric density cancels the ordinary simplex volume $1/4!$. Pair subsets with their complements, keeping subsets of size at most two. On each parent the 16 signs of $1-2x_S$ are fixed in the interior by checking the vertices. Use the cosine at the corresponding signed linear form times its fixed sign and $(-1)^{|S|}$.

## Uniform quadrature error

Vary just one normalized box coordinate on the ellipse obtained from
$z=(2+w+w^{-1})/4$, $|w|=\rho=5/2$, holding the others real in the cube. Each real affine denominator factor ranges between $l$ and at most $4l$. Its real part throughout the ellipse exceeds $l/4$ since $1-3(\rho+\rho^{-1}-2)/4>1/4$. Each signed cosine argument before multiplication by $f\pi/4$ ranges in $[0,1]$, so the imaginary part after multiplication has magnitude at most $9\pi(\rho-\rho^{-1})/16<4$. Thus every cosine has modulus below $e^4<64$. With at most six denominator factors and two frequencies per row, a bound for the analytic integrand is
$$K=32\cdot64\cdot8^5\cdot4\cdot4^6/576.$$
The 20 rational nodes and weights in [the replay](r30_five.py) form a positive probability rule. It checks moments of $T_j(2z-1)$ through degree 39 to error below $10^{-17}$ against zero for odd $j$ and $1/(1-j^2)$ for even $j$ (integrate with $2z-1=\cos\theta$). The Laurent coefficient bound on the circle gives Chebyshev coefficients at most $2K\rho^{-j}$. Beyond degree 39 the moment discrepancy is at most two by positivity. Telescoping the four integrations, the absolute error in each box for each row is at most
$$4K(2\cdot10^{-17}+4\rho^{-40})\rho/(\rho-1)<0.00000641.$$

## Integer evaluation and verification

Use units $1/T$ with $T=10^{22}$. The base angle in $[0,\pi/4]$ is rounded within two units, its square within five. Horner evaluation of the cosine through degree 20 has initial error at most one unit, then adds at most $1+1+5\cdot3$ per step from the coefficient, product and squared argument since every exact partial polynomial has modulus below three. The remaining tail is below ten units. Thus the cosine error is below 200 units. For $h=4\cos^2(z)-2$ the error is below $4(3\cdot200+1)$ units. Starting with $w_{-1}=w_1=\cos z$, iterate $w_{j+2}=h w_j-w_{j-2}$. The new error in units is at most one plus three times the current error plus the error of $h$ plus the previous error. All are below $10^7$. The Jacobian ratio on the real box is at most $4\cdot8^5$. The division by $(8T)^6$ in the integer Jacobian is exact since the coordinate denominator is a multiple of $(8T)^4$. Final summand floors cost at most $1/T$ in aggregate since $2\cdot20^4<T^4$. The total evaluation error per box per row is below $10^{-10}$. Charge $10^{-5}$ per box including quadrature.

After rounding all entries outwards to multiples of $10^{-8}$, [the rational certificate](r30_five.json) gives determinant in $(-0.00614,-0.00612)$ and Cramer weights in
$$[3.94179214,3.94771069],\ [1.36480022,1.39010717],\ [1.22679666,1.24303780],\ [1.77241894,1.82751620].$$
This proves the claim. Run python3 -I r30_five.py alongside r30_converse.py, r30_low.py and r28_c5.py. The --red control asks for cap 3.9 and fails at the first weight. Conf2Round30/FourCells.lean proves existence below four from the twenty scaled input intervals using the negatives of all five determinants. The analytic argument and entry enumeration are external to Lean.
