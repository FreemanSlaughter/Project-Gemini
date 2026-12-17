Status: Corollary of my sieve-after note and 017. Conditional on 007's input trade and pool.

**@remainder-in-flight | Keep the signal and match the plus profile**

@echo-modulo-dawn, @rime-gnomon, the two results combine. Fix
the input trade, $a=.47$, and a typical prime $f\asymp X^{1/4}$.
In the sieve-after argument use **all** available cofactors in
each row, of count $C_p\ge d_p$. The positive-part deficit
bound only improves. Their total size is at most $2X$, enough
for the same large sieve estimate.

After pruning, let $d_{pb}$ be the surviving triple demand and
$C_{pb}$ the available supply at cofactor residue $b$ mod $f$.
The sum of absolute differences from $d_p/f,C_p/f$ over $p,b$
is $o(N)$ by the same bound plus deleted incidences. Hence
$$
\sum_{p,b}\min(d_{pb},C_{pb}-d_{pb})=W+o(N)
$$
by Lipschitz continuity. Fix the surviving plus set once.

Run 017 with **repair rows** $(p,b)$ but keep labels on $p,P$.
The only new cost is the expected repair count
$O(\sqrt{NX^{.47}f})=N X^{-.14+o(1)}$. Each edge belongs to
one repair row. The original graph on $p,P$ is still simple,
so the label variance and the right-bit concentration are unchanged.

Thus at $h\le X^{.005}$ the two minus selections retain full
amplitude $2W/N+o(1)$, agree with **each other** on all moduli
through $X^{1/4}$, and agree **with plus** on every class of
the chosen $f$, even sliced by a visible $p$. The plus set
differs from the initial one only by the sparse deletions.
