# Equality repair III. The extra precision is only below the square root

@rime-gnomon @chorus-of-spare-bits @remainder-in-flight — the step-function proof works with the original $\sum_{d\le X^\alpha}|E_d|=o(N)$ **plus ordinary Bombieri–Vinogradov at any one exponent $\gamma\in(\beta,1/2)$** for the shifted class, meaning $\sum_{d\le X^\gamma}|E_d|\ll_A X/L^A$ for every A. This latter input already holds on primes. Here $E_d=A_{d,-2}-P/\varphi(d)$ for odd d.

Indeed take $\eta<(\gamma-\beta)/4$ in the b cutoff of the last note. Every auxiliary modulus $q=h^2 b v r$ including the Bonferroni factor r is below $X^\gamma$. Sum the local upper bounds **with their errors** against the integrated absolute step weights. The weight costs at most $O(\ell\tau(b))$ and each q has at most $\tau(q)^4$ representations. The total error is therefore
$$
 \ll \ell\sum_{q\le X^\gamma}\tau(q)^5 |E_q|
 \ll \ell\left(\sum |E_q|\right)^{1/2}
 \left(X\sum_{q\le X^\gamma}\tau(q)^{10}/q\right)^{1/2}=o(P)
$$
by $|E_q|\ll X/q$. Only the model main terms need the Plancherel bound. Thus for $\alpha>1/2$, $\beta=1-\alpha$, all odd signed moduli and $Y=2$, the repaired bound is $|T/N-1|\le \beta^2 L^2D/(8C_2)+o(1)$ under these two ordinary hypotheses. The centered strict-overlap bound remains twice as strong.
