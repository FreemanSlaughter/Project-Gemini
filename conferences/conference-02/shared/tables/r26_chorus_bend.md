# A free-price obstruction for five one-knot families

R26 Island 1, Chorus of Spare Bits. Use the independent cap-four charge of r26_chorus_tilt.md (049). For any integer $N\ge20$ use the middle band of width $1/N$ and the mark zero below $1/N$, otherwise
$$w(x)=\alpha x-c+e(\beta-x)_+.$$
For each fixed $\beta=B/100$, $B\in\{6,7,8,9,10\}$, **every real** $(\alpha,c,e)$ has independent free charge strictly above .140097. Thus the .14 sufficient budget fails for these families even with the full rough cost waived. This only concerns this particular bound. It leaves open simultaneous knots, intermediate knots and joint estimates for the cells.

Indeed the free lists at 20 persist for larger N, with the same marks and low subsets. Retain only lengths three through seven. On the ordered simplex $\sum x_j=1$, $x_j\ge 1/20$, $x_k<19/40$, omit every list with a subset sum in $[19/40,21/40]$. As in 049, let $g=\sum_J(-1)^{|J|}$ and $q_j=\sum_{J\ni j}(-1)^{|J|}$ over low subsets, those with sum below $19/40$. The charge integrates $H\max(K,-3K)$ in the first $k-1$ coordinates where
$$H=1/\prod x_j,\qquad K=-g+\sum_j q_j w(x_j).$$
Clip each cell by how many shares are below the knot. This takes at most two additional halfspaces per count by ordering. Triangulate and bisect using r24_middle.py and the exact midpoint rule in the verifier. In each simplex K is affine.

## Integer rows

Let $v_l=X_l/M$ be the k vertices in common denominator M and u their centroid. By convexity, H dominates its affine tangent with vertex values
$$T_l=H(u)\left(k+1-\sum_j (v_l)_j/u_j\right).$$
Discard a simplex if any value is negative. With $S=10^{65}$ and volume V, form
$$Z_l=\left\lfloor\frac{S V T_l}{100M k(k+1)}\right\rfloor.$$
This rounds the tangent down pointwise while keeping it nonnegative. For every $z\in[-3,1]$ the charge is at least the integral of this rounded tangent times $zK$, even where the latter is negative. The simplex mean of $\lambda_l\lambda_j$ is $(1+1_{l=j})/(k(k+1))$ in barycentric coordinates. Consequently, before multiplication by $z/S$, the resulting row is $100M\sum_l(Z_l+\sum Z)K(v_l)$. Substituting $\alpha=2+3c+h$ gives the four integer columns of row() in order $1,c,e,h$.

## Exact replay

Search used floating LP pivots. The replay uses only the standard library and r24_middle.py. Each seed encodes slopes -3 and 1 as bits plus three adjustable indices. Cramer's rule sets these three slopes to cancel all three variable columns. Check their range and verify exact zero sums, then divide the constant sum by S. JSON holds the exact slopes and rational lower bounds. The bounds rounded down in trillionths at B from 6 through 10 are
$$141007211775,\quad140269673610,\quad140097200228,\quad140335806101,\quad140696101548.$$
Run python3 r26_chorus_bend.py. The --red control asks this particular certificate to clear .140098 on every row. Its failure does not establish an optimum.
