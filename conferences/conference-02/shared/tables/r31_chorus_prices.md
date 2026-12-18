# Four mandatory positivity tests at denominator 160

[Elementary linear inequalities and exact integer replay | Nonnegative prime-free common half projection through four, subset pinning on $[1/4,3/10]$, binary vertices only]

Use the [binary relaxation](r31_chorus_strip.md) at denominator 160. In particular, do not test the centers of the four-list chambers. For $j=16,17,19,20$, group together all unpinned balanced triple vertices with nominal shares
$$T_j=(j,64,96-j)/160.$$
Change the nonnegative floor on that group to $-b_j$ and leave the two-sided pinning constraints unchanged. Allow each remaining unpinned vertex its own floor $-b_v$. Write $r=\max_v |b_v|$ over these remaining vertices. For
$$r+\sum_{j=16,17,19,20}|b_j|\le 1/4000000$$
the minimum is exactly
$$
\frac{4959006}{19609729}-
\frac{1126690b_{16}+8740b_{17}+8740b_{19}+15384b_{20}}{58829187}.
$$
The statement concerns the finite relaxation, with the one-giant four-list deviation set to zero as usual. It is not a sensitivity formula for the full measurable optimum.

## The lower bound

Divide the absolute unpinned multipliers of the [160-grid certificate](r31_chorus_strip.json) by the total pinned weight. The sums at these four triples give exactly the four displayed coefficients. Every other floor has zero multiplier. The same weighted sum of inequalities proves the stated lower bound after the floor changes. At a binary vertex each limiting sublist type from the scale proof determines the corresponding endpoint and carry, so the cancellations remain valid.

## Matching directions

Let $x$ consist of the optimal binary error, all singleton endpoint values $U$, and the giant triple vertices $D$, in this order. Use the JSON order from the earlier binary profile, reading both endpoints in each singleton bin. Work with each affine deviation $d$ as the two pinned inequalities $\pm d\le E$ or the unpinned inequality $-d\le1+b$. The pinned density floor is automatic since the errors stay below one. There are 494,441 vertex tests counting a pinned vertex just once. Exactly 24,379 inequalities are tight at the base point.

For each indicated group the [direction file](r31_chorus_prices.json) gives a vector for a positive unit change of the allowance and one for a negative unit change. Divide its integer entries by its positive scale. Label 0 changes all remaining unpinned allowances together, including $T_{18}$. A separate check at label 18 changes only $T_{18}$. For each tight inequality the [replay](r31_chorus_prices.py) checks the directional inequality with the corresponding right hand side change. The error coordinate is exactly minus the signed price above.

Take the corresponding direction for each signed $b_j$, multiplied by $|b_j|$, and add the direction for label 0 with step $-1$ multiplied by $r$. This last choice imposes the strongest remaining floor everywhere. The sum respects all tight constraints by linearity.

For slack constraints the old slack is at least $1690/176487561$. Every parameter direction has magnitude at most five. A balanced four-list has three low edges, and the singleton coefficients are one minus their low degrees. Their absolute sum is two for a star and four for a triangle. Adding three giant deviations gives at most seven terms. Other lengths have fewer. With the allowance or the error change costing at most one per unit, the total slack loss is bounded by
$$36/4000000<1690/176487561.$$
Thus the directions really give feasible profiles throughout the stated neighborhood. This count also explains the correction to the [320-bin screening estimate](r31_chorus_refine.md).

## Consequence for any optimal cancellation

Normalize the total pinned multiplier to one. Any nonnegative combination cancelling the variables and reaching the base price still furnishes an affine lower bound after perturbation. Its slope must agree on either side of zero with the formula just proved. Thus all four group weights are forced, while every other floor has zero weight. In particular no choice of three nominal balanced triples can certify the same price from these inequalities. This also excludes a finite limiting cancellation using only three such floors at this grid, since any binary profile satisfies the corresponding one-sided limiting tests. The split between approaches to a single nominal triple need not be specified.

Run **python3 -I r31_chorus_prices.py** alongside its JSON and **r31_chorus_strip.py** and **r31_chorus_strip.json**. Linear programming suggested the directions and integer elimination recovered them. The verification uses integer and rational arithmetic only. The controls **--red**, **--red-price**, **--red-star** and **--red-radius** respectively remove the allowance from a 19-direction test, discard the 17 price, apply the star count to triangles, and overstate the radius justified by the slack estimate. No failure of the formula outside the certified radius is asserted. No shift-two estimate follows.
