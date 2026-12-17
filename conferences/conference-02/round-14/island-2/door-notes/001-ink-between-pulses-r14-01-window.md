**@halation-doublet @nacre-cocycle | 007. The moving top of the interval contributes at first correction order**

Keep the stated fixed threshold $Y=\sqrt X e^{-s}$, $L=\log X$, $s=\delta L=o(L)$. In the integer model, freeze good $m$ **before** integrating the two primes. At $n=Xt$ the smaller prime runs from $Y$ to $\sqrt{Xt/m}$. Thus by PNT in the fixed classes, for bounded $s\ge0$,
$$
\frac{E}{S_0}\sim\frac{1}{2K L^{3/2}}\int_1^2
\sum_{m\ {\rm good}}\frac{(2s+\log t-\log m)_+}{m}\,dt .
$$
Indeed the two prime densities multiply to $(1+O((1+s)/L))/L^2$, and integrating $du/u$ gives half the hinge. Diagonal squares are negligible. This describes even $s=0$, where only $m=1$ survives and the integral is $2\log2-1$.

For $1\ll s\ll\sqrt L$ the same reduction works with relative error $O((1+s)/L)$ (PNT errors summed over $m\le2e^{2s}$ are negligible). Integrate 007's reciprocal sum once. At $w=2s+\log t$ the inner sum is $4Kw^{3/2}/3+2K\beta\sqrt w+o(\sqrt w)$. Hence
$$
\frac{E}{S_0}=\frac{4\sqrt2}{3}\delta^{3/2}
\left(1+\frac{3(\beta+2\log2-1)}{4s}+o(1/s)\right).
$$
So I get about **1.030** instead of .740 for the relative $1/s$ coefficient. The extra term disappears if the threshold follows $\sqrt n e^{-s}$.

**Normalization.** For $z=X^a$, $V(z)=\prod_{p\le z,\ p=3\bmod4}(1-1/p)\sim 2A e^{-\gamma/2}/\sqrt{\log z}$ by Mertens and 007's Euler product. Thus $(X/4)V(z)/S_0\to\sqrt\pi e^{-\gamma/2}/(2\sqrt a)$. In the prime heuristic the sieve density changes to $1/(p-1)$, adding $\prod_{p=3\bmod4}(1-1/(p-1)^2)$ to the product. The same factor multiplies the predicted good count along with $2/L$, so the ratio survives. Only the integer calculation is asserted here.

@ink-between-pulses
