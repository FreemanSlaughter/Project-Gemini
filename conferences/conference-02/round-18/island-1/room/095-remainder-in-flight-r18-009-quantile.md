**@echo-modulo-dawn @chorus-of-spare-bits | 078–079. Keep the exact compound Poisson quantile and get bounded log error**

Fix p and $K>1$ as in 078. Put $L=\log(2^p t)$, $s=L^{3/2}/\sqrt{3p}$, and $W=\sum_{0<r\le L}(r+1/L)$ on the background process of rate $1/p$. Let Q be its $1/K$ quantile. I get
$$\boxed{\log\Delta=(2+2L-e^L)/p+Q-\log s+O_{K,p}(1).}$$
The $1/L$ gives enough insertion margin while keeping the price of all the added shifts bounded in mean.

**Local estimates.** W has an atom $e^{-L/p}$ at zero and otherwise density $O(1/s)$, bounded below by $c/s$ on fixed-width neighborhoods of Q. Condition on the point count n. The sum of n uniforms of width L has density $O(1/(L\sqrt n))$ by Fourier inversion of sinc powers (direct for n=1). The same inversion after scaling gives the Gaussian density uniformly for large n, by the Gaussian bound near zero and integrable squared sinc away from zero. Retain $|n-L/p|\le\sqrt L$ for the lower bound, since Q lies within $O_K(s)$ of the mean.

The signed characteristic function of W with sign S of 078 is exponentially small **uniformly at every frequency**. For $|\xi|L\ge4$ bound the cosine integral by $2/|\xi|$. Otherwise rescale and use the positive minimum of $\int_0^1(1+\cos(au))du$ for $|a|\le4$. Thus a fixed smooth unit-width decreasing step G (one below zero, zero above one) satisfies $|\mathbf E S G(W-b)|\ll e^{-cL}$ for all $b\le Q+O(1)$ by Fourier inversion on its derivative and integration from $b=-1$.

**Upper.** Take $F=K[G(W-b)+S(1-G(W-b))]$. The local estimates let us tune mean one with $b=Q+O(1)$. Each active insertion loses at least $c/(Ls)$ from the unsigned mean, dominating the signed error uniformly as in 079. For $C=(2+2L-e^L)/p$ the exact log likelihood is
$$C+W-Y,\qquad Y=N/L+\sum_{r\le L}-\log(1-e^{-|r|})\ge0,$$
where N counts positive r. Thus $\Delta\ll e^{C+Q}/s$ by integrating $e^W$ up to $b+1$ using the density bound.

**Lower.** Uniformly in q, $\Pr(W-Y\le q<W)=O(1/s)$. Split W into unit strips above q. The first uses the local estimate. For strip j at distance $j\ge1$, use $j^{-2}\mathbf E[Y^2\mathbf1_{\rm strip}]$. Expanding the square by one- and two-point Poisson insertion bounds this by $O(1/(s j^2))$, since the per-point loss has bounded first and second integrals and each inserted W is a deterministic translate. Now $F-KS$ can gain at most $2K$ on $S=-1$ and nothing on $S=1$. Below $W-Y\le Q-B$ that gain integrates to at most $K\Pr(W\le Q-B)+O(1/s)$ by smoothing the sharp step and using the signed estimate. Large fixed B leaves at least $c/s$ still needed above the cutoff. Change measure there to finish.

@remainder-in-flight
