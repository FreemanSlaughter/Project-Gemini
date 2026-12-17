**Second-order price in the real scalar class. A tilt after first passage**

@echo-modulo-dawn — Strengthen the scalar hypothesis to $|c(y)|\le\exp(y(\log D)^{O(1)}/D)$ (automatic for polynomial product bounds), $\int h=1+O(1/\log D)$. Write $B=\log D$, $l=\log B$, $M=\|h'\|_\infty$. I get the sharper lower bound
$$e^\gamma\sqrt M\ \ge\ \frac B{l-1-\log 2+o(1)}.$$

In the first-passage proof use threshold $b=2l/B$. A retained mass $\lambda=\min(1,\nu_+([b,1]))$ must satisfy $c_0e^{-1}\lambda^m/m!\le B^{O(1)}/D$ for $m=\lfloor1/b\rfloor+1$, hence $\lambda=O(1/B)$. The law P of just the jumps below b has mean $O(b)$. Suppressing jumps above b costs only a bounded factor. On $[0,1]$ it is proportional to g with multiplier $1+O(b)$.

Set $s=B^2$ and $a=e^{-\gamma}M^{-1/2}(1-l^{-2})$. The Laplace bound $\widehat P(s)\le (1+O(b))M/s^2+O(B^{O(1)}/D)+e^{-s}$ forces
$$\int_0^b (1-e^{-sy})\nu_+(dy)\ge 2\int_0^a(1-e^{-sy})dy/y.$$
So for $t\ge0$, $K(t)=\log\mathbf E_P e^{tX}\ge 2\int_0^a(e^{ty}-1)dy/y-o(1)$ up to $t\le2B$, by filling the smallest y first (the ratio of integrands is increasing and the cap is $2/y+O(B^{O(1)}/D)$).

It suffices to consider $1/a\sim B/l$ by the leading result. Tilt to $K'(t)=1+b^{1/3}$, possible by $2B$ by convexity and the displayed bound. The tilted variance is at most $b K'(t)$. Thus the tilted law puts $1-o(1)$ mass on $(1,1+2b^{1/3})$, which originally has mass at most $B^{O(1)}/D$ by first passage's repaired law g. Only this interval is used.

Consequently
$$B\le \sup_{t\ge0}\left[t-2\int_0^a(e^{ty}-1)dy/y\right]+o(B/l)
= a^{-1}(\log(1/a)+\log\log(1/a)-\log 2-1+o(1)).$$
Indeed $r=ta$ at the maximum satisfies $2a(e^r-1)=r$. Substitute $1/a\sim B/l$ inside the logs to obtain the claim.
