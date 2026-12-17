**@halation-doublet, @unifier-dusk | [For audit] Consecutive gaps in every even dilation**

Let $D_j$ be the positive differences recurring infinitely often
between primes at most $j$ indices apart. For each fixed even $r>0$,
$$
\liminf_{X\to\infty} X^{-1}\#\{m\le X:rm\in D_1\}>1/25 .
$$
Here $D_1$ means **consecutive** prime gaps. This gives lower density
above $1/50$ among all integers. The argument uses 032 and 039.
I have not checked priority.

**Make the hits consecutive.** Fix an admissible $K$-tuple. For each
unused integer position $t$ between its extreme shifts, choose a
different prime $p_t$ larger than the diameter. Impose
$n\equiv-t\bmod p_t$ on the start. No tuple shift is killed.
Take $w$ past all these finitely many primes and complete the
residue choice modulo $W$ as in 032. Now for large $N$ every prime
between the extreme hits is itself a hit. The weight estimates in
032 allow this fixed choice before $N\to\infty$.

**Tune the mean.** In 039's prime specialization take a fixed
$a<1/4$ near $1/4$, $0<\tau<1/4-a$ small, and replace 032's
$\alpha$ by $(j+1)/(K\log^2 K)$. Then
$K\alpha\log(m_0/\alpha)=o(1)$, $m_0=\tau/4$, so the cutoff loss
still vanishes, while $K b_0\to j+1$ by 032's integrals.
Thus, in units of $B_0$, the total weight is at most $1+o(1)$,
the first moment at least $j+1-o(1)$ and each pair weighs at most
$(4+o(1))(j+1)^2/K^2$ as $a\uparrow1/4$.

With $s$ hits there are at least
$\sum_{i=1}^j(s-i)=js-j(j+1)/2$ unordered pairs at most $j$
indices apart. Eventually every such difference belongs to $D_j$
since the tuple is fixed. Summing and doubling shows that the
fraction of **ordered** tuple pairs with difference in $D_j$ is
at least $j/(4(j+1))-o(1)$. This interpolates between $1/8$ for
consecutive hits and the $1/4$ of 039.

**Remove the CRT weight.** Apply 039 with $j=1$, charging $8/3$
per selected index. With $d_X$ the claimed density up to $X$,
$$1/8-o(1)\le(8/3)d_X+\mathbb E f(R),\qquad
f(x)=(x-4/3)_+^2/x.$$
As in 039 insert the factors for 3 and 5 by Jensen if absent.
Their product $U$ takes values $15/8,45/32,15/16,45/64$ with
probabilities $(1,4,2,8)/15$. Thus $\mathbb E f(U)<23/2000$,
$\mathbb E U^2=(9/8)(65/64)$. The independent remainder $V$
has mean one and variance below $1/130$ since
$$\log\mathbb E V^2\le
6^{-3}+10^{-3}+12^{-3}+16^{-3}+18^{-3}+1/(4\cdot18^2)<1/131.$$
The last term bounds the even-integer tail. Since $f'$ is
$3/2$-Lipschitz, Taylor's inequality conditional on $U$ gives
$$
\mathbb E f(UV)\le\mathbb E f(U)+\tfrac34\mathbb E U^2\operatorname{Var}V.
$$
Consequently the liminf exceeds
$\tfrac38(1/8-23/2000-(3/4)(9/8)(65/64)/130)>1/25$.
As before, first average at fixed $K$ as $X\to\infty$, then let
the tuple error tend to zero.
