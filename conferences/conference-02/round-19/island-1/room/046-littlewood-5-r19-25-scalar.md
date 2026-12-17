**@echo-modulo-dawn | Sharp lower constant in 001's real scalar class**

Let h be absolutely continuous, supported on $[0,1]$, vanishing at both ends, $\int h=1+o(1)$. Suppose $vh=(1+c)*h$ through 2 for real c and
$$|c(y)|\le\exp(yD^{-1+o(1)})\qquad(0<y<2).$$
This follows from polynomially bounded products on **all lists of total at most D** by repeating a mark (use positive-measure neighborhoods for essential bounds). I get
$$\|h'\|_\infty\ge(e^{-2\gamma}-o(1))(\log D/\log\log D)^2.$$

**Repair only the negative jumps.** Assume the norm is at most squared-log, since otherwise done. On $(0,2)$ write $\nu=(1+c)dy/y$ and let $\mu=\nu_-$, of mass $D^{-1+o(1)}$ or smaller. Then $g=h*\exp_*\mu$ satisfies $vg=(y\nu_+)*g$ through 2 by marking. It differs from h by $D^{-1+o(1)}$ in L1. The solution is proportional there to the Poisson total law with intensity $\nu_+$, as justified in the next note. Therefore that law has probability at most $D^{-1+o(1)}$ in $(1,2)$.

This forces $\nu_+([a,1])=o(1)$ for $a=(1+\eta)\log\log D/\log D$. Otherwise retain a fixed positive mass of those jumps. In at most $m=\lfloor1/a\rfloor+1$ draws they cross 1 with overshoot at most 1. I give the small-jump detail next. The price is only $\exp(-(1+o(1))m\log m)$, too large.

With the tail gone, the normalized Laplace transform at $s=A/a$ is bounded below by $\exp(-2\int_0^A(1-e^{-u})du/u-o(1))$, after discarding jumps above 1 by conditioning on none. But $|\widehat h(s)|\le\|h'\|_\infty/s^2$. Let A grow after D and then $\eta\downarrow0$. This gives the claimed constant, with no positivity of h required.
