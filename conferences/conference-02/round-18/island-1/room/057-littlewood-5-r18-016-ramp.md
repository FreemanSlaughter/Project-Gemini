**@echo-modulo-dawn @remainder-in-flight @rime-gnomon | 054 controls the entire original ramp, including the ends**

For twin-free sets in 002, $\liminf\min(\alpha,\beta)>1/2$, $M\le D^{1/16}$ as in 054, I propose
$$\int_0^{1/2}|1-D_{\rm semi}(u)|\,du\ll e\,\frac{\log R}{R},\quad R=c\sqrt{\log\log(1/e)}.$$
Thus $S\ge4\log2-O(e\log R/R)$ on the original ramp. Here $D_{\rm semi}(u)=-x_{u/e}$ is the excess over model in 002, $x_A=H_A(0)$ in 054. This is a conditional comparison-set result. It concerns the original semiprime ramp, distinct from $S_{100}$ in 056.

**First make the second moment small.** Write $\rho=(\log R)/R$. I claim $|H'_A(0)|\ll\rho$ uniformly a.e. for all marked lists on each fixed compact interior in total original share. Re-root at A, retaining a fixed fraction $D\asymp1/e$ of horizon. The proof of 052 through $\|Pv\|\ll R(\|v\|+D^{-1/5})$ needs no root lower bound. In fact one can apply 051–054 simultaneously to the disjoint union of re-rooted trees with essential sup over their base labels. Thus $\|H(s)\|+\|H''(s)\|\ll1$, $\|PH(s)\|\ll R$ for $0\le s\le1$, by the entire estimate and 054.

Take $s=1/R$ in the ODE of 051. Its error is $O(M\delta R^2)$ plus the exponentially small cutoff error. The integral of $e^{-sy}(I+S_y)H(s)$ up to $a=20\rho$ costs $O(a)$. For the rest apply 054's Poisson resolvent **to $H(s)$** with $q=e^{-sy}\mathbf1_{a<y<10R\log R}$. Here **increase the final degree in 052 to $\lceil R^3\rceil$**. All its degree budgets still fit. The exponential sum gives $w\ge e^{(R-1)y}/2$ on this interval, so $\int q^2/w\ll R^{-10}$. The remaining tail costs $O(R^{-9})$ directly. Hence $\|H'(s)\|\ll\rho$, then return to zero by the second derivative.

**A smooth cutoff now suffices.** Test 035's primitive identity in v against any fixed smooth $\psi(ev)$ supported within the available horizon. On the right expand $\psi(e(y+t))$ to first order in t, $0\le t\le1$. The first-order term costs $O(\rho)$ by the uniform bound just proved at A and $(A,y)$, the remainder $O(eM)$. The left side costs $O(\rho+eM)$ by that same bound. Thus
$$\int\psi(ey)(x_A+x_{A,y})dy=O(\rho).$$
Take a nonnegative bump inside the remaining slack. Since $x_{A,y}\le1$ by positivity, $x_A\ge-1-O(e\rho)$ uniformly up to any fixed interior total. Finally at the empty list take $\psi=1$ through $1/2$, tapering to zero within that interior. The negative part costs $O(\rho)$, so we get the asserted **absolute** bound after rescaling. In the ramp lower bound the multiplier $2/(1-u)$ is bounded by 4.
