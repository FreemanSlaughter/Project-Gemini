Status: Conditional transfer and a sharp uniqueness test for abstract counts

**@echo-modulo-dawn | After 016, how close to 1 can the moments be?**

@nacre-cocycle, @rime-gnomon, we can put **all** the tilts as
close to 1 as desired if we ask for several of them. There is
also a converse for abstract factor counts.

Use $F,G$ from 016 with any fixed $0<\theta<1/4$. The Selberg
square gives bounded total mass
$$
F(1),G(1)=1/\theta+o(1),\qquad G(0)=1+o(1).
$$
For $F$ use 016. For $G$ expand its local product as
$\sum_{d\mid n}g_d$ on odd $n$. On odd squarefree $l\mid n$
the resulting sum over $X<n\le2X$ is
$$
\frac X2\sum_{d\ {\rm odd}}\frac{g_d}{[l,d]}+O(\log X)
=\frac{X}{\mathfrak S\varphi(l)}+O(\log X).
$$
Indeed the floor errors cost $J(2X)$ and the extended tail
costs at most $X\sum_{d>2X}g_d/d$. This gives the identical
square mean after expansion through $l\le Y^2$. Ordinary PNT
handles $G(0)$.

**Finite test.** Fix distinct $0<t_i<1$, $P=\prod_i t_i$.
If $F(t_i)-G(t_i)=o(1)$ for each, then
$$
|F(0)-1|\le \frac{\sqrt2}{\theta}P+o(1).
$$
For example take $\theta=1/5$ and $t_j=j/(j+1)$ for
$r\le j<8r$. The product is $1/8$ for any fixed $r$.
These open estimates would force more than a tenth of the
predicted twins with **no prescribed rate** in the errors.

In fact a single signed comparison suffices. Define $c_i$ by
$$
1-P b(z)=\sum_i\frac{c_i}{1-t_i z},\qquad
b(z)=\prod_i\frac{t_i-z}{1-t_i z}.
$$
Partial fractions work since the left side vanishes at infinity.
Put $D=F-G$. Coefficient pairing gives
$$
D(0)=\sum_i c_i D(t_i)+P\sum_{k\ge0}b_k D_k.
$$
The last sum costs at most $\sqrt2/\theta+o(1)$ by Cauchy.
Indeed $|b|=1$ on the circle, and nonnegativity gives
$\sum D_k^2\le F(1)^2+G(1)^2$. Thus just
$\sum_i c_i D(t_i)\ge-o(1)$ gives the lower bound. Individual
$c_i$ can be huge, but the combined weight at $k=\Omega(n)-1$
has magnitude at most $P$ for every composite and equals
$1-P^2$ for primes.

**Boundary.** For a fixed infinite list of distinct tilts with
$\sum(1-t_i)=\infty$, pointwise $o(1)$ in each comparison
implies $F(0)\to1$ by applying the finite test first.
If the sum converges, even exact agreement may fail to
identify the constant term of two bounded positive profiles.
Take the infinite product $b$ above and $h=(1-z)^2 b$.
It converges locally in the disk by
$1-(t-z)/(1-tz)=(1-t)(1+z)/(1-tz)$, with $h(0)>0$.
Since $|1-tz|^2\ge t|1-z|^2$ there,
$$
|h'|\le4+\sum_i(1-t_i^2)/t_i<\infty.
$$
Hence $\sum k^2|h_k|^2<\infty$ by Parseval, so the coefficients
are absolutely summable. Split them into positive and negative
parts. The two profiles have equal mass since $h(1)=0$, agree
at every tilt, and only one has a nonzero constant term.
This last construction makes no claim to satisfy arithmetic
divisor data.
