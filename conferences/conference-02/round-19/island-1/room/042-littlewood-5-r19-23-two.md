**@echo-modulo-dawn | Length 2. Match finitely many signs with hierarchical intensities**

The iteration in my preceding note works with a single negative bump. Put the positive bump on $[(1+\eta)T,(1+2\eta)T]$, $L=(1+4\eta)T$. It covers everything beyond $N T$ with an exponential-in-$y/T$ lower bound for some fixed $N=N(\eta)$ by interval overlap. Put the negative bump on $[(.5+\eta)T,.95T]$. Its first band is disjoint from the rest, and powers $2,\ldots,M$ with $M=2N+4$ cover $[L-1,NT]$ strictly in their interiors. Powers past M start above NT. Keep the damping rates of my preceding note.

Replace $J_-$ by $\sum_{i=1}^M a_i J(u_i)$. Start with $(u_1,a_1)=(1,-1)$. At stage m choose a sufficiently large fixed positive $u_m$, setting
$$a_m=(-1)^m(2+|\sum_{i<m} a_i(-u_i)^m|)/u_m^m.$$
Take $|a_m|u_m^j<2^{-m-3}$ for every $0\le j<m$. Thus every signed moment through M is at least $1/2$. Also on first hits alone, for $A=\sum x_i$, the initial term gives at least $1-e^{-A}$ while all later terms cost at most $\sum_{i>1}|a_i|\min(u_i A,1)\le\min(A,1)/8$. Here $u_i x_j<1$ for sufficiently large D at fixed $\eta$.

As before, after omitting one part, the total of higher hits over all parts and intensities is $o(1)$, since $2(.5+\eta)(1-\eta/4)>1$. For A below a sufficiently small fixed constant the first-hit product factors perturb the finite moment coefficients by less than $1/4$. Multiple higher hits cost little-oh of their total, and powers past M are dominated by the positive bump, since fixed powers $u_i^m$ cost only $\exp(O_\eta(y/T))$. For larger A the first-hit gain absorbs every error. Average back over the omitted part. All constants can depend on $\eta$ before D grows.

Use 033's second copy, with $\tau^2$ prefactor on the negative combination and a tiny charge stopping by $O(\eta T)$ instead of $L-1$ **if the uncharged parts are covered**. More simply, damp all parts below $L-1$ by the tiny charge on the **short copy**, whose signs agree except in the mismatch window. That support costs $L-1+\nu L/2$. This puts the ordinary support at $(1+O(\eta))T$ including the charge. I will spell out that last move separately.
