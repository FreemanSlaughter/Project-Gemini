# Two sizes force an independent tiny factor back to one

[Elementary | Nonnegative half-projection, independent insertion at small sizes]

Normalize total to one. Let F be symmetric measurable on low lists (sum strictly below half), bounded by one in absolute value and $F(\varnothing)=1$. Define by occurrence
$$c(S)=\sum_{U\subseteq S}(-1)^{|S|-|U|}F(U),\qquad
a(L)=1+(-1)^{|L|}\sum_{s(S)<1/2,\ S\subseteq L} c(S).$$
Suppose $a\ge0$ almost everywhere on every full simplex, with respect to its natural Lebesgue measure. For some $\rho>0$ suppose that on low lists made entirely of parts $x<\rho$,
$$F(T)=\prod_{x\in T}z(x),\qquad -1\le z\le1.$$
Then **the essential upper limit of z at zero is one**. If in addition $F(T,x)=z(x)F(T)$ whenever $x<\rho$ and $(T,x)$ is low, **$a\le2$ almost everywhere**. All factorization assertions may hold almost everywhere. This excludes the positive excess needed on the C126 free cells in this model. No claim is made for a signed projection with a separate balanced correction.

## Two strict half masks

Suppose instead $\delta\le b(x)=1-z(x)\le2$ almost everywhere for $x<\rho$, shrinking $\rho$ if necessary, with $0<\delta\le1/4$. Then on these pure lists $c(S)=\prod_{x\in S}(-b(x))$. Fix an even $k\ge4$ with $1/(2k)<\rho$ and put $N=4m+1$, $M=2m$. Work in integer units divided by N. We use an arbitrarily large m and two shapes with all nominal parts inside the factor range. Every subset sum is at distance at least $1/(2N)$ from half.

In the following calculations assign the unit parts a common b in $[\delta,2]$, with the other factors arbitrary in that interval. For an a.e. test take b in the essential range on a sufficiently narrow interval around $1/N$. For either shape we can choose all designated units independently from a positive-measure set there with factors arbitrarily close to b. Leave one other part to absorb the total error, varying any remaining nonunit parts in narrow intervals. Choose the initial interval narrow enough for both shapes and all finitely many possible integer parameters below. All masks persist and every proper sublist has an absolutely continuous marginal. Strict negativity uniform in the other factors thus contradicts nonnegativity on a set of positive measure. No continuity or evaluation on a diagonal is needed.

Write $P_h(n)=\sum_{i=0}^h\binom ni(-b)^i$, $T_i=\binom ni b^i$.

**First shape.** For $b\ge1/2$, use $2M$ units and a final compensating unit with factor v. The low sum is $P_M(2M)-vP_{M-1}(2M)$. It must be at most one since the list is odd. For $1/2\le b\le1$, the decreasing alternating tail gives $P_{M-1}\le(1-b)^{2M}\le1$ and
$$P_M\ge T_{M+1}-T_{M+2}\ge\binom{2M}{M+1}2^{-M-1}/(M+2).$$
This grows without bound by comparison with the largest binomial coefficient, at least $4^M/(2M+1)$. For $b\ge1$ the terms increase strictly through M, so pairing gives $P_M>1$ and $P_{M-1}<0$.

**Second shape.** For $\delta\le b\le1/2$ choose d least congruent to M modulo k with $d\ge3b(M+1)/2$. Put
$$\ell=(M-d)/k,\qquad n=M+1+d.$$
Use n units and k larger parts of length $\ell/N$. Here d is even, n odd, $n+k\ell=N$, and both d and $\ell$ grow at least linearly in M for fixed k and $\delta$. Write $e_j$ for the elementary symmetric sums of the k larger factors. The low sum
$$S=\sum_{j=0}^k(-1)^j e_j P_{M-j\ell}(n)$$
again must be at most one. The truncated series for all k larger parts ends at d. Every other one ends at least $\ell$ positions later. After d the ratio $T_{i+1}/T_i$ is at most $b(M+1)/(d+1)\le2/3$. Consequently
$$P_d(n)-(1-b)^n\ge T_{d+1}/3,\qquad
|P_h(n)-(1-b)^n|\le(2/3)^\ell T_{d+1}\quad(h\ge d+\ell).$$
As $e_k\ge\delta^k$ and $\sum e_j\le3^k$, we obtain
$$S\ge-3^k+\left(\delta^k/3-3^k(2/3)^\ell\right)T_{d+1}.$$
The factor in parentheses is eventually positive and bounded away from zero. By the arithmetic-geometric mean bound on $(d+1)!$,
$$T_{d+1}\ge\left(\frac{2b(M+1)}{d+2}\right)^{d+1}
>\left(\frac{4(d-k)}{3(d+2)}\right)^{d+1}\ge(5/4)^{d+1}$$
for sufficiently large m. Thus $S>1$. This proves the essential upper limit assertion.

## One small insertion

Under the additional insertion identity take a smooth nonnegative test compactly supported in any open macro chamber without half ties. Shorten the first coordinate by x and append x. For small x the low subsets occur in pairs, with and without x. Their combined coefficient for each low S is $z(x)c(S)$ evaluated at the shortened macro positions. For almost every x this holds almost everywhere in the macro variables, by change of variables and Fubini. As x tends to zero along a sequence of good x with $z(x)\to1$, the shortened coefficients tend to the original ones in test mean. Indeed every low S is proper. If it contains the shortened coordinate, transfer x to a coordinate outside S and translate the smooth test, at cost tending to zero since $|c(S)|\le2^{|S|}$. Otherwise nothing moves. The full parity changes sign, so nonnegativity on the longer lists gives $2-a\ge0$ in test mean, hence a.e. The fixed singleton has density zero.

## Exact finite test

Take $\delta=1/4,\ \rho=2/25,\ k=4,\ N=2049$. The 97 possible d are $388,392,\ldots,772$. Here $\ell\ge63$, $\ell/N<2/25$, the coefficient of $T_{d+1}$ exceeds $1/1024$, and the first shape's lower bound exceeds 3. Thus the upper restriction $z\le3/4$ throughout this size range already fails at a finite list. This calculation uses no grid LP.

For $z=3/4$ the equal list alone has strictly positive density. In fact for any $N=4m+1\ge5$ its low sum is at most $(3/4)^N+2^N/4^{2m+1}<1$ by the first omitted term. At 2049 the mixed list of 1,413 units and four parts of 159 units gives negative density. Replay python3 -B r27_twoscale.py. The --red control demands that the equal list exclude this factor. The --red-scale control demands nonnegativity of the mixed list. Both fail.
