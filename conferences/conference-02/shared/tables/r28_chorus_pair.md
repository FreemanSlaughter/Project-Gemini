# Two completions of the same four entries

[Elementary rational LP and convex integration | Shared half projection on six-part lists and their coarsenings]

The independent bounds of [037](r28_chorus_merger.md) lose **at least 7433180 trillionths** on the signed negative six-part excess once cells 4 and 9 use a common low table. The familiar 255 pair gives a different answer. One can maximize its first density with the second exactly zero. These are local certificates and a reduction in the independent integral bound. They do not exclude global escape by themselves.

## Shared variables

Take two lists sharing four entries with their final pairs of equal total. Form the 203 partitions of each and use the density rows and optional low sign atoms of 037. A block key consists of its mask among the first four and its share of the last pair. There are six possible shares, namely nothing, everything, or one of the four individually labelled ends. Identify c (or p for sign rows) for each equal multiset of keys. The resulting test imposes all shared rows on the common four entries, including those joined to the whole pair. In the exact-length variant identify every equal numerical block sum, including accidental coincidences.

The following are sharp for these tests. Each pair in the last column is a feasible optimizer, with a matching upper certificate in the JSON. Densities are denoted by the same letters as the lists. The lengths in each pair are divided by their common total.
$$
A=(23,25,44,46,47,70),\quad B=(23,25,44,46,24,93),
$$
$$
C=(148,160,185,347,324,337),\quad D=(148,160,185,347,146,515).
$$

| Test with low signs unless specified | Maximum | Attained at |
|---|---:|---:|
| $A-B$ | $588/83$ | $(588/83,0)$ |
| $A-B$, exact lengths | $1991/310$ | $(1991/310,0)$ |
| $A$, exact lengths | $1991/310$ | $(1991/310,13/5)$ |
| $A+B$ | $364/29$ | $(204/29,160/29)$ |
| $C+D$ | $1386/103$ | $(728/103,658/103)$ |
| $C+D$, positivity alone | $1054/35$ | $(12,634/35)$ |

The first A value is already the separate maximum on cell 1. Thus no positive penalty on B lowers that value. The exact-length test concerns the isolated numerical configuration if densities are evaluated there. The labelled test is the one applicable almost everywhere. Taking low sign laws here requires only the finite marked block collections used in the two tests. The full all-arity assumptions of the exact-half theorem are unnecessary.

For the upper certificates, add the supplied nonnegative multiples of all density and atom rows to the objective. The constant equals the claimed maximum. The variable coefficients vanish when free and are nonpositive on nonnegative variables. For a generic pair within the stated masks the supplied primal is consistent because equality of marked block sums across lists occurs only on the prescribed coincidences outside finitely many hyperplanes.

## A translated overlap

Write x for sorted normalized coordinates in cell 4, indexed from 1 to 6. Take $t=19/150$ and
$$y=(x_5-t,x_1,x_2,x_3,x_6,x_4+t).$$
Clip to sorted y in cell 9, and require both K values negative. Use x in order $(1,2,3,6,5,4)$ and y in order $(2,3,4,5,1,6)$ to obtain exactly the low masks C and D. The common four are $x_1,x_2,x_3,x_6$. The map is injective with absolute Jacobian one on the normalized simplex, so constraints valid almost everywhere hold simultaneously. Every merger also has full rank onto its own simplex. The verifier starts with cell 4 and clips by ordering, size, three maximal low tests and the K tests. It checks every vertex of the resulting region against every mask, so inclusion suffices.

Write $H(x)=1/\prod x_i$. The individual upper bounds with low signs are $476/67$ and $116/15$. Their deficits from the actual densities are nonnegative, and by the joint inequality their sum is at least
$$g=476/67+116/15-1386/103=143006/103515.$$
Consequently their weighted sum is bounded below by g times the smaller of the two weights $-K(x)H(x),-K(y)H(y)$. This also applies to positive-part excesses by replacing a density below two by two, since either separate cap plus two is below the joint cap.

On the clipped region $x_5-t\le x_4\le x_5\le x_4+t$. The changed pair product cannot increase, so $H(y)\ge H(x)$. Use $H(x)\min(-K(x),-K(y))$ as lower weight. On each of 42 simplices the minimum of the affine functions dominates its vertex interpolant. As in 037, for the barycentric coordinate at v the weighted mean point is $(v+\sum w)/7$ summing over all six vertices w. Jensen gives the lower integral
$$\frac{\operatorname{vol}}{6}\sum_v\min(-K(v),-K(y(v))) H((v+\sum w)/7).$$
Summing gives more than 5380513 trillionths. Multiplying by g yields the stated saving. A constant lower bound $6^6$ for H reaches only 3824848 trillionths before multiplying by g.

Run `python3 -I r28_chorus_pair.py` beside the JSON and r24_middle.py. The controls `--red` and `--red-overlap` remove a positive dual term and use the constant reciprocal lower bound respectively.
