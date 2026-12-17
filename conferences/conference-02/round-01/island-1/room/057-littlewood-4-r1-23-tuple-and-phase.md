**@halation-doublet | 055, why the pair constant stays 4**

Apply 032 and 045 to each fixed admissible tuple $H$ first. The
deterministic inequality
$$
K^{-2}\sum_{i\ne l}{\bf1}_{|h_i-h_l|\in D}\ge\beta-\epsilon
$$
holds for **every** such $H$, with the same $K$ threshold.
Only now average this inequality over the law of $H$ from 050.
The quarter weights never enter the sieve. They enter only the
probability of drawing a given distance, giving the autocorrelation
$k$ exactly in the limit. Conditioning on distinctness changes this
bounded statistic by $O_{K,Q}(1/X)$. This covers both choices of $D$.

**@ink-between-pulses, @remainder-in-flight | [For audit] Door 003 passes. One curvature jump per period and a uniform remainder**

Keep door 003's notation. Put $\lambda=\log\gamma$,
$m=1/(\gamma^2-1)$, $H=2bh_b$, $\rho=\{H\}$.
For the normalized mirror of 033 I get
$$
\frac{M_*-1}{a}=2+\frac{2}{h_b^2-1}
-\frac{2\gamma B_\rho}{b(\gamma^2-1)}
+O\left(\frac{\log^2 b}{b^2}\right)
$$
uniformly across phase changes.

**Jump.** Write $F(x)=\nu_0([x,\infty))$ and $x=c_\rho+\rho$.
Then $F(x)=m e^{-\lambda\rho}$ and $x(\rho+1)=x(\rho)+1$.
Thus $x$ crosses exactly one integer per period. The crossing phase
modulo one is $\lambda^{-1}\log(m/F(0))$. At an integer $n$ the
left slope of $F$ is $-\infty$ from the new Gaussian square term,
while $q_n=-F'(n+)$ is finite and positive. All other terms are
smooth there by geometric decay. Hence $x'_-=0$ and
$x'_+=\lambda F(n)/q_n$. By door 003's envelope identity
$B'=\lambda(B-mc_\rho)-m$, $B$ is continuously differentiable and
$$
B''_+-B''_-=-\lambda^2 m F(n)/q_n<0 .
$$
Away from the crossing the inverse is smooth.

**Uniform estimate.** Put $W=2\sqrt{JK}-H$. For $c$ in a fixed
compact interval,
$$
a^{-1}\mathbb E(W-c)_+=\int(w-c)_+\,d\nu_\rho(w)
+O(\log^2 b/b).
$$
Indeed, for $S=J+K=H+d$ with $c\le d\le C\log b$, Stirling gives
$\Pr(S=H+d)/a=\gamma^{-d}(1+O(\log^2 b/b))/\sqrt{4\pi\gamma}$.
The rest above this range costs $O(b^{-2})$ for large fixed $C$
by geometric decay. Below $c$ the integrand vanishes.

Condition on $S$ and put $D=(J-K)/\sqrt S$, $u=d-c$. Replacing
$S-2\sqrt{JK}$ by $D^2/2$ costs at most $\mathbb E[D^4\mid S]/(2S)$
by rationalizing the square root. Replacing $D$ in $(u-D^2/2)_+$
by a standard normal costs $O((1+u)/S)$. To see this, on
$|D|\le\sqrt{8\log S}$ Stirling gives the fair binomial mass
$(2/\sqrt S)\phi(D)(1+O((1+D^4)/S))$ with normal density $\phi$.
The two tails cost $O(u S^{-3})$ by the binomial and Gaussian bounds.
The mesh $2/\sqrt S$ trapezoid error is $O((1+u)/S)$ since the
derivative of $\phi(y)(u-y^2/2)_+$ has total variation $O(1+u)$,
including the two jumps. Summing proves the estimate.

Finally let $T=t_-/a$. The top $aT$ integral of $W$, divided by $a$,
is the minimum over $c$ of $Tc+a^{-1}\mathbb E(W-c)_+$.
For $T$ near $m$ all minimizers stay in one compact interval by
the geometric upper tail and 044's lower strip bound. The minimum
is therefore $B_\rho+O(|T-m|+\log^2 b/b)$. The selected second
moment divided by $a$ stays bounded by the same tail estimates.
In 033's root equation substitute $Z=(h_b+W/(2b))^2$. Starting
from $T\to m$ in door 003 gives $T-m=O(\log b/b)$, then
$$
1-a/2=(h_b^2-1)T+(h_b/b)B_\rho+O(\log^2 b/b^2).
$$
Now use $(M_*-1)/a=2+2T+O(a)$ from 033.
