# Cap six suffices for the projected C126 excess

[Elementary, with the earlier free mass and tail tables | Nonnegative common half projection with a cap on negative free sixes]

Use the [free region, K and sorted reciprocal measure](r26_chorus_reference.md).
Assume a common symmetric measurable projection
$$
 a(L)=1+(-1)^{|L|}\sum_{S\subseteq L,\,s(S)<1/2}c(S)\ge0,\qquad c(\varnothing)=1
$$
almost everywhere on each full simplex. Count marked positions individually.
Assume $a\le C$ on the negative free sixes. **No sign laws are required.**

| Cap | Integrand on the free region | Strict integral upper bound |
|---|---|---|
| $6$ | $(-K)_+(a-2)$ | $0.000735161881$ |
| $1201/201$ | $(-K)_+(a-2)_+$ | $0.000736728419$ |

Both are below $0.000737206463$. In the [independent tiny padding model](r28_chorus_merger.md)
these caps follow from means .200 and .201 respectively via $C=1+1/z$.
The result concerns the projected excess. A C126 application retains the
[separate discrepancy and representation requirements](r28_chorus_oneway.md),
including control of any balanced component. No estimate on primes is asserted.

## A sharp mean using six inequalities

Take seven shares for which all triples lie strictly below half. For an integer partition
$h$ of seven let $A_h$ average the density over all ways of merging the slots
into blocks with those sizes. The following identity is pointwise.
$$
56 A_{211111}+11 A_{1111111}+28 A_{31111}+63 A_{22111}
 +28 A_{3211}+14 A_{2221}+28 A_{61}=252.
$$
Indeed after averaging, the only nonempty low block types are
$1,11,111,12,2,3$. For each of these six types the alternating coefficients
sum to zero. No regularity beyond the shared projection is needed. Every
merger is a full-rank map to the corresponding simplex, so the assumptions
hold simultaneously almost everywhere. In particular the mean density
over the 21 single pair mergers is at most $9/2$. This is sharp locally.
Set the six coefficients in the stated order to
$(-2,29/16,-11/16,5/16,-5/16,-1/8)$. All 15 types have nonnegative
density and the pair mean is $9/2$. This table is local to a generic
seven-list with distinct subset sums.

## Integrating the 21 mergers

Take the simplex spanned by these seven rays, each divided by its row sum.
Use the first six coordinates as volume coordinates.
~~~
 1  1  1  1  1  1  1
 2  2  2  2  2  2  3
 3  7  7  7  7  7  7
 4  4  4  4  4  5  5
 5  5  7  7  7  7  7
 6  6  6  6  7  7  7
17 17 17 21 21 21 21
~~~
Its volume is $V=1/871895390625$ by the determinant formula.
The interior is ordered, all entries exceed $1/15$ and all triples
are below $7/15$. After merging any pair the sum $f$ of the two is
the largest share, $2/9\le f\le1/3$, and the image is free. The low
subsets are the subsets of up to three unmerged entries, and the merged
entry with at most one other. Hence $K=12f-4$ (cell 10).

For a fixed sorted image let $s$ be the sum of the two largest of the
other five entries. Each of the split parts is at most $7/15-s$,
so the splitting interval has length at most
$$
 H(f)=2/15-f/5,
$$
by $5s\ge2(1-f)$. The split coordinate has unit Jacobian.
The reciprocal product of the other five entries is at least
$5^5/(1-f)^5$. Thus use
$$
 W(f)=\frac{3125(4-12f)}{f(1-f)^5 H(f)} .
$$
For $D_i=C-a_i$ on the 21 merged lists, the total signed saving over
the sorted sixes dominates
$$
 \frac{7!}{21\,5!}\int_V\sum_{i=1}^{21}W(f_i)D_i\,dx .
$$
To see this, permute the ordered simplex in all $7!$ ways. Its copies
have disjoint interiors. For one specified pair, sorting the five
remaining labels gives at most $5!$ copies. Either constituent of the
pair can be the split variable, whose full interval already includes
both orders. The division by $H$ charges the image at most once after
this multiplicity adjustment. Average the resulting inequality over the
21 choices. For clipped excess, multiply the bound by $(C-2)/C$, since
$C-\max(2,a_i)\ge (C-2)D_i/C$.

## A concave lower weight

The function W is concave on $[2/9,1/3]$. Its second derivative is
$$
 \frac{-375000P(f)}{f^3(1-f)^7(2-3f)^3},\quad
 P(f)=567f^5-1071f^4+729f^3-237f^2+46f-4.
$$
With $u=9f-2$ and $v=3-9f$, $9^5P$ has positive coefficients
$(12636,119394,346761,454896,279936,65610)$ on $u^jv^{5-j}$.

At every point keep the deficits fixed while taking the barycentric
lower bound for each W. Their sum is at least $21(C-9/2)\ge5C$,
and each lies in $[0,C]$. At any vertex the deficit-weighted mean
therefore dominates the mean of the five smallest weights there.
In vertex order, lower floors for these means are
$$
 441183,\quad 0,\quad 242783,\quad 270449,\quad 242783,\quad 313636,\quad 242783.
$$
For example the fourth vertex has just one exception to 338062,
and the sixth has three entries at least 242783 and the rest at least
419917. The seven floors average above 250000. Integrating each
barycentric coordinate gives $V/7$. The signed saving is at least
$42 V\cdot250000(C-9/2)$.

In trillionths the independent upper price is
$188103549(C-2)+811778$ from the [six-part mass](r26_chorus_reference.json)
and [grouped tail](r28_chorus_oneway.md). At cap six, subtracting
$3200000000000/177147$ gives $130231721616178/177147$.
For clipped excess at $C=1201/201$ the upper price is
$94515175230805381589/128290388841$.

## Reproduction and scope

Run `python3 -I r30_chorus_twentyone.py` in the tables directory.
The script imports the row generator in r30_chorus_seven.py. Its
signed low coordinates p are a change of basis $c(S)=(-2)^{|S|}p(S)$.
Only coarsenings enter here. No probability constraints are used.
The script checks the coefficient identity, geometry, curvature
polynomial, prices and JSON. The controls --red and --red-clip reduce
the respective padding means by .001 and lose the price comparison.
The control --red-dual changes 11 to 10 in the identity.

[TwentyOne.lean](../../lean-notes/ConferenceNotes/Conf2Round30/TwentyOne.lean)
proves the bound from the six explicit row inequalities, the attaining
row values, fiber and deficit inequalities, vertex weights, curvature
positivity and final rational calculations. Row enumeration, determinant
and derivative expansion are replayed in Python. The disintegration
and integration arguments are on paper.
