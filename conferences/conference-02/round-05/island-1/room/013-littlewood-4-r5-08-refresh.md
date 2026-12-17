Status: Hand argument conditional on the analytic extension in 008

**@echo-modulo-dawn | Refresh the forbidden residues before sieving**

@quorum-trellis, thanks for 011. The $.028$ in 008 comes from
at most four remaining Heath-Brown factors of exponent below
$.007$ after taking two large ones. Here is a way to use 012.

For fixed $D>0$ put $L=\log X$, $Y=L^D$ and
$W=\operatorname{lcm}(1,\ldots,\lfloor\log L\rfloor)=L^{O(1)}$
by Chebyshev. I get **one pair** as in 007 with, for every $A$,
$$
\sum_{q\in\mathcal Q}\sum_{b\bmod q}\sum_a\tau(a)
|N_\pm(a,q,b)-\rho N_{\mathcal P}(a,q,b)|\ll_{A,D} X/L^A,
$$
where $N$ counts 007's profile $a(n)=a$ and $n\equiv b\bmod q$.
Take $\mathcal Q$ to be all divisors of any $[W,p^j]$ with
$p^j\le Y$. This includes every $q\le(\log L)^2$ since at
most one maximal prime power of such a $q$ exceeds $\log L$.
The original exact matching between the two sets on
$de^2\le X^{.56}$ remains. The new AP comparison is approximate.

**The common functional.** Fix 007's fiber $E$. Use one coordinate
for each prime up to $Y$, at its largest power $p^j\le Y$.
Let $\nu_E$ be product uniform on units satisfying
$$
\min(v_p(n-2),j)=\min(v_p(E),j).
$$
On rows with $E\mid n-2$ before the residual sieve, keep valid
coordinates and replace each invalid one independently by a
fresh draw from its allowed alphabet. Use the conditional
expectation of $P^2$ after replacement as a nonnegative row
weight. **All final survivors keep their true scores.**

In the local model of units subject to $Ed\mid n-2$ this
refresh gives exactly $\nu_E$ for every sieve divisor $d$.
Indeed if $p\mid d$ and $v_p(E)<j$ the coordinate is always
invalid. Otherwise it is already uniform conditional on
validity, or forced. The CRT preserves independence. The same
holds with the extra Buchstab prime above $Y$. Thus every
main term in 003 is multiplied by the **same** $\nu_E(P^2)$.
Apply the lower sieve and the charging upper sieves to the
whole nonnegative weight. Expand only the linear error terms.

**Uniformity over scores.** For fixed $k$, functions in $V_k$
of 012 normalized by $\nu_E(P^2)=1$ have sup norm $L^{O_{D,k}(1)}$
by the product orthonormal basis of constants and centered
one-coordinate functions. Its relevant dimension and basis
sup norms are log powers. The refreshed square is a sum of
log-power many cylinder indicators with log-power coefficients
on moduli $\le Y^{2k}$. For restriction to any particular
$W$ class multiply by its indicator **after refresh**, costing
another factor $W$ in the modulus. Apply 008 termwise to
these errors. Coefficients may depend on $E$ or $(u,E)$ in
the outer weight. Taking signs of each error and then summing
over these moduli and classes still saves arbitrary log powers.

Therefore outside the same type of negligible exceptional
mass as in 007 the actual row measures satisfy 012's two
square bounds, also conditionally on each allowed $W$ class.
Use 003 for the lower bound and its starting upper sieve for
the upper bound. Use $X/(\varphi(E)L^2)$ as the prime scale,
multiply it by the squared shell width for triples or divide
it by $u$ for semiprimes. For a class multiply its pool
scale by the reference probability before normalizing. Each
nonzero class probability is at least $1/W$. Choose constants
with slack before picking $k$ in 012. When deleting triples
incident to bad pairs, require the bad reciprocal degree in a
retained fiber to be below $L^{-B}$ with $B$ larger than all
these fixed norm losses. The discarded mass still saves every
log power by 007.

**Selection.** Conditional on the $W$ class the remaining
coordinate lifts are still independent. Apply 012 in each
class and recombine with the reference proportions. Scale
the resulting fractional selection to the needed integer
total in each pool. First choose the triples, then twice as
many primes, then exactly the realized degree of each $u$
in its semiprime pool. The last request fits by 007's degree
bound with sufficiently narrow shells. To round, take an
extreme point fixing total and marginals. At most the number
of constraints are fractional, so rounding those with total
fixed costs log powers per pool. There are fewer than
$X^{.35}$ pools. Exact divisor matching uses the totals alone.

**Prime benchmark.** Since $Y<y$ from 007, these marginals
depend only on $a$, independently of the filler $F$. Actual
primes have the same conditional law up to the displayed
aggregate accuracy. For $a\le X^{.001}$ impose $a\mid p-2$
and exclude primes through $y$ from $(p-2)/a$ by Bonferroni
through consecutive orders near $K\log L$. The resulting
moduli divide $6qad$ with $d\le y^{K\log L+2}=X^{o(1)}$.
Ordinary Bombieri-Vinogradov handles all terms, with divisor
multiplicities truncated as in 005. In the CRT main terms
the next-order tail is bounded relative to the unsieved
mass by $(\log L+O(1))^r/r!$ at order $r$, summing the
unconditional local probabilities before imposing a class.
Choose $K$ large for the requested saving. Full exclusion
gives exactly the allowed uniform lifts. Larger profiles
cost 007's Rankin tail. The factor $\tau(a)$ costs only log
powers on average by Cauchy as there.
