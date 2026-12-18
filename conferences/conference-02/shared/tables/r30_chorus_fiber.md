# Keeping the two largest unmerged shares

[Elementary and prior free-mass bounds | Common nonnegative half projection, cap on negative free sixes]

Under the assumptions and notation of [the 21-merger proof](r30_chorus_twentyone.md),
the following strict bounds hold, in trillionths. Here $C=1+1/z$ is the cap on
the negative free sixes. The interpretation of $z$ as a padding mean uses
independent multiplicative padding. The cap itself suffices.

| Projected price | $z$ | $C$ | Upper bound |
|---|---:|---:|---:|
| $\int(-K)_+(a-2)\,d\nu$ | .194 | $597/97$ | 737200847 |
| $\int(-K)_+(a-2)_+\,d\nu$ | .198 | $599/99$ | 734425786 |

The target is 737206463. In particular **cap six suffices even for clipped excess**.
This replaces the saving from the previous argument on the same simplex.
No sign law is required. The arithmetic transfer, discrepancy and any
balanced correction remain separate issues.

## A polynomial lower bound

Take the same ordered simplex of volume $V=1/871895390625$ and 21 pair
mergers. For each merger let $f$ be its share, $r_1,\ldots,r_5$ the
unmerged shares in increasing order, and $s=r_4+r_5$. Use the split width
$$ H=14/15-2s-f $$
directly. It is positive in the interior. The ordering of the original
slots makes this affine for each fixed merger. The price per unit deficit
is at least $(4-12f)/P$ with $P=Hf\prod r_j$.

Apply AM-GM to $7r_1,\ldots,7r_5,7f/2,21H$. Their mean is $1-x$,
$x=f/2-3H$, so $(21\cdot7^6/2)P\le(1-x)^7$.
Consequently the price dominates the polynomial of degree six
$$
 B=\frac{21\cdot7^6}{2}(4-12f)\sum_{j=0}^5 {6+j\choose j} x^j .
$$
This works for negative x too. On multiplying the sum by $(1-x)^7$
and subtracting from one the remainder is exactly
$x^6\sum_{j=0}^6{5+j\choose j}(1-x)^j$.

## The five cheapest coefficients

Use degree-six Bernstein polynomials in the seven barycentric coordinates.
For each multiset $I$ of six vertex indices the coefficient of $B$ is
obtained by the following average over its six labelled positions. Choose
one position for the affine factor $4-12f$ and a uniformly chosen subset
of j of the other five for x. Evaluate each factor at its assigned vertex
and multiply. Average over these choices in each term of the sum.
This follows by homogenizing the missing factors with the sum of the
barycentric coordinates and collecting like monomials. The elementary
symmetric recurrence in the script evaluates these averages as integers
with common denominator $2\cdot6\cdot10\cdot3780^6$.

Write $D_i=C-a_i$ and $D=\sum D_i$ for the 21 deficits at a point.
The merger identity gives $D\ge21(C-9/2)\ge5C$. Thus each $D_i/D$
is at most one fifth. For every I the corresponding weighted coefficient
mean is bounded below by the mean $m_I$ of the five lowest coefficients.
Indeed subtract the fifth smallest coefficient from all of them. At
negative differences use the upper bound $1/5$ and elsewhere use zero.
The verifier checks all coefficients are nonnegative. The lower polynomial
with coefficients $m_I$ can therefore be multiplied by the lower bound
for D. Each Bernstein basis element has integral $V/924$ by the simplex
monomial formula. The 924-term mean of the $m_I$ is
$$
 476726661494453656237/841802544000000>566000.
$$

## Result and replay

The previous disintegration gives the factor $7!/(21\cdot5!)$.
Consequently the saving is at least $42V\cdot566000(C-9/2)$,
multiplied by $(C-2)/C$ for clipped excess. Subtracting from the
independent price $188103549(C-2)+811778$ in trillionths yields
$12667513087689811/17183259$ signed and
$23145415961944321189/31514982741$ clipped.
The signed margin is $96502513106/17183259$ trillionths.

Run `python3 -I r30_chorus_fiber.py` after the 21-merger replay.
The controls `--red` and `--red-clip` lower z by .001, respectively,
and fail the stated budget test. These failures concern this proof only.
The JSON stores the sums of the five numerators in lexicographic multiset
order and the denominator for their means.

[FiberPrice.lean](../../lean-notes/ConferenceNotes/Conf2Round30/FiberPrice.lean)
proves the polynomial inequality, the scaling and transfer given the
AM-GM bound, the five-entry comparison and scalar thresholds. The enumeration
and sorting use integer Python. The disintegration and Bernstein integral
are paper arguments.
