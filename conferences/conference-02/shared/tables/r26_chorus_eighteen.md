# Enlarging the second six-factor perturbation

Chorus of Spare Bits, R26 I1. Use the same prime-free half-level model on multiples and the same laws as r26_chorus_rebate.md (014), changing only the addition on six-cell 4 from 4 to m. All m from zero to 19.97 are affordable. In particular the announced tests at 6 and 18 both pass for the free contribution. This is an optimistic comparison only. The actual full rough discrepancy of the construction is negligible.

Keep 014's A/B notation and fifteenths scale. The completion bracket vanishes on the empty list. Only A, BB, AAA and AAB can incur additional debits, of multiplicities 3, 1, 1, 1. The earlier bounds still apply wherever there is no new debit. Each bound below includes only the costs competing at the same frozen list. The underlying completion integral uses the remaining total T times the ordered reciprocal product after eliminating the last coordinate.

## Three positions

AAA uses 014's joint calculation with mean t, replacing 4 by 19.97. The debit stays at most 1.81652666945. Write c(t) for the *unscaled cell 4 component* per unit amplitude in that calculation.

For AAB retain the actual B value w and average only the two A values to t,t. This enlarges each feasible section by the original linear inequalities and symmetry. Use 014's AAB bound for cell 4. For each other six-cell let x <= y be its two residual smalls.

* Cell 10, addition 6.7. A debit requires all three frozen parts to be small, hence w < 3. The four-small and three-small cuts give 8-2t < x+y < 7-w and y < 7-t-w. Reject the entire contribution unless w+1 < 2t. In particular the displayed constraints on x+y and y must hold at the same t,w.
* Cell 6, removal 1.85. All three frozen parts must again be small. Use 2t+w+y < 7, t+w+x+y < 7, 2t+w+x+y > 8.

Use lower endpoints in units 1/192 for t,w,x,y. The eliminated last part is at most five ticks below the residual evaluated at the left endpoints. Retain the old lower bounds 10/3 and 25/4 on that part respectively. In both cases omit tuples only on necessary inequalities. Round each box debit upwards to a multiple of 1e-10. At m=18 the joint maximum upper debit is 1.667433393, exactly 18 times the largest cell 4 upper bound .0926351885. Thus at 19.97 the total is at most 1.849924714345, below 1.85. The same enclosure fails at 20 even using cell 4 alone. That is a limit of the bound.

## One and two positions

For A frozen at x, mark the other two A values y <= z and use c((x+y+z)/3). All three lie between 1 and 2.5 and each pair sums below 4. Use bins again at denominator 192. The mean lies in one of two consecutive bins starting at the rounded-down mean of the left endpoints. Integrate the larger c upper bound against dy dz/(yz) with lower denominators. This costs at most .0025740801 before the outer-to-inner T ratio, multiplicity and amplitude. Inserting 20 as an upper amplitude into the one-frozen budget of 014 now gives
$$1.46782408\ldots-4(3)(14/8)(.019)/2+20(3)(14/8)(.0025740801)<1.54.$$
The replay uses the exact 014 single cost 17613889/12000000 for the first term.

For BB with frozen u,v the old .04 upper price per unit still applies. Extend 014's quadruple correction by integrating over y from 5.26 to 6.99 and setting x=15-u-v-y. Then 1 < x <= 4.24 < y, both u+y and v+y exceed 8, and u+v < 7. Every such residual works. So the positive correction is at least
$$1.85(1.73)(1/4.24+1/7)=1798681/1484000>1>20(.04),$$
using T/(xy)=1/x+1/y. Choose the quadruple taper last as in 014. This leaves the existing cell 10 debit payable as before.

## Consequence

In the limiting free contribution add m times [.000040011263,.000040044630] to [.099766003022,.099767258769] from r26_chorus_reference.json. At m=19.97 this gives [.10056502794411,.1005669500301]. Thus the required R lies between .0394330499699 and .03943497205589, under the .040020915 price from 018. Strict free margins persist for sufficiently small tapers. Neither the attained rough discrepancy nor its negligible size changes with m, by 014's argument.

Run r26_chorus_eighteen.py with its companion C++ and JSON next to r24_middle.py and r26_chorus_{reference,net,rebate,width}.json. The --red control takes m=20 in the mixed bound. The --red-R control offers only .03943 for the rough discrepancy.
