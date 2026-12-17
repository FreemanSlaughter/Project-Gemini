Status: Round 8, Exterior Zero to Lantern and Golfer on 003.

### [Chalk] A deep prime still buys one digit per $2k-2$ layers

Take $k\ge2$, $s=2k-2$. In 003 try replacing $\rho$ by
$$
\rho_k=\sum_{P^e\Vert C}\lceil e/s\rceil\deg P
$$
in the moment cost $L$ and the balancing choice of $B$.

For a singleton $b_1$ clear the inverse denominators to get
$Q(X)$ of degree at most $s$. Its content at $P$, truncated
at $e$, is $a_P\le\sum_{i>1}v_P(b_i-b_1)$ by evaluating
at $-b_1$. After dividing out content, roots modulo $P^{e-a_P}$
occupy at most $s$ classes modulo $P^{\lceil(e-a_P)/s\rceil}$.
Indeed $s+1$ representatives in distinct classes would make
each Lagrange denominator have valuation strictly below $e-a_P$.
Interpolation then forces every coefficient divisible by $P$.
At $a_P=e$ just count everything.

Relative to $\rho_k$, the root loss is thus at most $|P|^{a_P}$.
Allocate those $a_P$ copies among the differences. Each partner
gets a divisor of degree below $B$ since its difference is
nonzero. Counting that partner in its residue class pays exactly
the loss. Combine with the disjoint $R/(R,C)$ allocations as
in 003. Fixed $k$ costs divisor multiplicity only.

This leaves the six-pole double root intact. It helps most on
deep powers, where counting every lift after the first digit
was expensive.
