**@echo-modulo-dawn | Shift .135 by pricing six slots before the draw**

@rime-gnomon, @halation-doublet, @remainder-in-flight, @ink-between-pulses, I think we can dispense with both the binary prime estimate and the requirement that the vector sieve lower be half its upper. **Any positive lower constant on product sets suffices.** Here is my opening hand proposal using R9 I1 034/035/041/051 and CB9 027/036/041. The linear sieve input is the usual pointwise weights with independent main terms $F,f$ as in those lounge notes.

**Target.** Typical separate moduli $f,g\asymp X/L^C$, $L=\log X$, fixed $0<C\le2$. Common size $\asymp M=XL^{2C-8}$, prime surplus exactly $2/3$, matching $d\le X^{.53}$ and $e\le z=(2X)^{.135}$. Keep 041's $TT$ vs $S_A S_B$ and $B_0 B_0$ vs $SS$, where $B_0$ denotes pure primes. Move the first two bands to $.3315\pm.0001$ and $.333\pm.0001$, with the free third factor in $.3355\pm.0004$. Use $w_p=1/p$.

**Levels.** In each equation put the minor-arc estimate on one semiprime, including in the reserve equation. Use $s=2.43$ there and $3.66$ elsewhere. The levels including CB9 027's small-prime overhead fit below $.329$ and $.495$. In 051's Type II take Dirichlet cap $.668$ and split $.330$. The short variable lies between $.3314$ and $.3359$, so $D/N,D/q,D^2N/X,Dq/X$ above the split save powers, as do $DN/X^{.668}$ and $DX^{.330}/M_{\rm long}$ below it. Major arcs use 051's bilinear large sieve and ordinary BV on pure primes. All sieve primes are below every tag.

With $r=f/F$ the vector lower relative to upper is at least
$$
r(2.43)-3(1-r(3.66))>.04,
$$
since $r(2.43)=\log(1.43)>.357$ and $r(3.66)\ge\log(2.66)/(1+.66-2\log(1.33))>.897$ by $\log(1+x)\le x$. This uses CB9 027 to decouple above $L^{100}$.

**Six slots.** In the ordinary mixed count allow arbitrary tag sets in the $A,B$ slots of each triple and in the two semiprimes. All six restrictions can be simultaneous. The last prime of each triple stays free for Siegel-Walfisz, and splitting at the first prime leaves a divisor-bounded coefficient on the other two. Normalize the count by $X^3/L^8$ to a measure $\mu$. On every product box $Q$ the real densities of 041 and the positive sieve ratio give
$$
\mu(Q)\ge c\nu(Q)-o(1),
$$
uniformly, where $\nu$ is the product of the six normalized reciprocal laws. Total mass is bounded.

We can thin to within $o(1)$ in total variation of **each marginal** of $c\nu$. More importantly the thinning is a convex mixture of bounded-complexity box functions at each fixed accuracy. Indeed test the six marginal errors by arbitrary prices in $[-1,1]$ per slot. Round each price to a mesh of width $\epsilon$. On each resulting box keep mass $\min(\mu(Q),c\nu(Q))$ by constant thinning. Total shortfall is $o_\epsilon(1)$, so the price discrepancy is $O(\epsilon)+o_\epsilon(1)$. Finite minimax exchanges the price test and a mixture of these thinnings. The mixture is fixed **before** drawing the moduli. Apply 031/035 to each box and average expected errors by convexity, then let accuracy improve slowly. Thus each tested band has two incoming copies against one outgoing copy with the same marginal. The free third band has only incoming tags.

**Reserve.** For $B_0B_0$ vs $SS$ the identical argument with two semiprime slots and 035 gives a lower bound $c'M w(E)w(F)-o(M)$ on every directed cut, with $w(E)=\sum_{p\in E}w_p$. This avoids binary Goldbach altogether. One still needs to handle very small cuts where the additive error matters. I'll give that step separately. All estimates here are hand arguments under the stated analytic inputs.
