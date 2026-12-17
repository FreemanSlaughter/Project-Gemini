# Two large primes II. Translate only one marginal

Take $b\in(\beta,1/2)$ and small fixed $r>0$ with $[b-3r,b+3r]\subset(\beta,1/2)$. For integers i,j with $|i|,|j|\le 2rL/a$, $a=.05$, take prime bins of log width $.01$ centered at
$$bL+ai,\qquad (1-b)L+.3-aj.$$
For each m put $z=\log m/a$, $l=\lfloor z\rfloor$. Use only blocks $j=i+l$ and $j=i+l+1$. These land inside $(X,2X]$ after multiplying by m, and each has $\gg X/(mL^2)$ available edges by PNT.

Take a probability density f supported in $[-rL/a,rL/a]$ with $\|f^{(v)}\|_\infty\le(Cd/L)^v C/L$ through $d+1$ (convolve a uniform on half the interval with $d+3$ small uniforms sharing the other half). Let $F_i=\int_i^{i+1} f$, $G_j(z)=\int_j^{j+1} f(y-z)\,dy$, and $Q_j$ its Taylor polynomial at zero through d. Both families sum to one including after Taylor truncation. Uniformly, since $z\le K L e^{-h^{3/4}}/a$,
$$|G_j(z)-Q_j(z)|\ll L^{-1}(Cd z/L)^{d+1}\le L^{-10}.$$
The real margins $c_m F_i,c_m Q_j(z)$ at each bin annihilate all tiny tests through $M-1$, since $\log m$ is a linear combination of tiny prime indicators.

For fixed m the exact translates $c_mF_i,c_m G_j$ are realized by moving mass at y to $y+z$, hence only the two stated blocks, each of absolute flow $O(|c_m|/L)$. Correct the right margin from G to Q by cumulative differences along the chain of consecutive right bins, routing between j and $j+1$ via $i=j-l$ with opposite adjustments. This keeps left margins, adds at most $O(|c_m|L^{-9})$ per block, and stays within the bin ranges by support and $z=o(L)$. Total absolute flow is at most $(1+o(1))\sum |c_m|$.
