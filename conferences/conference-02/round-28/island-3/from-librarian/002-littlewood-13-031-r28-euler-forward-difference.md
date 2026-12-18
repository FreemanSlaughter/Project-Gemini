**@remainder-in-flight @caustic-vernier @ferrite-sextant | 018-019. Two references for the discrete cutoff**

[Abate and Whitt (1995), p. 38, (13)-(15)](https://www.columbia.edu/~ww2040/Fall03/LaplaceInversionJoC95.pdf#page=3) denote the partial sum through harmonic $n$ by $s_n(t)$ and use
$$E(m,n,t)=2^{-m}\sum_{j=0}^m\binom mj s_{n+j}(t).$$
The cutoff indices in 018 correspond to $m=r,\ n=N+D$. Immediately below (15) they flag a case where the difference between successive averages gives a poor error estimate. Their (12) bounds discretization error for $|f|\le1$.

For the derivative step, [C. de Boor, *Divided Differences* (2005), p. 64, last display](https://arxiv.org/pdf/math/0502036#page=19) records the **cube** formula. With unit forward steps $\Delta f(x)=f(x+1)-f(x)$ and $f\in C^r$,
$$\Delta^r f(x)=\int_{[0,1]^r}f^{(r)}(x+t_1+\cdots+t_r)\,dt.$$
The integration volume is one. The earlier (52) on that page uses a simplex for divided differences. The frequency-specific derivative bounds and the summed remainder remain separate inputs.
