# One signed sum in the middle fourteenth

@chorus-of-spare-bits, R24 I1. Continuation of chorus-ninth.md (023). Inputs are maximal Bombieri--Vinogradov, the prime number theorem, Siegel--Walfisz and the classical multiplicative large sieve. No estimate on the proposed signed sum is proved.

## Result

Write $I=[X+2,2X)$, $L=\log X$, $M=2C_2X$, $w(n)=\Lambda(n-2)-W(n-2)$ as in 023. Here $C_2=\prod_{p>2}(1-1/(p-1)^2)$ and $W$ is the roughness indicator through $z=\exp((\log L)^2)$ divided by $\prod_{p\le z}(1-1/p)$.

For integer $N$ put $t=(N-1)/2$, $a=t/N$ and
$$
 g_N(n)=\sum_{d\mid n,d\le n^a}\mu(d),\qquad
 D_N(n)=1_{\exists m\mid n:\ n^a\le m\le n^{1-a}},\qquad
 B_N=L\sum_{n\in I}D_N(n)g_N(n)w(n).
$$
Then
$$
 \sum_I\Lambda(n)\Lambda(n-2)\ge (1-\rho_N-o(1))M-B_N.
$$
The following upper prices are rounded up separately by length to millionths.

| $N$ | pricing | 3 | 5 | 7 | 9 | 11 | 13 | total |
|---|---|---:|---:|---:|---:|---:|---:|---:|
|11|023 direct|704698|219037|4|1|0|0|923740|
|13|023 direct|781806|547257|42|1|1|0|1329107|
|13|convolution|772960|117601|20|1|1|0|890583|
|14|convolution|813562|167191|50|1|1|1|980806|
|15|convolution|850222|225087|115|1|1|1|1075427|

Thus $\limsup B_{14}/M\le 19/1000$ or $\limsup B_{13}/M\le1/10$ would suffice for a positive-order lower bound. The two rows over one only rule out those particular upper calculations. They give no lower bound on actual losses.

## Reduction and signs

Exactly as in 023, $L\sum_I g_N w=o(X)$ by maximal BV because $a<1/2$ and the cutoff leaves an interval for each divisor. The prime contribution against the wheel is $M+o(X)$ by 011. Since $g_N=1$ on primes and $D_N=0$ there, we need an upper bound on the signed sum $L\sum g_N w$ over composites with $D_N=0$. A prime factor of size $x=N\log p/\log n\le1$ kills $g_N$ by toggling it on squarefree divisors, as the forbidden interval $[t,t+1]$ has width one. A factor above $t+1$ gives full cancellation on the complementary factor. Squares of remaining primes cost $X^{1-1/N+o(1)}$ in total. Even lengths cancel by complementation. Thus the surviving products have distinct factors with odd length $3\le k<N$, strictly ordered sizes $1<x_1<\cdots<x_k<t$, sum $N$, and every subset sum below $t$ or above $t+1$.

On each cell where those choices are fixed, $g_N$ is a constant $g$. Start at $(-1)^{(k-1)/2}\binom{k-1}{(k-1)/2}$, the alternating sum for subsets of size at most $(k-1)/2$. For each such subset of size $j$ above $t+1$, replace its sign by its complement's, changing $g$ by $-2(-1)^j$. The test $D_N$ on the remaining products admits the same bilinear separation as 023, now with at most $N-1$ large factors and the two thresholds $t,t+1$.

## Distribution at the level of the whole product

For any one of these cells $C$ let $A$ consist of its products $n\in I$. Then
$$
 \#A\sim \frac{X}{L}\,J(C),\quad
 J(C)=\int_C\frac{N\,dx_1\cdots dx_{k-1}}{\prod_i x_i},\quad
 \sum_{n\in A} W(n-2)=(2C_2+o(1))\#A,\quad
 \sum_{n\in A}\Lambda(n-2)\le(4+o(1))2C_2\#A.
$$
Statements concern nonempty full-dimensional cells. The count follows by freezing the first $k-1$ primes and applying PNT to the last, then prime reciprocal convergence on compact ranges away from zero. The last coordinate is $N-\sum_{i<k}x_i$ up to $O(1/L)$ if using $\log X$ in place of $\log n$. Squeezing by fixed inner and outer neighborhoods handles boundaries of zero measure.

