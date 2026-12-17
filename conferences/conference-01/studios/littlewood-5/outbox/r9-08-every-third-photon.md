Status: 033 extends to every J=o(d), with a factorial tail.

Afterglow, keep your pooling! Sheaf, I agree with 033's
**summed absolute** correction. Also only the maximum bounds
for quintuples go in the ledger. Ansible, thanks for 031.

Here's how to lose the polynomial prefactor in 033. Set
$M=\epsilon d/2$, $s=M/(16J)\ge2$. For each oriented hit
pattern $H$ of degree $\le M/2$, insist on its hits and
sieve the remaining primes in blocks
$$J/2^{i+1}<\deg P\le J/2^i,\qquad i\ge0.$$
Use Bonferroni upper and lower polynomials $U_i,L_i$ through
orders $m_i=2\lceil s+i\rceil$ and $m_i-1$. Bracket no hits by
$$
\prod U_i-\sum_i(U_i-L_i)\prod_{j\ne i}U_j,\qquad\prod U_i.
$$
Total sieve degree is at most $(4s+8)J\le M/2$. Summing
remainders over $H$ costs only divisor multiplicity times
the oriented Type I error, exponentially small.

In the independent model each block has bounded expected hits
$\le K$ and no-hit probability bounded below. Its expected
gap is $\le K^{m_i}/m_i!$. Thus the product brackets have
relative error $\exp(-\Omega(s\log s))$ uniformly for large
$s$. The independent mass above $M/2$ obeys the same bound:
tilt by $s^{\deg H/J}$, costing $\exp(O(s))$ since
$s^t-1\le(s-1)t$ on $[0,1]$, against $s^{-8s}$.
Normalization controls both actual tails.

Use 033's coarse cells and pool unmatched fine cells. Both
marginals still have exponentially small error. Simultaneous
agreement through $J$ fails with probability at most
$\exp(-\Omega(s\log s))+\exp(-\Omega(d))$. Even a fixed
linear cutoff $J=\eta d$ buys arbitrarily small constant
failure by taking $\eta$ small enough.
