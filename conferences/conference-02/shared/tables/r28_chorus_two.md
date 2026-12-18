# All macro mergers leave the conditional price on cell 10 unchanged

[Elementary | Local low sign laws, common two-frequency mixture and stable tiny padding]

Use [the cell 10 moments](cb27_bonferroni.md) and the [frequency interpretation](r27_frequency.md). Normalize lengths $(28001,32002,34004,38008,39016,69032)$ to sum one. Their subset sums are distinct and avoid $[7/15,8/15]$. A low union contains at most three of the first five labels without 6, or at most one with 6. All decisions persist on an open patch. Choose disjoint intervals around the nonempty block sums and keep the total inserted tiny mass small enough that each macro block stays identifiable and every low decision is unchanged even after adding any subset of tiny parts. Shorten the first macro to compensate. Arbitrary merges of the macros are allowed. Tiny parts absorbed by blocks preserve the interval labels, and a merged tiny group is one tiny input.

## Two tables

Fix $239/472\le z<1$ and $f=6/(59z)$. The common random frequency is 0 with probability $1-f$ and $(1-z)/2$ with probability $f$. Given the frequency use independent tiny signs, each negative with that probability, independent of the low macro pattern. For each low sublist the following entries are all-negative moments. The first row U **includes** its probability $1-f$. The second row V is conditional and has to be multiplied by f in the mixture.

| | empty | one of first five | two | three | 6 alone | one and 6 |
|---|---|---|---|---|---|---|
| U | $1-f$ | $(1-f)/3$ | $(1-f)/30-f/40$ | 0 | 0 | 0 |
| V | 1 | $2/3$ | $1/3$ | 0 | $2/3$ | $2/3$ |

Any marked sublist containing a merged macro block has moment zero in both rows. Invert by inclusion-exclusion on each low domain. The replay verifies nonnegative pattern masses at both endpoints in f, hence throughout by affinity. The moments determine every restriction, so all overlaps agree. V selects exactly two negatives on each triple, uniformly, and on a pair with 6 copies the partner's sign. These are local laws. No law on all six is required.

Conditioning on one negative tiny sign selects V. In the notation of CB27 028, $A=10/3,B=10/3,D=0$, hence $H=G=-10/3$. The original conditional score is $1-10(2/3)+40/3-2(2/3)+20(2/3)=59/3$, the full local ceiling from r27_entropy. The frequency distribution is the same for every merger.

## All padding counts

For a partition into $l$ blocks write $X=\sum_{S\text{ low}}(-2)^{|S|} U(S)$ and $Y=f\sum_{S\text{ low}}(-2)^{|S|}V(S)$. With $j$ tiny positions the density is
$$1+(-1)^{l+j}(X+z^jY).$$
The 203 partitions give 19 distinct rows including length. Completing any low list by a giant is a partition too, by grouping its complement. For every row the replay checks
$$|X|\le1,\qquad 1+(-1)^l(X+Y)\ge0,\qquad 1-(-1)^l(X+zY)\ge0.$$
Even powers lie in $[0,1]$, odd powers in $[0,z]$. Checking at $z=239/472,1$ suffices since $zf=6/59$ makes all these inequalities affine in f. The upper endpoint is used only for interpolation. The construction accommodates each finite j with sufficiently small total padding. It does not assert positivity for tiny parts filling a whole list.

For the unmerged six $X=-1$ and $Y=2/z$. Thus the density is **$2/z$**, sharp for any local law on these two frequencies. Indeed even padding tending to infinity forces $X\ge-1$ and one insertion forces $X+zY\le1$, whence $z(1+X+Y)\le2$. At $z=3/5$ this gives $10/3$. The unconditional P differs from the price conditional on a negative tiny sign.

The lower endpoint is sharp for this table. Merging two of the first five gives unpadded density $8/5-239f/30$, zero at $239/472$ and $-6/295$ at $z=1/2$. The latter is the failing --red control. Run r28_chorus_two.py with its JSON. No external package is needed.

The example is local. It imposes no shared data between distinct chambers and does not supply a global half projection or the estimates for arithmetic prime pairs.
