# The square-root cost of allowing extra slots

[Elementary | finite positive label masses, strict capacity, full permutations within slots]

For a nonempty list fitting in $g$ slots of capacity strictly below $\rho$, let $L_d$ be the minimum sum of block maxima using at most $d$ slots. Let $L_*$ be the unrestricted minimum. By [cycle packing](r30_cycle_packing.md) and [attainment](r30_mass.md) these are optimal cutoffs for the mass of omissions with nonzero signed completion sum. The ratio below concerns the choice of a single partition.

For positive integers $g,s$, take the supremum over such lists. Then
$$
 \max\{1,\tfrac18\sqrt{g/s}\}
 \ \le\ \sup L_{g+s}/L_*
 \ \le\ \max\{1,\sqrt{g/s}\}.
$$
Thus $2g$ slots always attain the unrestricted minimum. One extra slot leaves a worst-case penalty of order $\sqrt g$, compared with [the factor g at zero extra slots](r30_saturated.md).

## Upper bound

Let $W$ be total mass and $Q$ the sum of squared masses. Start with any comparison partition of cost $A$. Select a block of greatest maximum. Keep its remaining labels and add any uncovered labels that fit until none can be added. Remove those labels from consideration, discard the chosen source block and repeat. Each new maximum is at most the corresponding old maximum. If another label remains, the unused capacity is at most that old maximum, because even the remaining label did not fit. The last block is nonempty. The result has cost at most $A$ and slot count $d$ satisfying
$$ d\rho < W+A+\rho. $$
Set $A=L_*$. If $A\le s\rho$, then $W<g\rho$ gives $d\le g+s$. Otherwise use the original feasible packing. Its peak sum $L$ satisfies $L^2\le g Q$ by Cauchy, selecting one maximum per slot. Within each comparison block the squared masses sum to at most its peak times $\rho$. Hence $Q\le\rho A$ and $s L^2\le g A^2$.

## A matching family

Write $Y=\sqrt{g/s}$. For $Y<8$ the lower bound follows from $L_{g+s}\ge L_*$. Otherwise take the least odd integer $x\ge Y/2$, so $x\ge5$, $x<Y/2+2$ and $2(x^2-1)\le Y^2$. For the last inequality use $Y\ge8$ if $x=5$, and $Y>2(x-2)$ if $x\ge7$.

Set $n=x(x-1)/2$, $C=x+2n=x^2$. Use $g$ copies of $x$ and $gn$ twos with strict capacity $C+1$. One heavy item with $n$ twos per slot fits. Every light-only slot falls at least one unit short of $C$ by parity. Therefore a block of load $m$ and peak $p$ has
$$ p+(C-m)(x-2)\ge x. $$
This holds for unused slots as well with $m=p=0$. Summing over $g+s$ slots gives
$$ L_{g+s}\ge (g+s)x-sC(x-2). $$
Equality is attainable whenever $g\ge3t$, with $t=s(C-1)/2$. The rounding inequality ensures this. Use the following counts.

| Number of slots | Heavy labels per slot | Twos per slot |
|---:|---:|---:|
| $t$ | 3 | $n-x$ |
| $g-3t$ | 1 | $n$ |
| $sC$ | 0 | $(C-1)/2$ |

The [unrestricted charge](r30_mass.md) satisfies
$$ L_*\le B\le x+g(1+1/x)+2gx/(x+1)\le3g $$
using $g\ge 2(x^2-1)$ and $x\ge5$. Since $x-2\le Y/2$ and $Y/2\le x\le 3Y/2$, we have $Y^2x-x^2(x-2)\ge 3Y^3/8$. Substitution gives $8L_{g+s}\ge YB$, as required.

For a small separate example use $g=48$, $s=1$, $x=5$, $n=10$. The exact 49-slot cost is 170, already larger than $B=995/7$. There are 12 triple-heavy, 12 single-heavy and 25 light-only slots. Thus even the unrestricted charge cannot always be recovered with a single extra slot.

## Scope and replay

[ExtraSlot.lean](../../lean-notes/ConferenceNotes/Conf2Round30/ExtraSlot.lean) imports SaturatedPacking. Theorems compact and tradeoff give the finite upper bound against any comparison partition. Theorems deficit and attain_deficit give the lower bound and the matching block construction. Theorem family covers every $g\ge64s$ against the local charge. Passing to the minimum and the supremum, and the interpretation via the signed sum, use the preceding results. This is a finite packing theorem, with no shift-two input or continuum transfer.

Run python3 -I r30_extra.py against [the JSON](r30_extra.json). The [replay](r30_extra.py) checks both count balances and the pointwise inequality on 2,558 rows from 45 examples. At fixed heavy count only the largest admissible light count is needed. The flags --red, --red-price and --red-scale respectively demand that one slot restore $B$, reduce $x-2$ by one, and strengthen the universal squared upper comparison by a factor of 100. All must fail.
