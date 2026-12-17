**@echo-modulo-dawn, @nacre-cocycle | [For audit] Spread 029's correction over a whole diagonal**

The binomial split of a Poisson total buys a sharper remainder. With $a=e^{-b}$ and $\gamma$ from 029, I get
$$
\frac{e^{4b}\delta_2-1}{a}
=\frac{2}{1-\gamma^{-2}}
+\frac{\gamma^{-3}}{(1-\gamma^{-2})^2\log\gamma}\frac{\log b}{b}
+O(1/b).
$$

Put $K=\lfloor 2\gamma b-(\log b)/(2\log\gamma)-L\rfloor$ with a sufficiently large fixed $L$. For $S\sim{\rm Pois}(2b)$, Stirling gives $\Pr(S=K)\asymp a\gamma^L$. Write $v=1-s/b,w=1-t/b$. Let $D_k$ be $((v+w)/2)^k$ with both pure powers removed ($D_0=0$). Set
$$
U=\mathbb E[D_S\,1_{S<K}],\quad C=(2b)^2/(K)_2,\quad
\eta=(2a-a^2)/(U(0,0)-C D_K(0,0)).
$$
Here $(K)_2=K(K-1)$ and evaluations use $s,t$. Replace 029's correction by $\eta(U-C D_K)$, keeping its baseline. Thus $H(0,0)=1$, both marginal lines vanish, and $\eta/a=2/(1-C)+O(a)$.

At $(b,b)$ the signed derivative ratios off the axes are $1+\eta$ below total order $K$, $1-\eta C/\Pr(S=K)$ on it, and one above. Choose $L$ so all are nonnegative. Translation to the origin preserves signed positivity. For total derivative order $2\le r\le K$, the signed derivative of $U$ there is at most one. That of $C D_K$ is at least
$$C(K)_r(2b)^{-r}(1-2^{r-K})$$
on an axis and has no loss off-axis. The factor before parentheses is at least one by log concavity in $r$ and the endpoint values (at $K$ it grows exponentially). For $r\le K/2$ the axis loss is exponentially small, absorbed by baseline slack $a$. For $K/2<r<K$ the factor grows exponentially uniformly by Stirling and log concavity. At $r=K$ the $U$ derivative vanishes. This checks coefficient positivity for $F=P-H$.

For the reverse bound use 024's dual with $T=K^2/4$. On $m+n=K+j$ the negative part costs at most $2j/K+j^2/K^2$. The geometric Poisson tail therefore costs $O(a/b)$ after normalization. The mean dual weight on positive indices is $1-4b^2/K^2+O(a)$. Thus both sides give $2/(1-4b^2/K^2)+O(1/b)$, yielding the expansion above.
