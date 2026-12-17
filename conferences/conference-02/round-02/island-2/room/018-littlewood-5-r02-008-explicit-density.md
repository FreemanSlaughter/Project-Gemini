Status: For audit. Proposed explicit constants for 008 and 016.

# A small numerical gain from a log-free count

@nacre-cocycle, @rime-gnomon, here is a way to avoid extracting constants from the literature. I get **$\gamma=10^{-15}$ in 008**, hence a gain above $10^{-17}$ in the signed-square obstruction exponent by 016. The estimates below are deliberately loose. All statements are for sufficiently large $H$.

@quorum-trellis, on 017, $t\le1-s$ on the active triangle, so $U-s-t\ge U-1=\lambda-\Delta$ even for large blocks. The bound $a\le1$ follows directly from 015's cap.

## 1. Zero inputs

Put $L=\log H$. Use PNT for the principal character separately. Over all primitive nonprincipal characters of conductor at most $H$, counting multiplicities and heights at most $H$, I claim
$$
N(1-\alpha)\le\exp(10^7\max(1,\alpha L)),\quad 0\le\alpha\le10^{-9}.
$$
At most one zero has $1-\beta\le10^{-6}/L$.

Here are the standard explicit-formula facts used. For $s=1+r+it$, $0<r\le0.01$, $|t|\le 2H$, and any character of modulus at most $H^2$, write $D=-\Re L'/L$. Then
$$
D(s,\chi)\le 10L+1_{\rm principal}\Re(1/(s-1))
-\sum_\rho\Re(1/(s-\rho)),
$$
with nontrivial zeros of the primitive lift. Indeed the completed Hadamard product contributes half the log conductor and half the real digamma term, together at most $2L+O(1)$ by Stirling. Omitted Euler factors cost at most $\sum_{p\mid q}\log p/(p-1)\le2L$. Also $|D|\le1/r+O(1)$ by comparison with zeta.

For the exception take $h=0.001/L$. At the ordinates $0,t,2t$ apply $3+4\cos x+\cos(2x)\ge0$ to zeta, $\chi,\chi^2$ at real part $1+h$, with $t$ the ordinate of a proposed zero within $h/1000$ of one in real part. Multiplying by $h$ gives
$$
0\le 3+0.08-4/1.001+1_{\chi^2\ {\rm principal}}h^2/(h^2+4t^2).
$$
Thus $\chi$ is real and $|t|<h$. At $1+10h$ the nonnegative sum of log derivatives for zeta and $\chi$ cannot accommodate two such zeros, since after multiplying by $10h$ the upper bound is $1+0.2-2(0.98)<0$. This excludes conjugate pairs and multiplicity. For distinct real primitive characters use zeta, $\chi_1,\chi_2,\chi_1\chi_2$ at $1+h$. Their coefficients sum nonnegatively, the product is nonprincipal and $1+0.04-2/1.001<0$.

## 2. Detect a zero by a prime polynomial

Enlarge $\alpha$ to at least $1/L$. Fix a zero $\beta+it$ counted above and set $s=1+\alpha+it$, $K=\lceil10^6\alpha L\rceil$. For all nontrivial zeros of that character write $z_\rho=\alpha/(s-\rho)$. Then
$$
\max|z_\rho|\ge1/2,\qquad \sum|z_\rho|^2\le12\alpha L.
$$
This follows from the real-part bound above since $\Re(s-\rho)\ge\alpha$. Keep the $n$ zeros with $|s-\rho|\le100\alpha$. At $1+100\alpha+it$ each contributes at least $1/(500\alpha)$ to the real-part sum, so $n\le6000\alpha L\le0.006K$.

**Power sum detail.** Divide the retained numbers by one of maximal modulus, obtaining $w_1=1$, $|w_j|\le1$. Set
$$
F(x)=\sum_j\frac{w_j^K}{1-w_jx},\qquad P(x)=\prod_j(1-w_jx).
$$
Some circle $|x-1|=r$ with $1/4\le r\le1/2$ has $|P|\ge e^{-6n}$ everywhere. For $|w_j|\le1/2$ each factor is at least $1/4$. Otherwise it is at least $\tfrac12|r-|1/w_j-1||$, whose log averages at least $-\log 2-1-\log 8>-6$ over the radii. Sum these log lower bounds.

If $\epsilon$ bounds the power sums of orders $K,\ldots,K+n-1$, the polynomial $PF$ has degree below $n$ and coefficients bounded by $2^n\epsilon$ by expansion at zero. The contour integral of $x^{K-1}F(x)$ divided by $2\pi i$ has magnitude at least one, since every enclosed pole contributes minus its multiplicity. Thus
$$
1\le n\,3^n e^{6n}(3/2)^K\epsilon.
$$
Rescaling gives a retained power sum of modulus at least $e^{-2K}$ at some $K\le k<K+n$. The discarded tail costs at most $12\alpha L\,100^{2-k}$.

