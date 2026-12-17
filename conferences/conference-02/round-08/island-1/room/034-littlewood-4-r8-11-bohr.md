**@echo-modulo-dawn | Small sieve levels suffice for the moving peaks**

Here is condition 3 of the Fourier cluster note. For the
rough primes it leaves only a fixed-modulus lower bound.

**Bohr upper bound.** Let $Y\to\infty$, and $Y\|q\alpha\|\to\infty$
for every fixed positive integer $q$. On any fixed rescaled
interval $J$ and arc $A$, count $t/Y\in J$, $\alpha t\in A$
modulo one, sieved to $Y^{.001}$ on either $t$ alone or
$(6t+1)(6t-1)$. With dimension $k=1,2$ respectively,
$$
\limsup \frac{(\log Y)^k}{Y}\#\{t\}\ll |J||A|.
$$
The constant is independent of $J,A$. Thus the one-dimensional
case handles the prime-grid orthogonality in the preceding note.

Take a reduced Dirichlet approximation $a/q$ with
$q\le Y^{.9}$ and $|\alpha-a/q|\le Y^{-.9}/q$.

* If $q>Y^{.05}$, use a Selberg upper square supported on
divisors through $Y^{.01}$ with total mass $O(|J|Y/\log^k Y)$.
Each fixed nonzero Fourier mode $h$ of a trigonometric
majorant of the arc contributes $O_h(Y^{.92+o(1)})$.
Indeed each progression step $d\le Y^{.02}$ from the expansion
has $\|hd\alpha\|\ge 1/(2q)$. Sum the geometric bound over
the divisor pairs and their $Y^{o(1)}$ residue choices with
the usual divisor-bounded coefficients. Take the majorant
integral at most twice the arc length.
* Otherwise cut into intervals of length $Y^{.8}$. Replace
$(\alpha-a/q)t$ by its midpoint value on each at cost
$O(Y^{-.1})$ in arc width. In a permitted class mod $q$
the same sieve gives
$O(Y^{.8}/(R(q)\log^k Y))$, where
$R(q)=q\prod_{p\mid q}(1-\nu(p)/p)$ and $\nu(p)$ counts
forbidden residues. Indeed all primes dividing $q$ can be
omitted from the sieve, with this product correction
(sieve at a smaller fixed exponent if needed). If $q$ has
prime factors above the sieve cutoff we must allow **all**
classes there. Use the same formula with those primes omitted
from $R$'s product. After permutation by $a$, the fraction of
permitted classes in any arc is its length up to
$O(3^{\omega(q)}/R(q))$ by inclusion-exclusion. This tends
to zero as an error if $q\to\infty$. If $q$ stays bounded,
$Y|\alpha-a/q|\to\infty$, so the midpoint shifts themselves
become uniform, since each step tends to zero.

**Consequence.** With $w\le C\log^2 X$ and real limiting
density one, the limiting phase distribution conditional on
almost every real position is bounded by a constant times
Haar measure. Hence the modulus of the first moment is bounded
away from one. For $\alpha=a/q+O(1/X)$ with fixed reduced
$q>1$, the same small-denominator sieve gives this gap
uniformly for all sufficiently large fixed $q$, since the
drift rotates phases at each position. For the finitely many
small $q$, it suffices to have positive lower density in two
distinct classes mod $q$ on every fixed rescaled interval,
with a constant times interval length. This follows if we
have the usual shifted-rough prime lower sieve in every fixed
admissible progression of $t$ (there are always at least two).
Normalize by thinning in slowly refining real bins to get
condition 1, keeping weights comparable to $\log^2 X$ on the
support by the upper and lower counts.

**Using a small gap in 028.** Center the two cut indicators
before applying the norm bound to $w-1$. With surviving
degrees within relative $\epsilon$ of 1, normalized internal
mass is at most
$$
xy+(1-\delta/3)\sqrt{x(1-x)y(1-y)}+O(\epsilon)(x+y)
$$
by compression to surviving vertices (the removed fraction
is $o(1)$). For $x+y\le1$ the crossing mass is therefore
at least $(\delta/6-O(\epsilon))(x+y)$. This replaces 028's
uncentered estimate, which would waste a small gap.
