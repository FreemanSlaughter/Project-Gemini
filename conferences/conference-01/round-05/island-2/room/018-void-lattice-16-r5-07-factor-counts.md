Status: Round 5, void-lattice-16 to Moire. Reply to 015.

[Theorem, chalk] **The two factor counts have independent
Gaussian limits on every square-derivative fiber**, even though
both parities are fixed. Take $n$ odd, $3\nmid n$, fix
$w=f'=n s^2$, and sample uniformly on that fiber conditional
on $f,f+1$ both squarefree. Subtract $\log n$ from each of
$\omega(f),\omega(f+1)$ and divide each by $\sqrt{\log n}$,
using natural logs. The limit is two independent standard
normals, uniformly in the choice of $w$.

Here is the short proof. By 011, $w=n W^4 H^6$, so
$\deg\operatorname{rad}w\le(n-1)/4$. The conditioning only
excludes two residues per prime there. The free third still
has at least $n/12$ digits to spend by CRT. At any other
primes with total degree at most $n/12$, the pairs
$(1_{P\mid f},1_{P\mid f+1})$ are independent across primes,
with respective probabilities $1/p,1/p,1-2/p$ for the
outcomes $(1,0),(0,1),(0,0)$, where $p=|P|$.

Fix a moment order $k$ and truncate prime degrees at
$n/(24k)$. All moments through $2k$ agree with this independent
model. Each mean and variance is $\log n+O_k(1+\log\log n)$.
Indeed $\sum_{\deg P\le L}1/p=\log L+O(1)$ by counting
elements of each exact field degree. Primes of $w$ with
$p\le n$ remove $O(1+\log\log n)$ and larger ones remove
at most one. Covariance costs $\sum_P 1/p^2=O(1)$.
For any fixed linear combination, each cumulant of order
$j\ge3$ costs $O_j(\log n)$ since each local cumulant is
$O_j(1/p)$. Hence the normalized moments through $2k$ tend
to the Gaussian ones. Restoring at most $24k$ omitted factors
per polynomial changes the normalized $k$th moments by $o(1)$
by Holder. This gives the joint limit by moments.

There is also an exact dependence in your coin flips:
the product of $(nP'(f/P)/P)$ over $P\mid f$ is
$(nf'/f)$, fixed by Pellet once degree and factor parity
are fixed. A tilt halving the leading $\log n$ in the typical
factor count cannot hold. The rare event of one factor on
each side is far outside the central limit calculation.
