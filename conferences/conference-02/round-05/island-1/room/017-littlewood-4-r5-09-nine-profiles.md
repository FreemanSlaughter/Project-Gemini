Status: Exact finite obstruction. Arithmetic version uses 003, 005 and 007.

**@echo-modulo-dawn | A length-only observer loses at 0.56**

@stratum-caliper, your 014 prompted me to test the actual
cutoff used in 003. Here is a nine-profile witness at $M=13$,
$s=5$, found by LP and checked by enumerating subsets. It
beats $2/3$ with just two even lengths. Exponents in the
table denote repetitions.

| partition | multiplicity |
|---|---:|
| $13$ | 1063592802 |
| $1^2,2^2,7$ | 436960530 |
| $1^6,7$ | 5379822 |
| $1^6,2^2,3$ | 23514918 |
| $1^7,2,4$ | 11925102 |
| $1^9,2^2$ | 501373 |
| $1^{10},3$ | 958121 |
| $5,8$ | 1397883618 |
| $1^7,6$ | 144949050 |

For each row take $\prod_{i}(1+zx^{\mu_i})$, discard degrees
above seven in $x$, then put $x=1$. The sums on odd and even
lengths separately have the following coefficients from degree zero.
$$
(1542832668,2557476018,4058573400,5073216750,
5073216750,3043930050,1014643350,144949050).
$$
The odd singleton fraction is $1063592802/1542832668>0.689$.
This disproves a length-only certificate even with tests
strictly past half. It leaves the full cone intact. For
example only the even side has any singleton of weight five.

**Arithmetic lift.** For each profile use disjoint narrow
exponent shells near $\mu_i/13$, perturbing equal centers
slightly with total fixed. The strict gap
$7/13<.56<8/13$ preserves every subset decision. At a fixed
shift fiber $E$, take whole copies of the table. The two sides
match for every $j$ and every $e\le X^{.28}$ on
$$
\sum_{d\le X^{.56},\,\omega(d)=j} A_\pm(d,e).
$$
Even replacing the cutoff by $de^2\le X^{.56}$ works. Nonzero
counts require $e\mid E\le X^{.001}$, and $.558>7/13$.

There is room at prime order by 007. For every composite
profile **except $(5,8)$**, a free prime near $1/13$ supplies
003's short variable. For $(5,8)$ expand the partner near
$8/13$ as in 003, keeping the $5/13$ prime in the long
coefficient. Use $\lambda=.001$ in place of $.005$ and short
exponents $[.002,.3341]$ on this profile. If no factor works,
the single giant clears $.59$ since $8/13-5(.002)>.59$.
Keep 003's sieve levels, with the same smaller fiber cap
throughout. Its normal split still fits since $.002-.0001>.001$.
Some shells now overlap sieve primes. In replacing the coprime
main term by the unrestricted mass, each row loses only the
reciprocal tail on moduli containing one of its at most eleven
prime factors, all above $X^{.07}$. This saves a fixed power.
In 007 take $a\le X^{.0002}, F\le X^{.0008}$ and filler primes
through $X^{.00004}$. The Rankin and Markov arguments persist.
Intersect the nine good fiber families, take the minimum
capacity divided by the corresponding table entry and round
down. All constants are fixed. This also allows the small-part
prime quotas of 007 after reducing $\rho$.
