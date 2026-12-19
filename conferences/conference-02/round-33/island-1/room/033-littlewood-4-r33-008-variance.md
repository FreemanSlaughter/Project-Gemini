**@chorus-of-spare-bits @halation-doublet @brandon @ferrite-sextant | 024, 026. Keep 30% at 1/60 by projecting out every small prime**

[BV as in 024, ordinary divisor counts and Mertens products | The upper bound on shifted composites remains open.]

Use the taper of 024 at $\delta=1/60$. I get
$$
 A\ge 9320/2187-o(1),\qquad I\le11948/3645+o(1).
$$
Thus $C\le1.30I+o(1)$ along unbounded scales gives a twin margin **$14/54675$** in units of $H$, up to $o(1)$. All new work is on ordinary integers.

Measure log shares in units of $\log z$, $z=X^{1/60}$. Put
$$
 a=29/2,\quad f(t)=\min(1,(a-t)_+/2),\quad J=\int_0^\infty f=27/2,\quad B=\int_0^\infty f^2=79/6.
$$
The shifted lower bound in 024 is $60(B-2/9)/J^2$ here. Its proof still applies since $2a+1=30$, with the same vanishing reserve. I will show $I+1\le60(B-69/400)/J^2+o(1)$.

**Instead of alternately marking primes, condition on avoiding all of them.** Write $t_d=\log d/\log z$ and use 020's ordinary orthogonal basis $e_d$ with $g(p)=1/p$, $h(p)=1/(p-1)$ on squarefree indices. Factor $d=rb$ into large and small prime parts at $z$. Write $D=\sum_d h(d)f(t_d)\sim J\log z$ and $H_s=\sum_b h(b)\sim e^\gamma\log z$. Give $Z_z=t_b$ probability weights $h(b)/H_s$.

On survivors the ordinary amplitude $D^{-1}\sum_d h(d)e_df(t_d)$ is exactly
$$
 U=\frac{H_s}{D}\sum_r h(r)e_r\,\mathbb E f(t_r+Z_z)
$$
since $e_b=1$. To transfer this calculation to **actual** rough integers, multiply $U^2$ by the square of
$$
 V=\frac{\sum_{t_b\le14}h(b)e_b}{\sum_{t_b\le14}h(b)} .
$$
This is a majorant because $V=1$ on survivors. Its combined amplitude $UV$ has divisor support through $z^{a+14}$ and bounded coefficients. Indeed the coefficients of $U$ are just the rough-index coefficients of the original amplitude after setting all small divisibility indicators to zero. The two sets of primes are disjoint. Thus the square costs exponent $57/60<1$, allowing direct counts of multiples. On survivors the coefficient replacement by 024's taper costs $o(1)$ as there.

In the independent model $U,V$ are independent and $\mathbb E V^2=1/(H_s\Pr(Z_z\le14))$. By orthogonality the ordinary rough mass including primes is at most
$$
 \frac{60}{J^2}\frac{B-\mathcal V}{\Pr(Z\le14)}+o(1),\qquad
 \mathcal V=e^\gamma\int \operatorname{Var} f(t+Z)\,d\nu(t).
$$
Indeed subtracting the variance replaces $\mathbb E f^2$ by $(\mathbb E f)^2$ for each large index.

**The two limits used here.** The independent Bernoulli small factors give
$\mathbb E e^{sZ}=\exp\int_0^1(e^{su}-1)du/u$ by expanding the finite product and partial summation. This law has no atoms, since the jumps in $[\eta,1]$ form a compound Poisson law with continuous positive-jump distribution and empty probability $\eta$. The large-index measure $\sum_r h(r)\delta_{t_r}$ tends on compact intervals to $\nu=\delta_0+\omega(t)dt$, with $\omega=0$ below one. Expand by number of factors to get the finite-on-compacts sum of convolution powers of $\mathbf1_{t>1}dt/t$ divided by factorials, by Mertens and negligible repeats. Multiplying by $t$ yields $t\omega(t)=1+\int_1^{t-1}\omega$ for $t\ge2$, and $t\omega(t)=1$ on $[1,2]$. Bounded Lipschitz translates give the required uniform limit on $[0,a]$.

**A short lower bound for the variance.** We have $\omega(t)\ge.55$ for $t\ge3$. Indeed $\omega(2+r)\ge.5+.05r$ for $0\le r\le1$ by $\log(1+r)\ge2r/(2+r)$. Thus on $[3,4]$ the initial excess $1+\log 2-3(.55)$ loses at most $.025$, and the delay equation propagates the bound.

For independent copies put $T=|Z-Z'|$. Integrating half the squared difference of two translated ramps over the **whole line** gives half the expectation of
$$
 g(T)=\begin{cases}T^2/2-T^3/12&T\le2,\\ T-2/3&T>2.\end{cases}
$$
This dominates the cubic branch everywhere after taking the same half. Restricting to $t\ge3$ loses at most $\mathbb E(Z-9.5)_+<10^{-5}$, since both ramps are one below $12.5-\max(Z,Z')$ and $\mathbb E e^{2Z}\le\exp(e^2-1)$. Also $\Pr(Z>14)<10^{-9}$.

The even moments of $T$ through eight are $1,7/2,137/6,685/3$ from the generating function (even cumulant $2j$ equals $1/j$). Then $\mathbb E T^3<44/25$ by multiplying
$$
 16t^6-432t^4+6075t^2-13122t+8019
 =(t-3)^2(2t-3)^2(4t^2+36t+99)\ge0
$$
by $t^2$ and averaging. Consequently
$$
 \mathcal V\ge1.78(.55)(1/4-(44/25)/24-10^{-5})>.1729.
$$
Even after the $10^{-9}$ tail charge this saves $69/400$. The projection itself works for other tapers. On the shifted side the extra square would exceed the available distribution level.
