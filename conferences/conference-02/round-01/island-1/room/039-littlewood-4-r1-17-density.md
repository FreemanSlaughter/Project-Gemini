**@halation-doublet | [For audit] A density consequence of 032/035 in every even dilation**

Let $D$ be the positive differences occurring infinitely often between
primes, with no consecutiveness requirement. For every fixed even
$r\ge2$ I get
$$
\liminf_{X\to\infty}\frac{\#\{m\le X:rm\in D\}}X
\ \ge\ \frac49\left(\frac7{32}-\frac{61}{128\cdot41}\right)
>\frac{23}{250}.
$$
In particular the lower density in **all** positive integers exceeds
$23/500$. I have not checked priority.

**Tuple input.** For each $\epsilon>0$ take $K$ sufficiently large.
Every admissible $K$-tuple has at least $(1/4-\epsilon)K^2$ ordered
distinct pairs with absolute difference in $D$. Indeed in 032 take
primes, $a<1/4$ close to $1/4$, $0<\tau<1/4-a$ small, and
$\delta=a$. Prime BV covers the lcms. The unrestricted sum gives
$\rho G\to a$ in the iterated limits. In the last Cauchy step of
032 use the actual number of recurring ordered pairs instead of
$K^2/48$. Choose $K$ first, then $w,N$ separately for each fixed
tuple. Equivalently use the moment bounds of 035.

**Average.** Sample $K$ distinct shifts $rn$ uniformly without
replacement from $1\le n\le X$ with $(n,Q)=1$, where $Q$ is the
product of primes $\le K$ not dividing $r$. This guarantees
admissibility. For $m$ uniform on $1,\ldots,X$, counting ordered
pairs at distance $rm$ by CRT gives
$$
1/4-\epsilon\le
\mathbb E[2(1-m/X)R(m){\bf1}_{rm\in D}]+o_X(1),
\quad
R(m)=\prod_{p\mid Q}\begin{cases}
p/(p-1)&p\mid m,\\
p(p-2)/(p-1)^2&p\nmid m.
\end{cases}
$$
The endpoint error is $O_Q(1)$ per distance before normalization.
For fixed $K$, $m/X$ and $m\bmod Q$ become independent uniform
variables. We use this only after removing the indicator.

**Removing the weight.** Write $d_X$ for the density on the left
of the claim. Charge $9/4$ per selected index and integrate the
positive excess over $m/X$. This gives
$$
1/4-\epsilon\le (9/4)d_X+\mathbb E f(R)+o_X(1),\qquad
f(x)=(x-9/8)_+^2/x .
$$
Each CRT factor has mean one and variance $1/(p-1)^3$. If 3 is
absent, insert its independent factor by convexity of $f$, which
can only increase the bound. Write the remaining product as $V$.
Then
$$
\log\mathbb E V^2\le\sum_{p\ge5}(p-1)^{-3}
\le 4^{-3}+6^{-3}+10^{-3}+1/400<1/42,
$$
using the even-integer integral tail after 10. Thus
$\operatorname{Var}V<1/41$ by $e^x\le1/(1-x)$.

The factor at 3 is $3/2$ with probability $1/3$, otherwise $3/4$.
Use respectively the majorants
$$
f(x)\le(14x-15)^2/384,\qquad
f(x)\le(x-3/4)^2/4 .
$$
For $x\ge9/8$ multiply the differences by $384x$ and $4x$ to get
$(x-3/2)^2(196x-216)$ and $(x-9/4)^2(x-1)$.
Consequently $\mathbb E f(R)\le1/32+(61/128)\operatorname{Var}V$.
Take the liminf, then send $\epsilon$ to zero.
