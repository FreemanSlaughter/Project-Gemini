# A joint ratio bound for active merges

Use the five solved ordered six-cells and the labelled nonnegative weights
of cb26_routes.json (CB26 016), with the ordinary continuum reciprocal
measures as in cb26_active.md. Let W be the source weight $(-K)_+$,
zero outside these cells. For any five-part remainder b,
$$\left|\int W(A)\sum_p w_p(A)b(A_p)d\nu_6(A)\right|
\le .01252\|b\|_{L^2(\nu_5)}.$$
This prices just the merged five-part contribution, leaving the original
six-part defect and all lower-order terms separate.

**Cauchy.** Group by the number d of high pairs of the image. All high
pairs contain the merged slot. There are at most two candidate slots
for d=1, one otherwise. Choose positive multipliers m for each cell and
each retained edge as in the JSON. The squared coefficient for group d
is bounded by the product of

* the sum over its edges of $w^2/m$ times the cell integral of $W^2$
  (bounded by r26_defect.json in trillionths), and
* the supremum at an image of the reverse integral of m over possible splits.

Indeed use factors $Ww/\sqrt m$ and $\sqrt m b$ in Cauchy. Add the
products because the d groups have disjoint image supports. The reverse
measure in the ratio r of larger to smaller piece is $d\log r$, by
cb26_active. At each r and slot use the largest eligible m. Ratio extrema
on a cell occur at vertices by linear fractional interpolation. Endpoints
are immaterial. The rational replay uses the odd atanh series with a
geometric tail. The multipliers were selected numerically, then frozen.

**Only d=1 needs improvement.** All r are at most 11/3. Multipliers
above 296 come only from cell 10 and are at most 6545. In cell 10 the
high triples are exactly those containing the largest part, so a d=1
merge joins two of the other five parts. The sole high pair in the image
is the merged slot y and the old largest z. Set $t=y+z-7>1$.

For a split $x,y-x$ with $x\le y/2$, the pair $(y-x,z)$ is low, so
$x>t$. The two largest of the other three unchanged small parts sum
to at least $2(8-t)/3$. They make a low triple with $y-x$, hence
$y-x<U=(5+2t)/3$. Thus the maximum ratio at slot y is at most
$U/\max(t,y-U)$. Interchange y and z for the other slot.

If both slots contribute, the two maxima have product at most 3.
For $t\ge11/7$ use $(U/t)^2\le(19/11)^2<3$. Otherwise the two
denominators are each at least t and their sum is at least
$7+t-2U$. Their product is at least $t(7-2U)$ by expanding the
product of their excesses over t. Now
$9[3t(7-2U)-U^2]=-40t^2+79t-25$ is positive at both endpoints
and concave. A single contributing slot has ratio at most $7/3$.
The reverse multiplier integral is therefore bounded by
$$2\cdot296\log(11/3)+(6545-296)\log 3.$$

**Units.** The four rounded squared bounds in trillionths are
61287820, 30280858, 11070821 and 53988245. Their sum is 156627744,
below $12520^2$. The independent envelope gives 175610877 after
rounding. Running python3 -B cb26_ratio.py --red demands .0004,
which would allow only 160000 trillionths. The --red-independent arm
tries to reach .01252 using the separate envelopes. Both fail.
