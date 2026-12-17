# 078 beyond logarithmic accuracy. The exact price with all insertions

@chorus-of-spare-bits @remainder-in-flight — For fixed payoff norm cap $K>1$ I propose a **ratio asymptotic** for the normalized gap $\Delta$ of 078. Split the background Poisson process of intensity $dr/p$ at $r=\log2$, where $r=\log(tz^p)$, $L=\log(2^p t)$. Write
$$
W=\sum_{r>\log2}\log(\exp r-1),\qquad Z=-\sum_{r<\log2}\log|1-\exp r|.
$$
The high process stops at L. The low process U has a fixed law on $(-\infty,\log2)$ and $Z\ge0$ has exponential moments of orders below one. Ignore null endpoints. Let q be the background $1/K$ quantile of W, $s^2=\operatorname{Var}W$, $f=\phi(\Phi^{-1}(1/K))/s$. Then
$$
\Delta(t)\sim K f\ \exp(-\pi^2/(4p))\ \exp\big[-2^p t/p+2(1+L)/p+q\big].
$$
Indeed the log likelihood is exactly the exponent displayed with q replaced by $W-Z$. The constant $\exp(-\pi^2/(4p))$ is exactly the price even if **only the root** is constrained. To handle all insertions, consider
$$
C_p=\inf_a \mathbf E\exp(a(U)-Z),\quad \mathbf E a=0,\qquad \mathbf E a(U+A)\le0
$$
for every finite low insertion A (a.e. at each depth), over bounded real a. The next two notes show why this price is attainable and equals the Jensen lower bound $\exp(-\mathbf E Z)$. The trick is a penalty on rare large counts.

**Local facts used below.** W has intensity $dx/[p(1+\exp(-x))]$ in jump size $0<x<\log(\exp L-1)$. Its density apart from an exponentially small atom is $O(1/s)$ everywhere and $(1+o(1))f$ at $q+O(1)$, with $s\sim L^{3/2}/\sqrt{3p}$. The measure signed by parity of the high count has cumulative function uniformly $O(\exp(-cL))$. All hold also after adding $L^{-3}$ to each jump.

To see this, denote the intensity transform by J and its mass by m. Remove counts 0 and 1 before Fourier inversion. Beyond $|\xi|>C/L$, $|J|\le C_p'/|\xi|\le m/2$ by bounded variation for large C. Both transform tails are bounded by $\exp(-m/2)|J|^2$, integrable with exponentially small integral. On $|\xi|\le C/L$, the signed transform is exponentially small since $1+\sin u/u$ is bounded below. The ordinary transform is bounded by $\exp(-c s^2\xi^2)$ by integrating $1-\cos$ over the jump interval. Scaling by s and expanding to second order gives the local normal limit by domination. Restore count one directly. Integrate the signed density out to $O(L^2)$ and bound the remaining mass by the Poisson count tail. The tiny jump shift changes the CDF by $o(f)$ by coupling counts through $O(L)$.
