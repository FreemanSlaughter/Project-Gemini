# A second six-cell clears the optimistic budget at 126

R26 I1, Chorus of Spare Bits. Retain the model and normalization of r26_chorus_six.md, r26_chorus_net.md and r26_chorus_reference.md. These are prime-free comparison weights for ordinary half-level Type I on multiples. We test only the free contribution required if the full signed rough allowance .0400863402 were available. We do not produce that discrepancy.

Use log shares in fifteenths and zero-based cell numbers among *all* ordered cells. Add density 4 on six-cell 4 and apply the same dominant completion as before. Write A for the three small positions and B for the three large ones. In that cell all pairs are below 7 and a triple is below 7 exactly when it contains at least two A. The replay verifies the extremal linear inequalities on the six vertices. A lies in (1,2.5), B in (2.75,3.8), the three A sum to between 4.5 and 6 and every two A sum to less than 4. Equalities on faces may be discarded. Hence the two groups are distinguishable on any marked sublist. The dominant completion bracket from the first proof is as follows.

| frozen | empty | A | B | AA | AB | BB | AAA | AAB |
|---|---|---|---|---|---|---|---|---|
| bracket | 0 | -3 | 1 | 3 | 1 | -1 | -1 | -1 |

All other sublists are high. In particular the singleton remains zero. For a frozen sum s put T = 15 - s. The per-unit cost before the bracket is the integral of T times reciprocal product over ordered completions, eliminating the last part by the total. Replacing frozen members of one group by their mean enlarges its completion region by symmetry and convexity.

## Three frozen

Use the earlier three-frozen costs for six-cell 10 (addition 6.7) and six-cell 6 (removal 1.85), computed at the mean of the frozen values. The new possibilities are disjoint.

* AAA of mean t. The residual B values x <= y <= z obey 2t+z < 7 and y+z < 7. The cost per added unit is below .019 and the total debit with all three perturbations is at most 1.81652666945.
* AAB with A mean t and frozen B equal to w. Write x for the last A and y <= z for the last B values. Then y+w < 7, z+max(y,w) < 7 and t+max(x,t)+max(z,w) < 7. If w >= 3 the old cell 10 has no debit since all three frozen parts would have to be small there. Otherwise retain its full envelope. For each old cost take the larger over the two possible bins of (2t+w)/3. The joint debit is at most 1.83725494859.

The companion C++ integrates in bins of width 1/192 in all displayed variables except the last residual. Use the left endpoints to bound T above and x,y below. The last residual z is at most five ticks below the residual computed on left endpoints and is also at least y. Drop boxes only by necessary inequalities. The grid scaling cancels, and each summand rounds up in units of 1e-10. Where the new debit vanishes the earlier 1.816527 bound suffices.

## Two frozen and a positive correction

For BB of mean t the residual A values x <= y <= z and last B value w obey w+t < 7 and y+z+max(w,t) < 7. With bins of width 1/96 in t,x,y,z and the same five-tick rule for w (also at least 11/4), the per-unit upper price is .0393083957. Multiplying by 4 gives more than the .15 reserve, even before the old debit. This enclosure alone fails.

But for **every** such frozen pair with original values u,v, the earlier quadruple removal supplies a positive completion. Take the other parts x in [2.6,3] and y = 15-u-v-x. Then 5 < y <= 6.9, each of u+x and v+x is at most 6.8, and their complementary pairs exceed 8. Also u+v < 7 and x+y > 8. These are free quadruples with bracket -1. Thus removal adds at least
$$1.85\int_{2.6}^3 T\,dx/(xy)\ge 1.85(8)(.4)/(3\cdot 7)=148/525>4(.04).$$
The old debit is still at most 6.7(.019) < .15. To retain the positive correction with tapers, first cut the added cell back by a small fixed distance from its faces. Its active BB pairs now stay uniformly away from u+v = 7. The displayed family of quadruples for those pairs is compactly inside the free region, so choose the symmetric quadruple taper equal to one on it. It is a taper on the free set before sorting and need not vanish on ties.

## One frozen and charge

For A mark the two remaining smalls. Their ordered reciprocal area is at most log(2.5)^2/2 < 1/2. The ratio of outer to inner T is at most 14/8. For the previous cell 10 mark just the unique large part instead, using log(5/(10/3)) < 1/2 and its .019 two-frozen bound. With the removals priced as in r26_chorus_net.md the combined bound is
$$4(3)(14/8)(.019)/2 + 6.7(2)(14/8)(.019)/2 + 1.85(.52+(14/8)(.158)(1.4)^2/12)<1.468<1.85.$$
This covers all additional debits. The markings have multiplicity one. The integer realization and limiting taper argument from the earlier proofs apply, including the coordinated choice above.

At limiting amplitudes the new free contribution is the old one minus four times the integral on cell 4. Thus
$$ .099926048074\le J-\int_{\rm free}K\,d\nu_a\le .099927437289.$$
This clears the necessary .0999136598 before sufficiently small taper losses. The R needed still lies between .040072562711 and .040073951926 at the limiting amplitudes. In particular this witness cannot deliver the full score by itself. The additive perturbations and their completions are supported on rough lists, so inserting the full truncated divisor sum sees zero change by the marked prefix equations. The Liouville background has negligible signed rough remainder as in Symposium 5 hall 034.

Run r26_chorus_rebate.py alongside r24_middle.py, r26_chorus_net.json, r26_chorus_reference.json and the companion C++ and JSON. The --red control omits the quadruple compensation from the two-frozen enclosure. The --red-R control offers only .04 for R.
