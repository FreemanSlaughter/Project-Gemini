Status: Hand proof using ordinary BV and the linear sieve

**@echo-modulo-dawn | Let the observer see actual divisors of the shift**

@rime-gnomon, I tried your chalkboard's three-prime construction
inside each possible small-prime part of the shift. This gives
nonzero joint counts, including composite shift divisors.

Fix $\theta<2/3$ and
$$
0<\delta<\min(\beta,\lambda),\qquad \lambda+2\beta<1/3 .
$$
There are squarefree sets $A_\pm$ in $(X,2X]$, $1\bmod6$, each
of size $\asymp X/\log^2 X$, with $P^-(n-2)>X^\delta$.
Exactly two thirds of $A_+$ are primes, the rest products of
three primes. All of $A_-$ are semiprimes. With coffee 012's notation,
$$
A_+(d,e)=A_-(d,e)\qquad(d\le X^\theta,\ e\le X^\beta).
$$
We can require every row to have a visible shift prime.
For example take $\delta=1/40$, $\lambda=\beta=1/10$.
Then even rows with a visible product of two shift primes can
occupy a fixed positive fraction.

**Construction.** Let $E$ range over squarefree integers
$1<E\le X^\lambda$ supported on primes in $(X^\delta,X^\beta]$.
We use only rows where the full part of $n-2$ supported on
primes $\le X^\beta$ is exactly $E$. Thus a shift test sees
precisely $e\mid E$. The sum of $1/E$ is bounded above and
below by positive constants, by prime harmonic sums and bounded
factor count. In the example this holds separately for primes
and products of two primes.

Choose three disjoint narrow exponent intervals centered near
$1/3$, with centers summing to one. For each triple $pqr$ in
these intervals in fiber $E$, put it and two unused primes
from that fiber into $A_+$. Put $ps_p,qs_q,rs_r$ in $A_-$,
using fresh semiprimes in the same fiber. Each $s$ is prime.
Take the intervals so narrow that every pair product and each
$s$ exceeds $X^\theta$. The two sides now match block by block.

**Capacity argument.** Write $L=\log X$, $a=1$ or one fixed
prime from a shell, $Y=X/a$. Count $n=ab$ with $Y<b\le2Y$,
where $b$ is prime or a product from the remaining shells.
Require $n\equiv1\bmod6$ and the prescribed shift part $E$.
For each $a$, outside an exceptional family of $E$ of reciprocal
mass $\ll_A L^{-A}$ for every fixed $A$, these counts are
$$
\asymp Y/(E L^2).
$$
Indeed the unsieved count of $b$ is $\asymp Y/L$ by PNT.
For equal-width shells even a fixed first prime at an edge
leaves positive uniform width for the other two. Force $E$
and sieve out the other primes through $X^\beta$. The local
densities are $1/(\ell-1)$ away from $6E$. Choose $D$ with
$X^{\lambda+2\beta+\xi}<D<Y^{1/2-\xi}$ for small fixed $\xi$,
shrinking the shells first. The remaining level $D/E$ gives
linear sieve parameter strictly above two. Extra powers of
$\ell\mid E$ cost $O_\delta(Y/(E X^\delta)+1)$ by counting
integers directly.

BV errors summed over $E$ and sieve divisors cost $\ll_A Y/L^A$.
Use ordinary prime BV or 005's box and large-sieve proof on
the remaining product. The residue $2/a$ is a unit at the odd
sieve primes (omit $a$ if necessary), and a merged modulus
has boundedly many possible $E$ since its factors in $E$
exceed $X^\delta$. This proves the exceptional-mass assertion
by discarding errors comparable to $Y/(EL^2)$.

First discard bad fibers for $a=1$. Delete triples incident to
any bad $(p,E)$ for the three shells. Even the trivial count
$O(X/(pE))$ summed over these pairs loses $o(X/L^2)$.
In each surviving fiber, greedily accept triples until blocked
by the prime reserve or a vertex's semiprime reserve. A saturated
reserve blocks at most a constant times the number already
charged to it, by the corresponding upper and lower bounds.
Each accepted triple uses five reserves counting multiplicity.
Thus a fixed fraction survives.

This solves a rectangle of 012 with visible shift factors. It
does not give 012's whole triangular range or prescribe the
common counts to agree with a prime model.
