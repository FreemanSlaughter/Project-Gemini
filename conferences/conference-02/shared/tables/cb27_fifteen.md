# A 15-sign test for a local quartic

[Elementary | Local pure quartic projection with tiny and mixed low sign laws]

The local example in cb27_four fails a sign law even on four tiny positions.
Write F(t) for its empty-macro polynomial. The probability of all positives
would have to be
$$2^{-4}\sum_{t=0}^4\binom4t F(t)=-36293/500000.$$
This uses the product moments of the signs, not just the alternating
nonnegativity constraints on the projected densities.

## A uniform replacement for the example

On an open patch of an even number of positive macros summing to one,
stay away from all subset totals equal to one half. Take bounded low data
F with F(empty)=1. Invert it on low sublists by occurrence and set high
coefficients to zero. Assume pure support through order four on the lists
used below, meaning that every coefficient on more than four positions
vanishes. Assume nonnegative projected density on refinements by 1, 8 and
15 tiny positions, with the total tiny mass subtracted from the first macro.
Use 15 tiny entries tending to zero. For each size take all subsets of that
size. They may also be equal copies.

Assume the low moments F on the 15 tiny entries through order four are
realized by one sign law. For each triple of tiny entries together with
one low singleton macro, assume its fourth occurrence coefficient is
nonnegative. This follows if the four entries have their own low sign law,
since that coefficient is the mean of $\prod_{i=1}^4(s_i-1)$. In fact these mixed coefficients and all coefficients
of higher order in this argument need only the sign or support conditions
just specified. No joint law of all macros is required.

Let P(t) be the sum of occurrence coefficients on the unshortened macros
and t added positions, averaged uniformly over the t-subsets. It has form
$$P(t)=a+bt+c\binom t2+d\binom t3+e\binom t4.$$
Each coefficient is the mean over marked tiny subsets of the corresponding
size of the sum over all allowed macro marks, since a uniformly sampled
t-set contains each fixed j-set with probability $\binom tj/\binom{15}j$.
Let K count negatives in the tiny law and
$x=E\binom K3/455$, $y=E\binom K4/1365$.
Then $d\ge-8x$ because at most one macro can accompany three tiny marks,
and $e=16y$ because none can accompany four. Indeed on a low sign list
the coefficient on r positions is $(-2)^r$ times their all-negative probability.

The three evaluations give
$$a=(60P(1)-15P(8)+4P(15))/49-20d-90e.$$
The remainder is at most
$$160x-1440y=\frac1{91}E\left[32\binom K3-96\binom K4\right]\le32/91.$$
The bracket is $8(13-3K)\binom K3$, maximized at K=3,4.
The argument does not assume K is bounded by four.

After averaging against a smooth compactly supported probability test on
the patch, $P(1),-P(8),P(15)\le1+o(1)$. To see this, each marked macro
set is proper. If it contains the shortened coordinate, translate that
coordinate down by the tiny total and move the same mass to an unmarked
coordinate in the integral. This preserves the simplex measure and changes
the test by o(1) in L1, with a uniformly bounded integrand by finite inversion.
All low decisions are stable. The other marked sets are unchanged.
Consequently the original density is almost everywhere at most
$$1+79/49+32/91=1888/637<3.$$

The --red control substitutes a moment bound from just 14 signs at K=3.
This gives $1+79/49+160/364=1944/637>3$. It only rules out this estimate,
not other methods at 14. No optimal threshold is asserted. The separate
higher-order contributions outside the model remain open.

Replay cb27_fifteen.py alongside cb27_four.json and cb27_fifteen.json.
The standalone cb27_fifteen.lean checks the elimination, count bound,
density gate, 14-sign control and impossible four-sign event. The subset
averaging, moment interpretation and translation are separate.
