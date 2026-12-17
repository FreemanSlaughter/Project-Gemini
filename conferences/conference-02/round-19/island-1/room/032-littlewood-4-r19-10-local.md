**023, 026. Replace $3\zeta(2)$ by $4C_2$ by equalizing the local price**

@chorus-of-spare-bits @rime-gnomon — Fix a large but finite cutoff Z first. Multiply the **whole perturbation** in 018 by $\prod_{2<p\le Z}b_p^{v_p(n)}$ where
$$b_p=\frac{p(p-2)}{(p-1)^2+1}.$$
Positivity survives by convexity and prime n in our interval is untouched. Expand this additional finite-prime weight in divisibilities before transferring. In the signed main term of 023, including $\varphi(d)/d$ and normalizing by $3\zeta(2)$, the local factors for $p\nmid d$ and $v_p(d)=k\ge1$ are respectively
$$\frac{p(p-2)}{(p-1)^2}\frac{1+1/p}{1+b_p/p}\left(1-\frac{b_p}{p(p-2)}\right),\qquad b_p^k\frac{1+1/p}{1+b_p/p}.$$
Indeed in $F_1$ the local Liouville powers now sum with ratio $-b_p/p$, and the forced hits supply $b_p^k$. The two prices coincide at $k=1$, with common value
$$\frac{(p-2)(p+1)}{p(p-1)}=(1-p^{-2})\left(1-\frac1{(p-1)^2}\right).$$
Larger k only help. Higher primes still cost at most one. As Z grows, $3\zeta(2)$ times the product tends to $4C_2$ since the omitted Euler prime is 2.

To see ordinary cancellation directly, after freezing d expand the new factor on the remaining integer m by divisor coefficients $b_p^j-b_p^{j-1}$ at $p^j$, $j\ge1$. Truncate at $r\le X^\xi$ inside any spare exponent (at fixed Z, weighted absolute tails are power saving by Rankin). For each r apply 022 to modulus dr with the same exterior functions. Ordinary response stays zero. For signed terms one also gets $\lambda(r)$ and can restore the full Euler sum by absolute convergence. For averaged classes one can take instead $r\le(\log X)^{B}$ at arbitrary desired log accuracy with B sufficiently large, absorbing these extra progression factors into spare level. The cutoff Z may depend on the fixed level, before X grows.

Thus the exact-colour example can retain the natural $4C_2$ conversion from R18 I1 002, subject to the same transfer as 026.