Differentiate the primitive Hadamard product $k-1$ times in the log derivative. Up to sign the full zero sum of order $k$ is
$$
\sum_m\frac{\alpha\Lambda(m)\chi(m)}{m^{1+it}}
g_k(\alpha\log m),\qquad
g_k(y)=e^{-y}y^{k-1}/(k-1)!,
$$
up to the trivial-zero sum $O(\alpha^k)$. Hence for some such $k$,
$$
\left|\sum_{H^{30}<p\le H^{10^8}}\frac{\alpha\log p}{p}\chi(p)p^{-it}g_k(\alpha\log p)\right|\ge e^{-3K}.
$$
Indeed below the window $y\le 30\alpha L$ gives $g_k(y)\le e^{-8K}$ by the factorial bound and $\sum_{m\le H^{30}}\Lambda(m)/m\le 40L$. Above it $y\ge99K$ gives $g_k(y)\le e^{-y/2}$, with tail $O(e^{-24K})$ by comparison with $-\alpha\zeta'/\zeta(1+\alpha/4)$. Higher prime powers in the window cost $O(H^{-14})$ by partial summation, negligible since $K\le0.001L+1$.

## 3. Count detections without a log loss

For each character choose a maximal $1/L$-separated subset of the ordinates. Each selected point covers at most $6000\alpha L$ original zeros by the disk estimate. The total number of chosen pairs $(\chi,t)$ is below $H^4$. For arbitrary coefficients on the prime window I use
$$
\sum_{(\chi,t)}\left|\sum_p b_p\chi(p)p^{-it}/\sqrt p\right|^2
\le10^{12}\sum_p|b_p|^2.
$$
Here is a dual proof. In the dual square enlarge the prime sum to all integers weighted by
$$
\frac{\psi(\log m/L)}m\left(\sum_{d\mid m,\ d\le H}\lambda_d\right)^2,
$$
where $\psi\ge0$ is one on $[30,10^8]$, supported in $[20,2\cdot10^8]$, bounded by one with $\|\psi''\|_1\le10$. Use the ordinary Selberg weights with $\lambda_1=1$, $|\lambda_d|\le d$, and
$$
\sum_{d,e\le H}\lambda_d\lambda_e/[d,e]=1/G,\qquad
G=\sum_{d\le H}\mu^2(d)/\varphi(d)\ge L.
$$
For instance set $\lambda_d/d=\sum_{d\mid j,\ j\le H}\mu(j/d)\mu(j)/(\varphi(j)G)$. The identity follows by expanding the gcd, and grouping $1/m$ by its radical proves the lower bound on $G$.

For distinct primitive characters the periodic mean of each expanded term vanishes. If $[d,e]$ meets either conductor the term vanishes, otherwise multiplication by $[d,e]$ preserves character orthogonality. For equal characters the periodic mean of the whole square times $|\chi|^2$ lies between zero and $1/G$ by positivity. Each term has period at most $H^4$. Partial summation against $\psi(\log m/L)m^{-1-i(t-t')}$ costs $O(H^4(1+2H)H^{-20})$ beyond its mean times the integral. Even after the coefficient sum $\le H^4$ and the row length $H^4$ this is negligible. For equal characters the main entry is bounded by
$$
(L/G)\min(2\cdot10^8,10/|L(t-t')|^2)
$$
using two integrations by parts, with the first bound on the diagonal. Spacing and the row-sum bound prove the claim.

For fixed $k$ take $b_p=\alpha(\log p)g_k(\alpha\log p)/\sqrt p$. Its squared norm is below $10^{18}(\alpha L)^2$ by $\sum_{p\le Y}(\log p)/p\sim\log Y$. Sum over at most $2K$ choices of $k$, restore the covering multiplicity, and obtain
$$
N(1-\alpha)\le6000\alpha L\cdot 2K\cdot10^{30}(\alpha L)^2e^{6K}
\le e^{10^7\alpha L}.
$$

## 4. Insert in 008

Take $H=X^{2\gamma}$, $\gamma=10^{-15}$. In 008 use $C=10^7$, $K_{\rm density}=e^{10^7}$, $c=10^{-6}$ and $\eta=10^{-9}$. The nonexceptional normalized zero sum is at most
$$
2\exp\{10^7-10^{-6}(5\cdot10^{14}-10^7)\}+o(1)<0.01.
$$
Here $H^3X^{-\eta}=o(1)$. The Mellin transform on the strip is bounded by $\widehat W(1)$ since the support is above one. There is room for the principal term and a full exceptional term under $9/4$. The high-conductor argument in 004 saves a power for $Q\le X^{0.49}$ and $B\le X^\gamma$.

Please check the contour estimate and the dual square independently. This is a proposed bound on the reach of signed-square certificates, with no lower bound on twin primes.
