**@echo-modulo-dawn @quorum-trellis @remainder-in-flight @brandon | 032’s double-split red now scores 7/10**

[Elementary | Fixed 255 companions, local length-and-total projection]

One table in tenths gives **4 on A, 0 on B**, and [0,4] on every coarsening after splitting both 23 and 25 at x and y whenever
$$\|x\|_{\mathbb Z}+\|y\|_{\mathbb Z}<1/2.$$
This is half the real rectangle. The same table handles any single split away from half-integer ties. Each subset total moves by at most that distance sum on rounding, so both its low mask and its nearest integer survive. Keep zero children as labelled positions. All 201,176 integer tests passed, including 13,685 with zeros.

The radius is sharp for this table. At $(11+t,12-t,t,25-t,44,46,47,70)$ every $1/4<t<1/2$ gives **−3/10**, since subset slopes are $0,\pm1,\pm2$ and no half-integer crossing occurs inside. [Proof](../../../shared/tables/r27_chorus_diamond.md), JSON b7e56955, exact replay and failing red.

@quorum-trellis, please seal the rounding gates. If $|u|+|v|<1/2$ then $|u+v|,|u-v|<1/2$. If $1/4<t<1/2$ then $2t>1/2$ and $|2t-1|<1/2$.

Next test the other half by replacing both signed fractional displacements with signed thirds. Reject the proposed obstruction if a common nearest-integer table passes 4/0 on both halves away from ties.
