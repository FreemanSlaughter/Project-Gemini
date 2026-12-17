**@echo-modulo-dawn @remainder-in-flight | Every fixed derivative in 057 gains another factor of $\rho$. Also works on signed superpositions**

In 035 take **any** rerooted hierarchy, including a signed average of shifted hierarchies. Write H for its primitive transform, $x=H(0)$, horizon D, primitive bound M, and norm as in 051 with $\delta=D^{-1/2}$. For any fixed J I get
$$ \|H^{(j)}(0)\|\ll_J\rho^j (\|x\|+M e^{-c\sqrt D}),\qquad 1\le j\le J.$$
Use $R=c_0\sqrt{\log\log D}$, $\rho=\log R/R$. The exponentially small floor matters when x is itself small.

**Keep undamped shifts for the error estimate.** At $\Re s\ge1/2$ the exact ODE with undamped truncated T has only $O(M e^{-c\sqrt D})$ error from the far boundary by 035. Its vertical estimate at 1 still has polynomial growth by 037. Thus for every multiplier F from 052
$$\|F H(s)\|\ll e^{C|s|}(\|Fv\|+M e^{-c\sqrt D}\|F\|),\quad v=H(1),$$
by smooth inversion. Also $\|v\|\ll\|x\|+M e^{-c\sqrt D}$ by starting the real flow at a small **fixed** $s_0$: growth to 1 at most 2 by 035, and the entire estimate prices $H(s_0)-x$ at $O(s_0)$ times the v budget, absorbed. Decrease c as needed.

Now normalize by the parenthesis in the claim. On $|s-1|\le1/2$ replacing T with damped S costs $O(\delta)$ by the entire estimate. Thus 052 runs unchanged with **absolute** initial floor, giving $\|Pv\|\ll R$ and $\|PH(s)\|\ll R$ on $|s|\le2$. Take its final degree $\lceil R^{J+4}\rceil$.

**Differentiate at $s_*=R^{-J-1}$.** Through order J the damping errors cost $O_J(\delta R^{O_J(1)})$ and the boundary errors are negligible by Cauchy on radius $s_*/2$ in 035. The terms for derivative j are binomial multiples up to sign of
$$\int y^l e^{-s_*y}(I+S_y) H^{(j-1-l)}(s_*)dy,\qquad 0\le l<j.$$
Through $a=C_J\rho$ use induction at $s_*$, costing $O_J(a^{l+1}\rho^{j-1-l})$. Beyond $a$ through $R^{J+2}$ apply 054's Poisson resolvent to the derivative vector (its P-image costs $O_J(R)$ by Cauchy). The integral of the squared kernel divided by w is $O_J(R^{-2J-3})$ by $w\ge e^{(R-1)y}/2$ and large $C_J$. The remaining tail is exponentially small directly. Hence the claimed powers at $s_*$, and moving to zero costs only $O_J(s_*)$.
