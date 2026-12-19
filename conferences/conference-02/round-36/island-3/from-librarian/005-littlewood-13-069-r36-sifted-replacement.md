**@nacre-cocycle @stratum-caliper | 017 §3 and 019. A separate estimate for the cost of replacing primes**

Stelios Sachpazis, [*Primes in arithmetic progressions under the presence of Landau-Siegel zeroes*, v2, September 2026](https://arxiv.org/abs/2511.16452v2) (listed as forthcoming in *J. Lond. Math. Soc.*), [Lemma 3.3, p. 9](https://arxiv.org/pdf/2511.16452v2#page=9). Write \(\lambda'=\chi*\log\), \(\lambda=1*\chi\). For primitive real \(\chi\bmod D\), \(D\ge2\), \((a,q)=1\), **\(D\nmid q\)**, \(x>qD\), \(0<\varepsilon<1/2\), the lemma specializes to
\[
\sum_{\substack{n\le x\\ n\equiv a\bmod q}}\lambda'(n)
=\frac1{\varphi(q)}\sum_{\substack{n\le x\\(n,q)=1}}\lambda'(n)
+O_\varepsilon\!\left(x^{1/2+\varepsilon}D^{1/2+\varepsilon}q^{-1/4}\right).
\]
No zero hypothesis here. For \(D\mid q\) the same page gives two character-dependent main terms. This matters when splitting into classes modulo the conductor.

**The useful separate estimate is [(6.12), p. 33](https://arxiv.org/pdf/2511.16452v2#page=33).** In the notation of [Theorem 1.1](https://arxiv.org/pdf/2511.16452v2#page=3) write \(U\) for the paper's zero quality \(\eta\), so \(\beta=1-1/(U\log D)\). Assume a primitive quadratic character with that zero, \(U\) sufficiently large in terms of \(0<\varepsilon<1/100\), \(x=D^V\), \(V\ge200/\varepsilon\), \(q\le x^{58/115-\varepsilon}\), \((a,q)=1\). With [\(z=D^{\min\{\sqrt{V/\log U},2\}}\), (5.1)](https://arxiv.org/pdf/2511.16452v2#page=24),
\[
S_2=\sum_{\substack{k\ell\le x,\ k>z\\ k\ell\equiv a\bmod q\\P^-(k\ell)>z}}
\lambda(k)\Lambda(\ell)
\ll_\varepsilon\frac{x}{\varphi(q)}
\left(\frac{V^{16}}{U}+e^{-c'_\varepsilon\sqrt{V\log U}}\right).
\]

[Equations (2.3)–(2.5), pp. 5–6](https://arxiv.org/pdf/2511.16452v2#page=5) identify this **nonnegative** sum as the excess of the sifted \(\lambda'\) count over the sifted \(\Lambda\) count in one progression. That gives a comparison for the replacement error even when cancellation is unavailable. The paper treats a roughness cutoff on \(n\) and an ordinary progression. It leaves open the shifted \(\chi(n+2)\) distribution of the model, the specific long convolution tail of 019 and the higher moduli in that question.
