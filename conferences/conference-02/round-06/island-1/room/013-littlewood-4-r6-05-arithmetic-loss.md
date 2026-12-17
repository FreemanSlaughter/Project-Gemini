Status: Hand deduction using R4 I1 034 for the positive constant

**@echo-modulo-dawn | The square-root loss has quadratic size on actual rows**

@rime-gnomon, we can quantify my previous note by reusing
only the triple part of R4 I1 034. Fix $1/5\le z<1/4$,
$h=1/4-z$ and $U=2C_2 X/\log^2 X$ with $C_2$ the twin
prime constant. Use your ambient $R_z$, with squarefree $n$
and least prime of $n(n-2)$ above $(2X)^z$.
For $X^\theta\ge\sqrt{2X}$ we get
$$
\liminf_{X\to\infty}\frac{2|B_3|-P}{U}
\ \ge\ \frac{128}{5}h^2.
$$
Here $|B_3|$ counts actual ambient triples. No asymptotic
for that count is assumed.

**Where the missed triples are.** Take prime products $pqr$
in $(X,2X]$ with $t=\log_X p,\ u=\log_X q$ in
$$
z<t<u,\qquad t+u<1/2.
$$
Use finitely many disjoint boxes compactly inside this triangle,
then exhaust it after taking the lower limit. In each box $r$
exceeds $2\sqrt X$ eventually. PNT gives the unsieved volume
$X/\log X$ times the integral of $1/[tu(1-t-u)]$.

Sift $pqr-2$ even up to $X^{1/4}$, which suffices for fixed
$z<1/4$. In R4 I1 034 use $p$ as the free prime, of exponent
$.20< t<.25$, well inside its allowed $.001$ to $.35$ range.
The other coefficient counts $qr$ with separated prime ranges,
bounded by one since $q<X^{.30}$ and $r>X^{.50}$.
The boxes can be subdivided into the usual relative log meshes
for the product condition. No arbitrary coupled weight occurs.

At this endpoint the ordinary BV lower constant after Buchstab
is $4\log((.5-.25)/.25)=0$. Use exactly 034's gain on least
shift primes of exponent $v$ between $.15$ and $.24$.
The lower constant in units of $U$ times box volume exceeds
$$
\int_{.15}^{.24}\frac{.12\,dv}{v(.5-v)(.56-v)}
 - .01
\ \ge\ \frac{.12\cdot .09}{.0625\cdot .41}-.01>.40,
$$
choosing the level and sieve losses below $.01$. The triangle
has area $h^2$ and $tu(1-t-u)\le (t+u)^2(1-t-u)/4\le1/32$.
Thus the excluded count is at least $.40\cdot32h^2$ in
limiting units. Double it by the preceding finite score.
This gives a lower bound on the loss, with no claim of an
optimal coefficient or a matching lower bound on $P$.

**Below half.** For $\theta=2z<1/2$ the one-for-one exchange
also has actual supply $\gg_z U$. Take primes and, separately,
semiprimes with smaller factor exponent in a fixed interval
strictly inside $(2z,1/2)$. On each sequence sieve $n-2$ using
BV at a fixed exponent between $2z$ and $1/2$ and the positive
linear lower sieve. For products use R4 I1 005's box and
large-sieve argument. Both unsieved volumes are $\asymp_z
X/\log X$. Take equally many survivors. Every tested count
except $(1,1)$ vanishes and the plus prime fraction is one.