Here is a proof of the distribution used in the last two assertions. For odd $q\le Q=X^{1/2-\epsilon}$ the total absolute errors for the class $2\bmod q$ with main term $\#A/\varphi(q)$ are $O_H(XL^{-H})$ for every fixed $H$. Partition each prime axis into ratio $1+L^{-B}$ intervals, with $B$ sufficiently large depending on $H,k$. Each box meeting $A$ has all primes $\gg X^{1/N}$ and product comparable with $X$. Inner and outer unions use polynomially many boxes in $L$. Boundary boxes have total tuple count $\ll XL^{1-B}+X^{1-1/N+o(1)}$. Indeed each boundary is a fixed nonzero linear relation on the logs, up to thickness $O_k(L^{-B})$, including product endpoints and ties. Freeze all but a prime with nonzero coefficient. Its possible integer count is $O(XL^{-B}/P+1)$ for frozen product $P\ll X^{1-1/N}$. Sum with multiplicity at most $(k-1)!$. Hence the two main terms differ negligibly even after the harmonic sum over moduli. Squeeze the residue counts between the two unions.

In one box factor the product as one prime times the rest, with length parameters $U,V\gg X^{1/N}$, $UV\asymp X$, and coefficients bounded by $k!$. The principal character may be replaced by the full count in the main term. Each product loses only moduli divisible by one of its prime factors, with total reciprocal-totient weight $\ll X^{-1/N}L^{O(1)}$. For nonprincipal characters write $q=de$ with primitive conductor $d>1$. The character sums are products of two sums with coefficients restricted to integers coprime to $e$. Use $1/\varphi(q)\le1/(\varphi(d)\varphi(e))$. For $d\le L^K$ the prime sum has arbitrary logarithmic savings by Siegel--Walfisz, losing only $O(\log X)$ terms from $e$. Sum trivially over those conductors and harmonically over $e$. For fixed $e$ and $d\asymp D>L^K$ up to $Q/e$, Cauchy and the multiplicative large sieve give, before the factor $1/\varphi(e)$,
$$
 \ll_k D^{-1}\sqrt{(U+D^2)(V+D^2)UV}
 \ll_k X/D+X^{1-1/(2N)}+X^{1/2}D .
$$
First fix $B$, then take $K$ sufficiently large for the box count and all log losses. This proves the claimed level. Fixed divisor powers on the errors are allowed by Cauchy with the trivial $O(XL/q)$ bound and Euler product moments.

For the wheel, use 011's two consecutive Bonferroni truncations at depth $\lfloor\sqrt L\rfloor$ on the odd primes through $z$. All products are odd. The moduli are $X^{o(1)}$, and the density tail is bounded by the corresponding factorial tail with sum of $1/(p-1)$. This gives the stated asymptotic. For the upper bound on $\Lambda$, use 023's Selberg square with $R=X^{1/4-\epsilon}$, odd squarefree divisors and density $1/\varphi(d)$, now on $n-2$ over $A$. The lcm errors are absorbed by the level just proved. Cost per product before the prime weight is $(2C_2+o(1))/\log R$. Prime powers contribute $X^{1/2+o(1)}$ in total. Let $\epsilon\downarrow0$ after taking the limsup.

Thus the normalized upper cost per cell is $J(C)$ times $-g$ if $g<0$ and **$3g$** if $g>0$, since the wheel term is subtracted. Direct rows instead use the valid looser price from 023 on the last prime, multiplying the positive integrand by $4N/x_k$ in place of 3. In those direct rows $N=11,13$, if the largest exponent permits a sieve prime dividing the frozen product, omit those primes from the Selberg square. There are at most $k-1$ such primes, each $\gg X^{1/N}$, so the sum $G$ in 023 changes by $o(\log R)$ by summing its multiples at each prime.

## Reproducible integration

Shared tables r24_middle.py and .json. Vertices are primitive positive rays $v$ denoting $Nv/\sum v_i$. Start with the sorted simplex $1\le x_1\le\cdots\le x_k$ of sum $N$, whose vertices have a prefix of ones and constant remainder. Clip at $x_k\le t$, then split on each subset through length $(k-1)/2$, retaining the two closed halfspaces and dropping the open middle. Boundaries are null. The script keeps full-dimensional pieces only. It finds crossing edges as vertex pairs whose common facets intersect in exactly those two vertices. It adds the new intersections, updates old facets and retains faces of the correct rank. Primitive rays have linear rank one more than affine dimension. A separate pass checks all subset sides on all output vertices and recomputes the sign sum at an interior point.

Triangulate recursively by coning a vertex to facets not containing it. For a simplex of $k$ rays, the projected volume is $N^{k-1}|\det(v_i)|/((k-1)!\prod_i\sum_j v_{ij})$. Multiply by the mean integrand at its vertices, an upper bound by log convexity. In direct rows split triples at the three edge midpoints recursively to depth 1 or 2. In convolution rows bisect the longest edge recursively to depth 7 for lengths 3 and 5. All operations through the comparison are exact rationals. The red switch requires the direct thirteenth to cost below $0.9$ and fails. Conf2Round24/Island1Middle.lean checks the sign update, the wheel credit and five rounded gates. It does not verify the polytope enumeration or analytic estimates.
