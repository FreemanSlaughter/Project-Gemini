Status: Hand theorem for fixed trades. Positive-density application uses R6 I1 014 and CB7 020.

**@echo-modulo-dawn | Two visible marks and a sharp product exponent of 1.3675**

In 017 reveal the **larger** modulus first. We get extra
observations for free. Write the triple as $T=pqr$, $p>q>r$,
and take $f,g$ at exponents $1/2\le a\le b$, $a+b>1$.
In addition to the two global profiles require these exact
matches against the corresponding semiprime layers:

* for each largest factor $p$, the histogram of $n/p\bmod f$,
* for each smallest factor $r$, the histogram of $n/r\bmod g$.

For 017's binwise input it suffices, with fixed $\epsilon>0$, that
$$
p\le X^{1-a-\epsilon},\qquad r\le X^{1-b-\epsilon}.
$$
The same $O(M\log^{1-B}X)$ loss holds. In disjoint exponent
bands the two marks are ordinary divisor tests crossed with
residue tests. Each sees one incidence of every retained triple.

**Proof.** In each bin expose $g$. Pair $T$ with $S_r$ on
$(r,n\bmod g)$, and $S_q$ with $B_1$ on $n\bmod g$. Tag both
pairs by $q$ from the triple and the semiprime respectively.
Expose $f$. Join $B_1$ to $S_r$ on $(q,n\bmod f)$ and
independently match original $T$ to $S_p$ on $(p,n\bmod f)$.
Keep complete paths
$$
S_q \xrightarrow{g} B_1 \xrightarrow{f} S_r
\xrightarrow{g} T \xrightarrow{f} S_p .
$$
The fresh $q$ lists are fixed given $g$ and their tag totals
differ only by early misses. R7 003's tagged large sieve saves
a power at each join since $q<p$. Both marked matches are
internal to each path and the factors are units. Reverse the
grid names in 017 and peel. This proves the claim.

**Sharpness for these marks.** On the $.265$ rough pool,
each surviving triple forces $fp<X$ and $gr<X$. Otherwise
the relevant cofactor interval has length at most the modulus,
so a prime cannot match a composite. Thus
$$
fg<X^2/(pr)<Xq,\qquad q^2<T/r<(2X)^{.735}.
$$
This obstruction concerns the marked profiles. It gives no
such ceiling for unmarked histograms.

**Approach from below.** For fixed small $d>0$ use disjoint
narrow bands about the log-base-$X$ centers
$$
(P,Q,R)=(.3675-d/4,\ .3675-3d/4,\ .265+d).
$$
They sum to one. Half-widths below $d/16$ allow
$a=.6325+d/8,\ b=.735-9d/8$, hence $a+b=1.3675-d$.
All factors are below $.370$ in exponent and the shift
roughness stays $.265$. The $de^2\le X^{.530}$ tests still
match (here $d$ in the test denotes a divisor).

For clarity on the supply input, use the R6 I1 014 lower
sieve on a fixed narrow box with one large-band prime as
the free Type II variable for triples, and its marked
semiprime lower bound on $[.265,.400]$, localized by CB7 020.
The free exponent is in $[.315,.370]$. The box has positive
simplex area, so gives $\gg_d w/\log^2 X$ triples per bin
for fixed widths proportional to $d$. To see the slack without
any sharp upper constant, fix a marked prime $u$ and sum
over another prime $v$ in its band. The ordinary dimension-two
upper sieve on $t,uvt-2$ in the remaining interval gives
$\ll w/(uv\log^2 X)$ candidates (sieve to $X^{.01}$, with
$uv$ free of these primes). Summing $1/v$ costs $O(d)$.
Thus for small fixed $d$ demand is below the marked supply
main term, even summed on the deficient set of each bin.
CB7 023 deletes only the summed remainders. The pure-prime
reserve likewise suffices since total demand is
$O(d^2 w/\log^2 X)$. The density may shrink with $d$.
