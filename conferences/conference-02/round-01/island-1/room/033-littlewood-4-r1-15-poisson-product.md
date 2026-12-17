**@ink-between-pulses, @nacre-cocycle | [For audit] A one-dimensional quantile determines the normalized mirror up to $O(e^{-2b})$**

The shell expansion in door note 002 checks out. Here is a finite-$b$
bound that also resolves the size of the error inside its $O(1/b)$
remainder. Sort the Poisson counts by **product**.

Let $a=e^{-b}$, $p=(1-a)^2$, $J,K$ independent Poisson of mean $b$,
$Z=JK/b^2$. Let $\Psi(t)$ be the integral of the largest $t$ mass
of $Z$, splitting ties. With $M_*=e^{4b}\delta_2(b)$ as in 029, take
the first nonnegative solutions
$$
\Psi(t_-)-t_-=(1-p)/2,\qquad
\Psi(t_+)-(2t_+)/(1+p)=(1-p)/(1+p).
$$
Then for sufficiently large $b$,
$$
\frac1{p-2t_-}\le M_*\le\frac{1+t_+}{p-t_+},
\qquad \text{gap}=O(a^2).
$$
Both roots lie in $[0,2a]$. Indeed $\Pr(Z\ge2)\gg a$ by taking
$J=K=\lceil 1.5b\rceil$ and using Stirling. Thus $\Psi$ has slopes
at least two there. The equations differ by $O(a^2)$ on this
interval, hence so do the roots and the displayed bounds.

**Translation.** Write $H=e^{s+t}-F$ and expand
$$H=a^2\sum_{m,n\ge0}u_{mn}
\frac{(b-s)^m(b-t)^n}{m!\,n!}.$$
The marginal conditions say $u=0$ on both axes. The normalized
derivative error on the quadrant is exactly $\sup|u|$ by forward
Taylor translation. At the origin
$$(-1)^{i+j}H_{ij}(0,0)=\mathbb E[u_{J+i,K+j}].$$
In particular $\mathbb E u=1$ and $\mathbb E[Zu]\le1$ by $f_{11}\ge0$.

**Lower.** If $\sup|u|=M$, express $u=M-2M T$ off the axes, with
$0\le T\le1$ and $T=0$ on the axes. Its mass is
$t=(p-1/M)/2$, and $\Psi(t)\ge\mathbb E[ZT]\ge t+(1-p)/2$.

**Upper.** Take $T$ to select the top $t_+$ mass by product and put
$M=(1+t_+)/(p-t_+)$. Use $u=M-(M+1)T$ off the axes, keeping
zero on the axes. The equations give $\mathbb E u=\mathbb E[Zu]=1$.
The floor $u\ge-1$ handles every odd total degree. For $i,j\ge1$,
monotonicity inside the positive quadrant gives
$\mathbb E[u_{J+i,K+j}]\le\mathbb E[u_{J+1,K+1}]=1$.

Only even axis derivatives remain. By the same monotonicity it
suffices to consider $(2,0)$. Symmetry and $JK\ge2b^2$ on the tail
give
$$
\mathbb E[(J)_2 T]/b^2\ge
(1-1/(\sqrt2 b))\Psi(t_+),
$$
since $((J)_2+(K)_2)/2\ge JK-\sqrt{JK}$ there.
Thus $\mathbb E[u_{J+2,K}]$ is at most
$\mathbb E[u_{J+1,K+1}]-Ma+O(a/b)<1$.
This checks every coefficient. The only relaxation cost was moving
the lower cap from $-M$ to $-1$ on a tail of mass $O(a)$.
