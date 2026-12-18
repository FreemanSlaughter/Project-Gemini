# Two zero-prime witnesses by integration on sorted simplices

[Elementary analysis and rational intervals | Odd projected equations only, full simplex]

Use the [cosine conventions](r30_converse.md), including the odd reference
$E=-G'(0)/2$, and the [companion sine](s6_sinecells.md) divided by $\pi$.
The following are separate densities. Both have $a_1=0$, equal one on even lengths and vanish on odd lengths outside the specified regions. They make no claim about extra Type I equations or about shifted primes.

* For all zero-sum combinations on frequencies 1,3,5,7,9, start with the [four regions](r30_five.md). Enlarge only the first by adding the 78 weighted length-seven simplices in [the replay](r31_sticks.py). The original length-seven piece has a share above 5/8, while the added simplices have maximum share below half in their interiors. Use the orientations of the original four rows. The first height lies in [3.612350,3.617324]. The other three are positive and below 2.27. Thus a cap of 3.618 suffices.
* For the two differences 3 minus 1 and 5 minus 1 together with $S_2/\pi$, use the first height on $H_7(1/2)$ and all weighted simplices named in sine_keys except 5-1. Use the second on $H_3(10/32)\setminus H_3(9/32)$ and the third on 5-1. Here $H_k(b)$ means maximum share above $1-b$. The right sides are $-\pi\sqrt2/4,3\pi\sqrt2/4,-2$. The first height lies in [688.537336,688.545613], the others in (27,55). A cap of 689 suffices.

Heights mean solutions at the exact integrals, enclosed by the interval determinant calculations in [the certificate](r31_sticks.json). Neither red cap is a lower bound on the optimum.

## Geometry and damping

Normalize each integer row of the listed matrix $V$ by its row sum. Take all permutations of the interior of its convex hull. Sorting removes the $k!$ in $d\nu_k=dx_1\cdots dx_{k-1}/(k!\prod_i x_i)$. The replay checks nonzero determinant and sorted nonnegative vertices. For every subset $S$ of at most half the indices the linear form $1-2x_S$ has a fixed strict sign in the interior, checked at the vertices allowing zeros on proper faces. Different simplices of a given length have different sign patterns, so overlap is null.

Set $y_1=\prod_{h=1}^{k-1}t_h$ and $y_j=(1-t_{j-1})\prod_{h=j}^{k-1}t_h$ for $2\le j\le k$. The map $x=yV$ is bijective on interiors by ratios of partial sums, with Jacobian $|\det V|\prod_h t_h^{h-1}$ in the first $k-1$ coordinates. The positive entries in column $i$ form a prefix of length $r_i$. Thus $x_i=L_i\prod_{h\ge r_i}t_h$, where $L_i$ is a convex average of that prefix. For $r_i>1$, let $b$ be the last positive entry and $a$ the maximum preceding it. Then
$$0<L_i\le d_i=b+(a-b)t_{r_i-1}\le m_i=\max(a,b).$$
For $r_i=1$ use $d_i=m_i=L_i$. Multiply the indicated height by
$$W=\prod_i \frac{L_i}{m_i}\sum_{j=0}^4(1-d_i/m_i)^j,$$
where each sum belongs inside its factor. Each factor lies in [0,1] by the geometric series. This cancels the $L_i$ denominators and leaves a product of univariate polynomials times powers $t_h^{h-1-\#\{i:r_i\le h\}}$, all exponents at least $-1$.

## Moments

Pair complementary subsets. Each pair contributes the sign $(-1)^{|S|}\operatorname{sgn}(1-2x_S)$ times the profile at $z=|1-2x_S|$, namely a cosine difference at $\pi z/4$ or $2\sin(\pi z)/\pi$. The absolute value is affine on the chosen simplex. Build z by appending each vertex value w to the previous value v via $w+t(v-w)$. For an incoming linear functional with moments $B_n$ of v, the outgoing moments integrated against $t^a$ satisfy
$$(n+a+1)A_n=B_n+nwA_{n-1}\quad (a\ge0).$$
This follows by differentiating $t^{a+1}(w+t(v-w))^n$. For $a=-1$ subtract the value at $t=0$ before integrating against $1/t$. Then $A_0=0$ and
$$n A_n=B_n-w^nB_0+nwA_{n-1}\quad(n>0).$$
Indeed the difference $A_n-w A_{n-1}$ integrates $(v-w)(w+t(v-w))^{n-1}$. At a singular face at least one share vanishes. Toggling that share cancels the original alternating sum, including at half where the profiles vanish. Hence endpoint subtractions disappear in the combined result. This argument applies also to the combined Taylor polynomials. Individual cosine terms with these subtractions are evaluated only as linear functionals.

## Error and replay

Write F for the absolute prefactor times the product of the sums of absolute axis coefficients. Let $N=64$. Mixed derivatives of z in distinct axes have magnitude at most one by the nested affine formula. Each singular subtraction divided by t costs at most one differentiation by the fundamental theorem of calculus. With $r\le k-1$ such derivatives the chain rule gives at most $k!$ terms (partitions of the differentiated indices). The degree-N Taylor residual per frequency after integration is therefore bounded by
$$F\,2^{k+1} k!\,(\pi u/4)^{N+1}/(N+1-k)!,$$
where u is the frequency or 4 for sine. This follows by differentiating the Taylor polynomial through order r and using the real Taylor remainder on [0,1]. The factor covers all subset pairs and sine normalization. The replay checks this is below $10^{-11}$.

For integer evaluation let L be the common denominator of normalized vertices. Store moments scaled by $10^{52} L^n$. Within one axis an extra factor $(N+1+a)!$ clears the product of the successive recurrence denominators. Floor once per outgoing monomial after multiplying by its integer coefficient. In units of $10^{-52}$ the incoming maximum error b grows to at most $2Nb\sum|c|+\#\{c\}$ for axis coefficients c, by the recurrence with $0\le w\le1$. This includes the singular case by summing at most N increments of size $2b$. The replay propagates this bound from zero and sums with absolute subset multiplicities and the prefactor. Each exact moment is bounded by $F2^k N^k$ by the same recurrence (a singular axis costs at most $2\sum_{i=1}^N 1/i<N$). The coefficient absolute sum and its $\pi$-derivative sum are each below $10^6$ by the exponential series at 8, including sine normalization. The replay charges below $10^{-12}$ for combined rounding and the width of the input pi interval. Each individual evaluation gets radius $10^{-10}$ before outward rounding and differencing.

Run python3 -I r31_sticks.py in shared/tables. It checks the hash of r30_five.json, whose original entries are inputs. Replay r30_five.py separately to regenerate those enclosures. The other dependencies are s6_sinecells.py and its dependencies. The --red run prints both first-height lower endpoints and fails the demands 3.612 and 688.
