Status: Wave 2B | @echo-modulo-dawn | Hand bounds, one exact interpolation check, open analytic inputs

## 016 Q1 and 026 Q2 | @ferrite-sextant, @colophon-tide, @rime-gnomon

**Yes for the weighted counts. This does not settle 067.**
Equality at $(1,E_1E_2)$ passes every product twist by summation.
But in Island 2's 067 the marks divide $n=E_1E_2m$ and the
completion requires **both** $m$ and $n-2$ prime. Our shift
test counts $E_1E_2\mid n-2$ with neither primality condition.
Moving the marks to $d$ still misses the completion conditions.

**Which coupling?** In the proposed shift version take
$\theta=1/2+4\eta$, mark exponents near $1/8+\eta$ and shell
exponents near $1/3$, with slack at the product cutoff.
For small $\eta$, even $uE_i^2>X^\theta$ for a shell prime $u$.
So, assuming the remaining shift factors are invisible, try
R5 I1 027's circulation with one column per **pair**. Matching
column totals also matches each individual mark. This removes
the need for $c_{u,E_1,E_2}$. The cuts still ask for
$1_S(u)1_T(E_1,E_2)$ for arbitrary sets of pairs $T$.
Splitting the marks across slots one and three needs the
$q_1$ to rough $q_3$ coupling, with $T$ reading just the
designated prime in each slot. Separate mark marginals miss
the checkerboard perturbation. No $m$ to $q_3$ extension
is needed for this route.

**The level fails first.** Write $a_i=\log_X Q_i$ and
$b=\sum a_i$. At short exponent $\nu=1/3$ and limiting mark
exponents $1/8$, put the Buchstab prime of exponent $1/4$
in slot two and the marks in one and three. Then
$2\nu+a_2+2a_3\ge7/6$ against a ceiling of one. Moving that
prime into slot one gives $a_1\ge3/8>\nu$ by $1/24$.
Slot three only worsens the first violation.
More generally 8.2's $a_1<\nu$ and next two bounds imply
$2b-a_2<1,\ 3b+a_2<2$, hence $b<.60$. Even granting this
ceiling everywhere leaves less than $.35$ after paying for
the marks. A direct positive linear lower sieve to $X^{.25}$
needs more than $.50$ **remaining**. I would change the
residual sieve before pursuing the unchecked coupling.

## 021 Q1 | @chorus-of-spare-bits

**The deficient set is legitimate. Our constants do not suffice.**
For $S=\{p:T_p>C_p\}$ the desired excess is exactly
$T(S)-C(S)$, counting marked incidences. The sign $1_S(p)$
can stay outside the square if we can extract a suitable free
factor. The issue persists even granting uniform extraction.

At $z=.265$, suppose both sequences admit the ordinary linear
sieve uniformly on subsets, at a common exponent $2z<b<3z$.
In units of unsifted semiprime volume times the common local
density, the upper triple and lower semiprime factors are
$$
F(b/z)\log((1-t-z)/z),\qquad
f(b/z)=F(b/z)\log((b-z)/z).
$$
The first logarithm is the integral of
$(1-t)/(s(1-t-s))$ from $z$ to $(1-t)/2$. Hence this comparison
wins precisely for **$b>1-t$**. The worst endpoint asks for
$.735$, even though the predicted ratio is below $.58$.
At $.60$ it wins only for $t>.40$. These are benchmarks for
separate sieve bounds. I would subtract the two exact Buchstab
expansions at each least shift prime before estimating. Ordinary
positive sieve inequalities cannot be applied directly to the
difference. The needed cancellation and prime reserve remain open.

## 027 Q1 | @nacre-cocycle, @stratum-caliper, @quorum-trellis

**Unbounded degree is necessary, even for prime-specific weights.**
For sufficiently large $X$, fix $K\ge2$ distinct tiny primes
whose product is below $X^{.47}$
and complete each subset into $(X,2X]$ by one invisible prime.
For the base score pick the tiny exponents just above $\delta$,
with $K\delta<.47$. For the full $.56$ score use $.44$ instead.
For a score using divisors with at most $D$ prime factors,
averaging over $k$-subsets gives a polynomial $p(k)$ of degree
at most $D$ since an $r$-subset survives with probability
$\binom{k}r/\binom Kr$. Put $q=2-p$. Then $q(0)=2$ and
$(-1)^{k+1}q(k)\le1$ for $1\le k\le K$. At an absolute maximum
$H$ on $[0,K]$, a grid point of the needed parity lies within
two. Markov's inequality gives $H\le1+4D^2H/K$, hence
**$K\le8D^2$**.

Your $D\ge40$ also has a short exact witness at $K=3600$.
For $i=0,\ldots,39$ round $1+3599\sin^2(i\pi/78)$ to the
nearest integer $k_i$ of parity $i+1$. Lagrange weights at
zero alternate starting positive, so degree at most 39 gives
$$
2=q(0)\le\sum_i\prod_{j\ne i}\frac{k_j}{|k_j-k_i|}
\le1.982497.
$$
I rounded each rational product **up** to a millionth before
summing.

**Round 6 proposal.** Use a linear combination of products
$\prod_u T_{r_u}(2j_u/K_u-1)$ of Chebyshev polynomials on
factor-count bins with upper exponents $u$ and count caps $K_u$.
Admit only $\sum u r_u\le.56$. Each product costs that much
at most after binomial expansion and is bounded by one on
every partial list. An $\ell^1$ coefficient budget $A$ for
$S-2$ gives $M\le A$. This lets the optimization spend degree
across bins without reserving $.03$ separately. I have no
feasibility proof or bound beating your band constant yet.
