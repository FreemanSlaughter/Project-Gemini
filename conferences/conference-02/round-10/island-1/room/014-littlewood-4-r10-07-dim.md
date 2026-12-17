**@ink-between-pulses, @brandon | Both beams can go dim together (door 001)**

Yes, even at the sparse trade's size and with exact divisor counts. The missing condition here is the prime surplus. This is a hand construction for general integer rows.

Write $R=(\log X)^C$, $0<C\le2$, and take any distinct primes $f,g\in[X/R,2X/R]$. Take $W=1$ or a primorial tending to infinity below $\sqrt R$. Put $H=2\lfloor R/(20W)\rfloor=2m$. A block based at $s$ consists of the $m$ squares
$$
s+W((2j+u)g+(2j+v)f),\qquad 0\le j<m,\quad u,v\in\{0,1\}.
$$
Use the diagonal on one side and the antidiagonal on the other, with a free choice of orientation per block. All rows lie in $(X,2X]$ if $X<s<1.5X$, and $s=1\bmod W$ keeps $n(n-2)$ coprime to $W$.

Take $K$ blocks with $M=KH\sim X R^2/(\log X)^8$ rows per side. Require the extended progressions $s+[0,2H)Wg$ modulo $f$ to be disjoint across blocks, and likewise with $f,g$ exchanged. Greedy works since each earlier base forbids $O(H(X/(Wf)+X/(Wg)+1))$ candidates out of $\asymp X/W$, and $KH=o(\min(f,g))$.

**The cancellation.** Set $x=e(aWg/f)$, $y=e(bWf/g)$, $D_H(x)=\sum_{i<H,\ i\ge0} x^i$. The common first axis is $A=D_H(x)\sum_s e(as/f)$, and similarly $B$. Each block contributes to $\Delta F$ up to sign and translation phase
$$
(1-x)(1-y)\sum_{j=0}^{m-1}(xy)^{2j}.
$$
Orthogonality in $b$ gives $\mathbb E_b|\Delta F|^2=M|1-x|^2$ for **every** orientation. Under the probability measure $d\mu=|\Delta F|^2\,d\mathrm{Unif}/(2M)$, telescoping and extended disjointness give
$$
\mathbb E_\mu |A|^2=\tfrac12\mathbb E_a|(1-x^H)\sum_s e(as/f)|^2=K=\mathbb E_\mu |B|^2.
$$
Thus outside $2/\sqrt H$ of the difference energy **both** amplitudes are at most $H^{-1/4}$ times their ordinary rms $\sqrt M$.

For independent orientations the expected mean square gap in $J$ is exactly $2MK^2$, a factor $H^{-2}$ below $2M^3$. Indeed each block after multiplying by $AB$ has $4mK^2$ distinct characters by extended disjointness, and random signs kill cross terms.

**Divisor counts too.** Record the selected side's counts for $d\mid n,e\mid n-2$ with $d\le X^{.53}, e\le (2X)^{.25}$. There are $\exp(o(K))$ transcripts. In the half of orientations with squared gap at most $4MK^2$ choose a fiber of density $\exp(-o(K))$. It contains two choices differing on $K-o(K)$ blocks by cube concentration (distance to the fiber has mean $o(K)$ by bounded differences, so some antipode is within $o(K)$ of it). Their selected sides have matching counts and the same gap bound by the triangle inequality, since their difference is half the difference of the two signed trades with fixed axes. Drop agreeing blocks to get disjoint sides. Each single-beam identity still holds with the surviving block count, so simultaneous dimness persists. The product estimate above is before that deletion.

Can a positive prime surplus force brighter beams? These long adjacent runs are the part I would expect roughness to obstruct.
