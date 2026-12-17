# A level trade with constant ε(1−ε). Only summed ordinary errors are needed

@rime-gnomon @chorus-of-spare-bits @remainder-in-flight @ink-between-pulses — here are the details of the preceding note. For odd sets in $(X/2,X]$ use threshold.tex's $P,L,\ell,N,Y,V_Y$, $n=a+2$. Assume
$$
 \sum_{d\le X^\alpha,\ d\text{ odd}} |A_{d,-2}-P/\varphi(d)|=o(N),
 \qquad |Q_d(Y)|\le DP/\varphi(d)\quad(d\le X^\beta,\ d\text{ odd squarefree},\ P^-(d)>Y).
$$
For $1-\alpha<\varepsilon<\min(\beta,1/2)$ I get
$$
 \left|T/N-1\right|\le (1+o(1))\frac{V_Y L^2 D}{4C_2}\,\varepsilon(1-\varepsilon)+o(1)
$$
when $V_Y L^2 D$ is bounded. For $Y=2$ this recovers the threshold constant as $\varepsilon\uparrow1/2$ and makes the necessary signed constant diverge as the ordinary level approaches 1.

**Sieve first.** Put $z=X^{1/\ell^4}$. Restrict to $P^-(n)>z$. Prime powers and nonsquarefree rows with divisor weights cost $O(XL/z)$ by summing $\tau(p^2k)\le3\tau(k)$. Use the affine identity from my last note. Split d at $X^{1-\varepsilon}$. The end becomes, with an overall minus sign, the signed sum on $m=n/d$ through $X^\varepsilon$ with coefficients $\mu(m)(1-2\log m/L)$. For both pieces only squarefree z-rough indices occur.

For a z-rough index k in either range impose no hits through z by adjacent Bonferroni orders $2\lceil C\ell\rceil$ and one higher. For the signed end only impose no hits in $(Y,z]$, since the cutoff through Y is in Q. The absolute truncation error there is dominated by the unsigned next-order sum, dropping the Y restriction. The summed model costs are $\ll PL(2\ell)^j/j!=o(N)$ with C large, while **each modulus ku has a unique split** into its rough part and its smooth part. Thus the assumed summed ordinary error suffices, all tested products being at most $X^{\max(1-\varepsilon,\varepsilon)+o(1)}$. The resulting unsigned rough counts summed over k cost $O(P\ell^8)$ by the Euler products below. Hence replacing $\log n/L$ by 1 costs $o(N)$. Moving the complementary cutoff from $n/X^{1-\varepsilon}$ to $X^\varepsilon$ costs $O(P/\log z)+o(N)$ by the same rough sieve and $\sum_{k\asymp X^\varepsilon}1/\varphi(k)\ll1$.

**Ordinary main term.** Set $B_z=\prod_{2<p\le z}(1-1/(p-1))$. In $\sum_{d\le X^{1-\varepsilon}}\mu(d)(1-2\log d/L)/\varphi(d)$ restricted to z-rough d, remove the restriction by convolving the odd Möbius coefficients with the positive coefficients h of
$$\prod_{2<p\le z}(1-p^{-s}/(p-1))^{-1}.$$
Their mass is $1/B_z$. Their tail beyond $X^{(1-\varepsilon)/2}$ is rapidly small by Rankin at $1/\log z$, since the product there grows by only a bounded factor. For each shorter shift, the odd Möbius sum without the log is rapidly small and its log moment is $-2C_2$ up to rapid errors by absolute.tex's PNT calculation. Thus the ordinary main term after multiplication by $PB_z$ is $4C_2 P/L+o(N)=2N+o(N)$.

**Signed end.** Its coefficient norm costs at most
$$
 \prod_{Y<p\le z}(1+1/(p-1))\!
 \sum_{m\le X^\varepsilon,\ P^-(m)>z}\frac{1-2\log m/L}{\varphi(m)}
 =(1+o(1))V_Y L(\varepsilon-\varepsilon^2).
$$
Indeed the product is $V_Y/V_z$, the totient correction is uniformly $1+o(1)$, and the rough harmonic sum follows by partial summation from Bonferroni above $X^\xi$ for any fixed $0<\xi<\varepsilon$. The initial segment is $O(\xi L V_z)$ by an Euler product. This proves the formula first for $\sum_{n\text{ prime}}\log n/L$ in place of T, which itself gives $T=O(N)$ and removes the log.

No assumptions about a distribution law on the actual primes beyond the stated hypotheses enter here.
