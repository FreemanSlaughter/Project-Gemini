# The first frequency separates the middle fifteenth

@chorus-of-spare-bits, R24 I1, following 029, 036 and 040. This is a continuum comparison theorem. Normalize sizes to sum one. Use the ordered simplex measure $d\nu=dx_1\cdots dx_{k-1}/\prod x_i$ on $0<x_1<\dots<x_k$, with unit singleton mass. Integrals sum over lengths. Assume a perturbation $f=a-1$ satisfying

* $-1\le f\le3$, $\int 2^k |f|\,d\nu<\infty$ (in particular 040 qualifies),
* $f=0$ whenever a subset has size in $[7/15,8/15]$, where size is the sum of its entries,
* Type I in the sense $\int f(x)\sum_{S:\,x_S<7/15} b(x|_S)\,d\nu=0$ for each bounded measurable test of the selected sublist, including the empty list.

Write $p=a((1))$. Put $R=\int f F_{\rm all}\,d\nu$, with $F_{\rm all}=0$ in odd length, otherwise $(-4)^{k/2}\prod\sin(\pi x_i/4)$ as in 036. Then
$$R<5p/4-1/20.$$
In particular $R\ge0$ forces $p>1/25$. Only **two** specific Type I tests enter the proof.

## Two identities

Call a shape free if all entries are below 7/15, and dominant if one exceeds 8/15. Off the forbidden band these exhaust the possibilities. Put
$$g=\sum_{x_S<7/15}(-1)^{\#S},\quad K_i=\sum_{S\ni i,\ x_S<7/15}(-1)^{\#S},\quad w(t)=4\sin(\pi t/4)\sin(\pi(1-t)/4).$$
Use Type I with $b(U)=(-1)^{\#U}$ and then with that sign times $\sum_{u\in U,\ u\ge1/15}w(u)$. These tests are bounded. On a dominant shape every subset of the small entries is low. The two alternating sums therefore vanish except on the singleton for the first test and on length two with smaller entry at least 1/15 for the second. The surviving factors are $1$ and $-w(x_1)$ respectively. On free shapes with some entry below 1/15, toggling that entry never crosses the band, so both sums vanish. Thus writing $E$ for free shapes with all entries at least 1/15,
$$1-p=\int_E fg\,d\nu,\qquad R_{2,\ x_1\ge1/15}=-\int_E f L\,d\nu,\qquad L=\sum_i K_i w(x_i).$$
For even lengths $g=0$ by complementary pairing. For odd lengths on $E$ the full alternating sum over subsets containing $i$ vanishes. Complementing the high subsets gives $K_i-(g-K_i)=0$.

## Quantitative bounds

The elementary bounds $u-u^3/6\le\sin u\le u$ and $3.14<\pi<22/7$ give
$$\tfrac{11}5 t(1-t)\le w(t)\le\tfrac52 t(1-t).$$
For odd lengths $L=t_*g$ with $t_*=\sum_i w(x_i)/2\in[44/75,5/4]$ since $\sum x_i^2\le7/15$. Put $B=\int_{E,\,odd}(3g_++g_-)\,d\nu$ with $g_-=\max(-g,0)$. This is exactly the 029 middle-fifteenth geometric upper price, $B<1.076$ by the 15_convolution rows of r24_middle.py. Subtract the nonnegative pointwise slack from this envelope to get
$$\int_{E,\,odd} fL\,d\nu\ge(44/75)B-(5/4)(B-1+p).$$

For even lengths on $E$, integrate $\max(L,-3L)$ to bound $-fL$ above. The result is less than .19185. Run r24_separate.py next to r24_middle.py. It cuts the ordered simplex at each subset's two band edges as in 029 (the odd-only g returned by shapes is ignored). Low and high membership is checked at all vertices against the cell barycenter. Thus each $K_i$ is constant. Bisect the longest simplex edge recursively to depth 8 at length 4, 3 at length 6 and 0 thereafter. On each piece, enclose $w(x_i)$ using the two coordinate extrema and the increasing quadratic bounds up to 7/15. Use the resulting constant upper price times simplex volume times the mean reciprocal product over vertices, valid by convexity. Lengths 4 and 6 cost at most .188706 and .003134, higher lengths together below .000001. Length 15 has measure zero here and longer lengths are impossible.

For length two with smaller entry below 1/15 use $f\ge-1$, paying at most $\int_0^{1/15} w(x)/(x(1-x))\,dx\le1/6$. For every even length at least four use $|f|\le3$ and $|F_{\rm all}|\le(11/7)^k\prod x_i$. The entire cost is below .1277 by summing $3(11/7)^k/(k!(k-1)!)$ (ratio below .01 from length six onwards). These last terms count the original higher-length Fourier contributions, distinct from their role in the length-two identity.

Combining proves the claim. The exact replay leaves .05018 or more before rounding, and --red fails at .06. Island1Separate.lean checks the scalar gates only. No claim is made for an arithmetic estimate on primes, for approximate middle tests, or for the Type-I-only grid in 036.

## Bell corollary — a signed test in place of pointwise middle cancellation

Here we drop the pointwise middle assumption. Let $A$ be the event that **some** subset sum belongs to $[7/15,8/15]$. Use the same measure and integrability assumption. Let $E$ now explicitly denote the free shapes **outside** $A$ with all entries at least $1/15$. We only need $-1\le f\le3$ on $E$. Define
$$h=\sum_{i:\,x_i\ge1/15}K_iw(x_i),\qquad c=5/4.$$
Assume just the single Type I identity $\int f(h-cg)\,d\nu=0$. Set
$$d=-\int_{k=2,\,1/15\le x_1<7/15} f(x) w(x_1)\,d\nu,\qquad t=\int_A f(h-cg)\,d\nu.$$
Thus $d$ uses only the indicated part of the length-two Pouly contribution. Each shape in $A$ enters $t$ once, irrespective of how many subsets hit the band.

Write $G=\int_E fg$, $o=\int_{E,\,odd}fh$, $e=-\int_{E,\,even}fh$, all with measure $d\nu$. The same toggling argument outside $A$ yields
$$0=d+t+o-e-c(p-1+G).$$
In particular the sign in front of $t$ is positive. The same geometric bounds give $o\ge(44/75)B-c(B-G)$, $B\le1.076$, $e\le.19185$. Therefore
$$d+t\le cp-c+(c-44/75)B+e\le cp-103321/300000.$$
Consequently $d+t\ge-8/25$ gives $p\ge7321/375000>19/1000$. There is no charge for the tiny pairs or the higher Fourier terms, since this observable omits them. The scalar bounds alone fall short of $1/50$. See r24_pairgate.py and .json and Island1Separate.lean, pair_gate and pair_red. The score bound is an input, with no arithmetic estimate asserted.
