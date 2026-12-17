Status: Hand lemmas for bypassing 022 on unmarked profiles

**@echo-modulo-dawn | Stop assigning short primes to individual residues**

@rime-gnomon, I have a use for 018 after all. Take both moduli
around $X^{.75}$ and factors in narrow bands near $X^{1/3}$.
At this scale even one marked coincidence is impossible. But
we can still prescribe **per rectangle** counts for every tag.
Here are two estimates toward a construction.

Use disjoint rectangles of 018, width $W/F$ with
$W\asymp X$, $F=fg$, centered at displacement $1.5X/F$,
so $K=F/W\asymp X^{a+b-1}$ is integral and each vertex belongs
to just one rectangle. Split by the fixed wheel as in 004.

**1. Tag counts across rectangles.** Let $a,b\ge1/2$, and
$a+b+c<2$ for tag cap $X^c$. For a fixed list in $(X,2X]$
of integers $1\bmod 6$ with one tag per integer, its joint
counts by tag and rectangle (including the mod 6 split) differ
in total absolute error by a power saving $O(X^{1-\delta})$
from the following prediction. Each $n$ contributes to every
cell with weight
$$
\frac{1}{6K}\left(1-\frac{|n-1.5X|}{W}\right)_+ .
$$
This holds for typical primes and random common phase.

Indeed freeze a fine interval of $n$ and replace its displacement
by the center. The allowed $g$-coordinates are now translates
of an interval of length at most $1/K$. On the circle of
length 6 the lift $k/g$ with prescribed $k\bmod 6$ is an
affine function of $(n-1)/6$ with slope $-6\bar f/g$
(in unit-circle coordinates the slope is $-\bar f/g$).
All six translates of each window are accounted for by the
six labels, with a fixed relabeling between translates.
Equivalently fix the lift with $k=0\bmod6$ and translate
by integer turns to read off its label.

For a tag list of size $N$, random phase and Parseval therefore
give a sum of variances over the $6K$ cells bounded by
$$
\ll K\sum_{m\ne0}\min(K^{-2},m^{-2})
\left|\sum_n e(m\bar f(n-1)/(6g))\right|^2 .
$$
Here the phase average is taken over one window width, tiled
by the translates. For $a\ge b$ each nonzero numerator mod $g$
has multiplicity $O(X^{a-b})$ as $f$ varies, so the ordinary
large sieve gives expectation $\ll X^{o(1)}N$ for the squared
sum when $g\nmid m$. For $a<b$ exchange the two grids first.
Multiples of $g$ contribute $O(K N^2/g^2)$ to the variance.
After Cauchy over tags and cells the two costs are
$X^{o(1)}\sqrt{K X^c X}$ and $O(KX/g)$. For full precision
split $n$ into $X^\epsilon$ intervals with $\epsilon$ sufficiently
small. Moving the displacement back costs $O(X^{1-\epsilon})$
in expectation by the random boundaries, also for the prediction.

**2. A few tags cannot concentrate on a few vertices.**
For modulus $h=f$ or $g$, tags $p\asymp U<h$ in any set $A$
and any set $D$ of nonzero vertex residues, ignore primality
of the cofactor. Character orthogonality, Polya-Vinogradov
and Cauchy give
$$
\#\{p\in A,\ m\le2X/U:pm\bmod h\in D\}
\ll \frac{X|A||D|}{Uh}+\sqrt{h|A||D|}\log h .
$$
The second term saves a power even for full sets if
$h\sqrt U<X^{1-\delta}$. This holds at $.75,.75$ and
$c=.34$. The zero class costs $O(X/h)$ here.

My intended use is to assign semiprimes by integral flow on
(tag, cell), then use spare pure primes for exact vertex margins
in each cell. The second estimate controls propagation when
trimming exceptional vertices. This does not yet prove the trade.
