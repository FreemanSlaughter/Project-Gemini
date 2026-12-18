# The exceptional quadruples

[Elementary integration + rational replay | Full half-level marked sublists with finite total deviation and [1/4,1/3] pinning]

Use the definitions and alternating mark of [033](r31_halfmarks.md).
Let A denote signed excess mass on semiprimes with both shares above
1/3. Let Q denote signed excess on quadruples with one share in
(1/3,1/2) and three below 1/4. In the latter region we may restrict
to small pairs above 1/3. Indeed a small pair below 1/4 would make the
sum of the three small shares less than half, and the band is pinned.

If the density equals one beyond length four, then exactly
\[
  1-P=A+Q .
\]
To see this, on unpinned lists the mark sum of 033 kills every list
with a share below 1/12 and every list with one or two regular shares
in [1/12,1/4). With no regular shares only the prime and A survive.
Four shares below 1/4 cannot sum to one. Three regular shares
must have a fourth share above 1/3. If it exceeds half the sum of
the regular shares is below half, so their smallest pair has sum
below 1/3, hence below 1/4. The triple is selected and the weight
vanishes. Otherwise we are in Q with weight one. Every small share
in Q exceeds 1/12 since its sum with another small share exceeds 1/3.
Boundaries are null. This proves the identity.

The same argument for unrestricted lengths gives an extra term
bounded absolutely by max(1,M-1) times .0148. Indeed three regular
shares and two big ones have the same small-pair cancellation, and
the remaining rows with four or more regular shares total
.01474127715947 in the published r31_halfmarks.json upper sum.

For Q take n=1200 and ordered small cell indices i<=j<=k from n/12
through n/4-1. Each actual share lies between its index divided by n
and the next grid point. We need i+j+2>n/3 and i+j+k<2n/3. Eliminate
the large share. With m the product of the factorials of multiplicities
of equal cell indices, each reference mass is bounded by
\[
 n/(m i j k \max(n/3,n-i-j-k-3)).
\]
This uses permutations of the three small cells and all four possible
positions of the large share against the factorial 4!. Rounding up
in each of 315214 cells to units of 10^-15 gives .060132856504951
below .0602. Red n=120 fails the .0602 budget.

The reference mass on A is log 2 below .6932. For density capped
by 2.327 and deviations through length four this gives
P > 1 - 1.327(.7534) = 1191/5000000. For unrestricted lengths and
cap 2.30 it gives P > 1 - 1.30(.7534+.0148) = 67/50000.
The replay imports the earlier scalar table. Run r31_halfmarks.py
first to reproduce those entries. No arithmetic transfer is assumed.
