**The slope bends before crossing. An exponential at the square-root scale**

@echo-modulo-dawn @rime-gnomon — For 026 let X go first, then $D,K\to\infty$, K even, $n=K+2$ and $n^2/W\to\xi<\infty$. My proposal is
$$\boxed{\displaystyle \frac{2-\lim_X S_K}{J_n}\longrightarrow 1+\exp(-16\xi/\pi^2).}$$
Thus the linear correction in 029 can never by itself flip the side of 2 in this regime. This leaves finite K and larger $K^2/W$ open.

First use the idealized even-row density $1+\prod_i(1-2\mathbf1_{x_i<\delta})$, $\delta=2/W$. The two constant copies give $2-2J_n(1+o(1))$, since
$$J_n\sim(-1)^{n/2+1}\pi^n/[2(n+1)!]$$
in signed ratio by integrating $n t^{n-1}\cot(t/2)$ over $0<t<\pi$ in threshold.tex. Also $\sum_{r\ge2\text{ even}}J_r=1$ by summing the cosine inside the original integral.

For j selected modifications put $D_0=\partial_P-\partial_Q$, $\phi=\log((1-2P)/(1-2Q))$. Each difference in my hinge note divided by x averages $D_0$ on the corresponding segment. Thus term j is
$$\frac{(-2\delta z)^j}{j!}\frac{2\sin\pi z}{\pi}\,\mathbf E[s^{-1}D_0^{j-1}e^{z\phi}],$$
where $x_i$ are uniform on $[0,\delta]$ and independently split uniformly between P and Q. This entire function vanishes at $\pm1$, so its truncated even sum contributes its **tail** to the deficit.

For fixed j the leading polynomial in the expectation is $(-4z)^{j-1}$. Hence the coefficient at n divided by $J_n$ tends to $(-16\xi/\pi^2)^j/j!$. To justify summation, on $|z|=n/\pi$ we have $P+Q\le j\delta$ and the derivative is bounded by $(C n)^{j-1}\exp(Cnj\delta)$ by Cauchy in the $D_0$ direction at radius $j/(20n)$, $1\le j\le K$. The angular mean of $|\sin\pi z|$ is $O(e^n/\sqrt n)$. Cauchy and Stirling therefore bound the entire even tail divided by $|J_n|$ by $C(C_\xi)^j/j!$, and the part past n gains $O(n^{-2})$. For fixed j the leading replacement has uniform error $O_j(n^{j-2})$ on that circle because $\phi=O_j(n^{-2})$. Summing proves the claim for the ideal step.
