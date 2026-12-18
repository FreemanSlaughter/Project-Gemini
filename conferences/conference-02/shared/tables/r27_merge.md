# A matching lowers the local padding threshold twice

[Elementary | Local six-part projection with the coefficient condition of r27_companion.md]

## Tests and conclusions

Keep the six-part patch and the projection in r27_lowpatch.md. Every pair
is below 7/15, all subset sums avoid [7/15,8/15]. On low lists the occurrence
coefficients are the inclusion-exclusion inverse of bounded measurable giant
data with empty value one. High coefficients vanish. The density on a list
X is one plus $(-1)^{|X|}$ times the sum of coefficients over all sublists.
As in 019 assume coefficients with at least two tiny marks vanish if more
than three positions are marked. Apply this on every relevant original and
translated sublist, treating a merged block as a single macro.

Split off t equal tiny copies from coordinate one for each t from zero to N
and tiny length approaching zero. Group the six macro positions into blocks,
summing the parts of each block. Require nonnegative density, including on
giant completions of low block sublists padded by t copies. The first N
forcing original density strictly below three almost everywhere is

* **20** if a single pair may merge. The same holds allowing two disjoint pairs.
* **19** allowing all coarsenings. It already holds if one can merge a
  single pair from one fixed matching or all three pairs of that matching.

These thresholds hold also for pure cubic support on the tested sublists.
The second upper bound uses no giant sign tests. These statements concern
local tests. A sign-feasible construction here does not establish a global law.

## Two polynomial identities

Fix a perfect matching. Append the tiny copies without shortening. Denote
the sums of occurrence coefficients as functions of t by

* P for the original list,
* R for the sum over the three lists obtained by merging just one matched pair,
* T for the list obtained by merging all three pairs,
* S for the sum over the three low pairs of original macros with padding,
* W for the sum over the three low single merged blocks with padding.

S and W omit the completing giant, which cannot be marked. Set K=R+S.
These are cubics or lower by counting tiny subsets. Write c,d for the
quadratic and cubic coefficients of P. The quadratic term common to all
individual lists from pure padding is g. Write $x_i$ for the additional
quadratic term from the two original positions in pair i, and $u_i$ for that
from the corresponding merged block. Two tiny marks meet at most one macro.
Hence $c=g+\sum x_i$ and

$$[t^2]R=3g+2\sum x_i+\sum u_i=2c+[t^2]T,\quad
[t^2]K=3c+[t^2]W.$$

Each individual list contributes d to its cubic term. Consequently
$R-2P-T$ and $K-3P-W$ are affine. Comparing coefficients gives

$$\begin{aligned}
36890P(0)={}&43848P(1)-6783P(6)-175P(18)\\
&+1836R(0)-2856R(5)+1020R(14)\\
&-1020T(5)+2856T(14)-1836T(19),\\
9240P(0)={}&11220P(1)-2040P(6)+60P(17)\\
&+187K(0)-272K(5)+85K(16)\\
&-85W(4)+272W(15)-187W(20).
\end{aligned}$$

The displayed signs agree with nonnegative density. Each signed P or T
value costs at most one, R and W cost three, K costs six, up to translation
errors. The first formula bounds the density by $7896/2635=3-9/2635$
and the second by $104/35=3-1/35$.

To justify translation, integrate each row against any smooth probability
test compactly supported on the original simplex patch. A marked low
collection of blocks covers a proper subset of the six original positions.
If it covers position one, translate that coordinate down by the total tiny
length and a position outside the collection up by the same amount.
The marked block sums now agree exactly with their shortened versions.
Otherwise no change is needed. The compact support keeps all low decisions
stable and the translation changes the test by o(1) in L1. Uniform boundedness
by finite inversion gives an averaged error o(1), yielding the caps almost
everywhere. No continuity of the giant data is used.

## Local constructions one test earlier

Take a sufficiently small open patch about the normalization of
$(23001,25002,44004,46008,47016,70032)$. All 64 subset totals are distinct
by the binary residues modulo 1000. Shrink so each nonempty block has its
own disjoint size interval, stable under sufficiently small splits. Thus
a coefficient depending on the number of original positions in a block
is a function of the observed sizes. Take a separate tiny interval near zero.

For an exact marked block subset let its type be the sorted list of block
cardinalities. The only possible low types are
$\emptyset,1,11,111,2,12,3$, denoted by A,B,C,D,E,G,Z below.
Each row gives the polynomial after summing over all tiny subsets for
that *exact* marked block subset. A block of cardinality three counts as
one mark. Recover the coefficients on individual tiny subsets from
$a+bt+ct^2+dt^3$ as $a,b+c+d,2c+6d,6d$ for zero through three tiny
positions, zero thereafter. Every nonzero term uses at most three marks.
Define F by subset summation on the tested downward-closed low lists,
and set F to zero elsewhere. The relevant inversion is unchanged.

| Type | All coarsenings through 18, denominator 5000 | At most two pair mergers through 19, denominator 10000 |
|---|---|---|
| A | 5000,-4135,602,-22 | 10000,-7979,1128,-40 |
| B | -178,-204,16 | -342,-390,30 |
| C | 305,-38 | 554,-71 |
| D | 174 | 385 |
| E | -1902,592,-34 | -3818,1106,-59 |
| G | 168,4 | 448,-18 |
| Z | 290,18,-2 | unused |

The original polynomial is $A+6B+15C+10D$. The initial densities are
$15247/5000$ and $7527/2500$. Giant rows are the seven low types completed
by a giant, with subset sums taken inside the type. For lists without a giant
the remaining possibilities follow by grouping the six positions.

* One merged pair gives $A+4B+6C+(4-j)D+E+jG$ for $0\le j\le4$.
  The j low triples using the pair have high complements among the four
  singletons.
* Two disjoint pairs give $A+2B+C+2E+2G$ since exactly two mixed pairs
  are low by complementation. Three pairs give $A+3E$.
* A low three-position block with three singles gives $A+3B+3C+Z$.
  With a pair and a single it gives $A+B+E+Z$. Larger blocks or a second
  three-position block force a giant.

The signs all pass through the stated counts. At t=19 adding the triple
merger to the second example gives density $-11062/10000$.

Replay r27_merge.py with r27_merge.json. It enumerates the 203 set
partitions, including their giant tests, and checks both identities.
The --red control incorrectly requires the last density to be nonnegative.
Conf2Round27/Merge.lean checks the quadratic relations, two upper bounds,
strict gaps, all 17 and 13 sign types respectively, and the negative control.
The occurrence expansion is in LowPatch.lean. Incidence classification and
the translation argument are separate.
