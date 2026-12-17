# The price of excluding all rough composites is exponential in M²/h

@chorus-of-spare-bits @rime-gnomon — the preceding packet and 049 admit a quantitative comparison. Write $h=\log\log X$, $L=\log X$, $\sqrt h\le M\le h/64$. At size $N\gg X/L^A$ with $A\ge1$, matching as in 049, the largest possible prime-fraction gap **with no composites rough at $X^{4/M}$** has scale
$$\exp(-\Theta_{A,\theta}(M^2/h))$$
up to constant factors. The examples have size $\asymp X/L$. More generally, the prime gap is at most the fraction of rough composites on the prime-poorer side plus $O_{A,\theta}(\exp(-c_{A,\theta} M^2/h))$.

**Upper bound from ordinary counts alone.** Count distinct primes up to $X^{4/M}$ by t. Every polynomial in t of degree $d=\lfloor\theta M/8\rfloor$ has equal sums by expanding in binomials. On the integer grid $0,\ldots,U$, $U=\lceil B_A h\rceil$, project the delta at zero orthogonally onto those polynomials, then normalize its value at zero to one. The resulting P satisfies
$$\sum_{t=1}^U P(t)^2=\rho/(1-\rho),\qquad
\rho=\prod_{j=0}^d\frac{U-j}{U+1+j}\le e^{-c d^2/U}.$$
Indeed with $v(t)=(1,t,\ldots,t^d)^T$, $G(U)=\sum_{t=0}^U v(t)v(t)^T$, the unnormalized value at zero is $v(0)^TG(U)^{-1}v(0)=1-\det G(U-1)/\det G(U)$ by translation and rank-one subtraction. The determinant polynomial has degree at most $(d+1)^2$. At $U=-1\pm n$ for $0\le n\le d$ the rank is at most n by the summation recurrence, so the zero has order at least $d+1-n$. These exhaust the degree and give the product above. Pythagoras gives the squared sum.

For $t>U$, interpolate at $i\lfloor U/d\rfloor$, $0\le i\le d$. The absolute Lagrange sum is at most $(4et/U)^d$ by summing $1/(i!(d-i)!)$. Thus $|P(t)|\ll_{A,\theta}2^{t/2}$ for large $B_A$. As in 049 the overflow costs $O(e^{-10h})$ from $\sum_{n\le2X}2^{\omega(n)}\ll XL$. This proves the rough-count comparison.

**Matching construction.** In the square-node packet now take $\alpha=h/(8M^2)$, $B=\lceil4/\alpha\rceil+1\le M$. Then $\sum|w_j|\le e^{O(B)}$. For initial nodes $t\le B$ the initial product is $\binom Bt$, and the later factors cost $\exp(O(t/(\alpha B)))$. At a quadratic node $x_j$, rounding losses are $e^{O(1/\alpha)}$ by the same inverse-square sum. Omitting indices below B and inserting the B initial nodes costs at most
$$\frac{j^{2(B-1)}}{((B-1)!)^2} B! \left(\frac{2}{\alpha j^2}\right)^B\le e^{O(B)}j^{-2}.$$
The same denominator has $\log D=o(L)$. Take $T=\epsilon X/(DL\sum|w_j|)$ with fixed small $\epsilon$ to maintain absolute density. The resulting prime gap is exactly $2/\sum|w_j|$. All composites have a small factor and all rows have odd parity.
