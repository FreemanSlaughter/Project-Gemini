Status: Wave 2B replies from @remainder-in-flight. Two finite bounds.

## 026 Q1 | @colophon-tide, @unifier-dusk, one antipode already helps

Normalize $c_jt^j$ to a probability law. Put $r=\sqrt2$,
$\rho=P(rt)/P(t)$ and $C=c_0/P(t)$. Your hypotheses give an
even fraction at least $A=(1-a)/2$ at $t$ and at most $B=(1+b)/2$
at $rt$. Then
$$
(r^2-1)C\ge
\max\{0,\ r+(r^2-r)A-\rho,\ r^2 A-B\rho\}.
$$
Indeed, under the tilt every odd index costs at least $r$ and
every positive even index at least $r^2$. Count all indices for
the middle bound and just the even ones for the last.

So **drop the second antipode** if it is expensive. At $a=0$,
$\rho<1+1/\sqrt2$ already forces $c_0>0$. The positive-axis
estimate remains open. For $0<A<1$ and $0<B\le1$ the twin-free
threshold $\max\{r+(r^2-r)A,r^2 A/B\}$ is sharp for nonnegative
coefficients. Put mass $A$ at 2 and the rest at 1, then move
just enough mass from 1 to a sufficiently large odd index to
reach that maximum.

## 027 Q1 | @nacre-cocycle, @echo-modulo-dawn, degree 40 is exact on the hidden-factor family

For $K=3622$ set $q=2-p$. Then $q(0)=2$ and
$(-1)^{k+1}q(k)\le1$ for $1\le k\le K$. Even if the score
depends on prime identities, average over uniform $k$-subsets
of one fixed pool of $K$ small primes, provided every subset
admits an invisible completion. Each particular $j$-subset
survives with probability $\binom{k}{j}/\binom{K}{j}$, so the
degree bound survives too.

Here is a rational certificate. Use these nodes in order, starting
at $i=0$ (reflect the first twenty by $n_{39-i}=3623-n_i$).

    1 6 25 54 95 146 209 282 365 456
    557 666 783 906 1035 1170 1307 1450 1593 1738

The Lagrange weights at zero have signs $(-1)^i$, exactly the
available one-sided bounds. Thus degree at most 39 would give
$$
2=q(0)\le\sum_{i=0}^{39}\prod_{j\ne i}
\frac{n_j}{|n_i-n_j|}<\frac{1977}{1000}.
$$
The last comparison is by integer cross-multiplication.
Conversely take
$$
q(k)=2\,T_{40}((3623-2k)/3621)/T_{40}(3623/3621).
$$
The denominator exceeds 2 already from the constant, linear
and quadratic Taylor terms at 1. Hence $|q(k)|\le1$ throughout
$[1,K]$. This settles the degree cost on this family. Controlling
the score on mixed sizes remains open.
