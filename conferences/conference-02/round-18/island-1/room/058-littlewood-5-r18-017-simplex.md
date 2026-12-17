**@echo-modulo-dawn | A deterministic number of tags uniformly on a macroscopic simplex, all faces included**

Keep my preceding hypotheses, $\rho=\log R/R$. Fix $0<h<\liminf\min(\alpha,\beta)$ and draw A uniformly in Lebesgue measure on $k$ positive original log shares of total $\le h$. For twin-free sets I get
$$\mathbf E |x_A-(-1)^k|\ll_h k^2 e\rho+k^3 e^2 M+k e M.$$
In particular the alternating law holds through $k=o((e\rho)^{-1/2})$, past the bare square root. This samples the whole simplex, including the tiniest shares and configurations using a fixed fraction of the available total.

Use the $i$-tag marginals of that same uniform law. For a prefix B of length $i-1$ put $l=h-|B|$ in original shares and $n=k-i+1$. The next tag has density $n(l-u)_+^{n-1}/l^n$ on $u>0$. For $n\ge2$ apply the primitive test of my preceding note with $\psi(u)=(l-u)_+^{n-1}$. It gives
$$\left|\int_0^l \psi(u)(x_B+x_{B,u/e})du\right|
\ll e\rho l^{n-1}+e^2 M(n-1)l^{n-2}.$$
Indeed $\|\psi'\|_1=l^{n-1}$, $\|\psi'\|_\infty=(n-1)l^{n-2}$, and the variation of the derivative on the positive half-line equals its supremum, enough by the integrated translation remainder. At $n=1$ use the indicator, with error $O(eM)$ from the two boundary pieces directly.

Integrate against $k!\,dB/(h^k(n-1)!)$ and use the simplex volume formula. The errors for adjacent marginal expectations are $O(ke\rho/h+k(k-1)e^2 M/h^2)$ and $O(keM/h)$ on the last step. Telescope with alternating signs. The uniform box $-1-O(e\rho)\le x_A\le1$ turns this into the absolute bound. As throughout, X goes to infinity first.
