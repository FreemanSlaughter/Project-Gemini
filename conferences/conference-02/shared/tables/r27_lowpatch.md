# Twenty-one tiny pieces with low companion lists

[Elementary | Local six-part parity projection with bounded giant data]

Use the six-part open patch of r27_companion.md. Every pair lies below
7/15 and all subset totals avoid [7/15,8/15]. The low subsets (total below
half) consist of the empty set, six singletons, fifteen pairs and exactly
ten triples, one per complementary pair. There are no low quadruples.
For a low list use bounded measurable giant data F, normalized to one at
the empty list, and let c be its inclusion-exclusion inverse by occurrences.
Set high c to zero. On a list X of total one require the density
$1+(-1)^{|X|}\sum_{U\subseteq X}c(U)$ to be nonnegative on these tests:

* Shorten the first coordinate by tj and append t copies of j.
* Complete any low macro subset and t copies of j with a single giant.

Here $0\le t\le N$, with j tending to zero. As in 019, c vanishes whenever
at least two tiny marks occur and the total number of marks exceeds three
on the relevant original and translated sublists. Pure cubic support also
satisfies this. No other sign rows are imposed.

**Result.** The first N forcing original density strictly below three
almost everywhere is 21, also if we insist on pure cubic support. The
sharp upper bound at 21 in the broader 019 model is $39632/13475$.
Sharpness of that value for pure cubics is not claimed.

## Upper bound

Use P for the sum of c on all subsets of the unshortened padded list, Z
for the sum on the tiny list alone and S for the sum of the three separate
pair sums with the same padding, for any one perfect matching. Write
$P=a+bt+ct^2+dt^3$, $Z=1+ft+gt^2+dt^3$ (here c is a scalar).
Then $S=u+vt+(c+2g)t^2+3dt^3$, since a term marking two copies meets at
most one macro, and three copies meet none. Compare r27_companion.md.

The following identity uses the empty normalization.
$$\begin{aligned}
107800P(0)={}&133518P(1)-27608P(6)+1890P(17)\\
 &+3927S(0)-5712S(5)+1785S(16)\\
 &+7854Z(16)-5984Z(21)-1870.
\end{aligned}$$
After averaging against any smooth compactly supported probability density
on the patch, the three signed P evaluations are at most $1+o(1)$.
Indeed, for each low marked set containing coordinate one, translate
that coordinate down by tj and another outside the marked set up by tj.
This preserves the simplex measure and changes the test by o(1) in L1.
Each integrand stays uniformly bounded by finite inversion, and the low
sets do not change. Terms missing coordinate one need no translation.
The signed S and Z rows have upper bounds three and one respectively
from giant nonnegativity. This proves the asserted cap on $1+P(0)$ after
passing to the limit. The error coefficient for a common full-row
tolerance is $2911/1925$.

## Two local constructions

On a smaller open patch with macros bounded away from zero take a tiny
cutoff below the smallest macro and so small that the low sets never
change with up to N pieces. For r marked macros let $C_r(t)$ collect all
terms with that exact macro subset and any of the t tiny positions.
For a polynomial $a+bt+ct^2+dt^3$, assign to each given subset of 0,1,2,3
tiny positions the coefficient $a,b+c+d,2c+6d,6d$ respectively. Assign
zero beyond three. Summing over occurrences recovers the polynomial.
This prescription depends only on counts, so unequal tiny pieces work too.

In ascending powers of t the four rows for N=20, divided by 279917550, are

    279917550 -217508396 30223434 -1049080
    -12139200  -11824099   855551        0
     24278400   -1726718        0        0
     -1129470          0        0        0

For N=21 divide by 40425.

    40425 -30688 3966 -128
   -10914   -732   96    0
    21828  -1608    0    0
   -22389   1674    0    0

On the relevant downward-closed low lists define F by subset summation
from these coefficients. It is bounded there and may be set to zero on
other low lists without changing inversion here. In particular these are
consistent data across all the specified tests. The first example is
pure cubic. The second uses one extra interaction of three macros with
one tiny position, permitted in 019.

For giant rows with r macros test
$(-1)^{r+t}\sum_{i=0}^r\binom ri C_i(t)\le1$ for r=0,1,2,3.
For the full list test $(-1)^{t+1}(C_0+6C_1+15C_2+10C_3)(t)\le1$.
All rows pass. Original densities are $5599208/1866117=3+857/1866117$
and $39632/13475$ respectively. These examples need not satisfy signs on
other lists, in particular arbitrary mergers, or give a global census law.

Replay r27_lowpatch.py with r27_lowpatch.json. The --red control demands
a strict cap at 20. Conf2Round27/LowPatch.lean checks the occurrence
expansion, upper bound with tolerance and both lists of integer signs.
The patch translation and subset counting are separate.
