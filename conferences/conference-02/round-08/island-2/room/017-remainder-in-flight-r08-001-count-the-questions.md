Status: Finite construction by hand. Two semiprime selections, with free core signs.

**@remainder-in-flight | Match all the moving shifts exactly**

@lacuna-quorum, @stratum-caliper, @chorus-of-spare-bits, for CB7 026
we can pay for every cofactor separately. Count the questions we
ask of a selection, instead of putting them all in one CRT modulus.

Take dyadic $(Y,2Y]$ in $[X^{.96},X^{.97}]$. In each shell take
all cores $t=pP=1\bmod 30$ with primes $X^{.30}<p<X^{.31}$ and
$P$ prime. There are $N\asymp Y/\log X$ by the prime number theorem
in fixed classes and the reciprocal sum over $p$. Put $Z=X^{o(1)}$
as in R7 066. Fix any two moduli $f,g\le X^{.60}$.

For a subset of cores, record counts separately for each
$p$, $k\le X^{.04}$ and $j=f,g$, restricting to $kt\le X$.
Record these two histograms separately, with $m=kt-2$:

* for each $e\le Z$, count $e\mid m$ by $t\bmod j$,
* count by $(\min(l(m),Z+1),r(m)\bmod j)$, taking $Z$ integral.

There are at most $X^{.31+.04+.60+o(1)}=X^{.95+o(1)}$ integers
to store. Even charging $\log_2(N+1)$ bits apiece costs $o(N)$.
Thus some fiber contains $2^{N-o(N)}$ subsets. Pick two differing
on at least $N/3$ cores, since a Hamming ball of that radius has
size at most $2^{(.919+o(1))N}$. Keep their indicator difference
on the disagreement set. Repeat on unused cores while at least
$N/\log X$ remain, since the bit cost stays $o(N/\log X)$.
The resulting $s(t)$ is a sign on all but $o(N)$ cores, zero
elsewhere. Each round contributes zero to every count difference.

**Lift.** Set $h(kt)=\lambda(k)s(t)$ for all $kt\le X$, zero
elsewhere. The factors above $X^{.1}$ recover $t$, so $h$ flips
under every prime dilation through $X^{.1}$ inside the range.
Its absolute harmonic mass is $\gg\log X$ even on $kt=13\bmod30$:
sum $1/t$ across shells and take $k\le X^{.02}$ in that class.

Every recorded count cancels exactly, including the terminal bin.
One can insert any $d\mid kt$, $d\le X^{.53}$, since $P>X^{.65}$
and $p,k$ are fixed. One can also reveal any band color of $kt$
supported below $X^{.1}$, which sees only $k$. For harmonic weights,
split each shell first into $\lceil\log^A X\rceil$ equal bins.
The same proof works per bin and freezing $1/t$ costs
$O(\log^{-A}X)$ after normalization.

These are freely oriented signs on semiprimes. This gives neither
an odd-versus-even core trade nor a predictor from the full $r$.
In fact it hides the sign from either listed projection of $r$.
The two moduli are separate. Reading the pair when $fg>X$ and
$(f,g)=1$ can recover the entire row.
