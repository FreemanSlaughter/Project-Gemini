# Two priced mergers of a common seven-part refinement

[Elementary rational inequalities and simplex volume | Low sign laws on disjoint marked blocks, nonnegative merger densities]

Use the [six-part density model](r28_chorus_merger.md) also at seven parts.
Fix the low subsets of $(1,1,1,1,3,3,3)/13$ and allow all shares to vary
inside that strict chamber. The integers label the chamber only. No
two different blocks are identified because their sums agree at its center.

Write $A,B$ for the six-part densities obtained by joining slots $(4,6)$
and $(3,5)$, respectively, with slots numbered from one. Then
$$
 A+B\le 1990/183,\qquad \max\min(A,B)=995/183.
$$
With only one of these slots priced, $\max A=308/45$.
Thus each can separately reach $1203/203$, whereas together they miss it
in mean by $18164/37149$. No upper cap is needed for either upper proof.
All 877 densities in each attaining table are bounded above by its objective.
Mixing the one-target witness with the all-positive sign table therefore
also attains $1203/203$ with that upper cap. These are sharp local results.
The hypothesis on seven parts is additional to [the four-list test](cb28_aligned.md).

## Finite proof

For each partition $h$ write
$$
 a_h=1+(-1)^{|h|}\sum_{S\subseteq h,\; |\cup S|_v<1/2}(-2)^{|S|}p(S).
$$
Here $|\cdot|_v$ measures total share. Each key is the sorted tuple of
block masks, $p(\varnothing)=1$, and $p(S)$ is the all-negative probability.
We require all 877 densities and all exact atoms on each low collection
to be nonnegative. Atoms are the inclusion-exclusion rows over supersets
of each prescribed negative subcollection. No joint law above half is used.

The JSON gives primal assignments and nonnegative dual multipliers.
In the pair proof the last two multipliers weight $A,B$ by $2119/4209$
and $2090/4209$. Adding the indicated nonnegative rows leaves constant
$995/183$ and nonpositive coefficients on every nonempty probability.
Exchange slots 3 and 4 and slots 5 and 6 together, then average both
inequalities. This proves the bound on the sum for every table, without
assuming symmetry of the optimizer. The attained values coincide. The same
argument applies to any two disjoint small-large merges by permutation.

## Integrated consequence at padding mean .203

Assume the tiny insertion upper bound $C=1203/203$ on the priced sixes.
Set $D_i=C-\max(2,a_i)$ and $g=C-995/183$. Then $D_A+D_B\ge2g$,
including when one density is below two since $C-2>2g$.
Consider the ordered seven-simplex slice spanned by the seven normalized
rays in the verifier. Its six-dimensional coordinate volume is
$V=1/661348800000000$ by the determinant formula. Take all 144 permutations
within the first four and last three positions, disjoint up to boundaries.
The vertex tests ensure all entries exceed $1/15$ and all low sums lie
below $7/15$ in the interior. The two maps are full rank onto six-part
lists. This allows almost-everywhere hypotheses on both images. Their
sorted low masks are those of $(1,1,1,3,3,4)/13$, cell 2.

By symmetry either pulled-back deficit integrates to at least $144Vg$.
For a fixed merge, the remaining three small entries have sum at most
$6/25$. The two unmerged large entries are between $2/9$ and $5/21$,
and the joined part is larger than either. Given a sorted image, at most
$3!2!=12$ labellings are possible, and the large constituent of the joined
part ranges over an interval of length at most $5/21-2/9=1/63$.
Splitting off this constituent as the extra variable has unit Jacobian.
Thus the sorted integral of the deficit is at least $144Vg\cdot63/12$.
This counts both images by symmetry, without treating their ranges as disjoint.

For the sorted image $t$, $K=4(t_4+t_5)-2\le-2/15$ by its fixed masks.
By AM-GM and monotonicity of $s(1-s)$ up to half,
$\prod_i t_i\le ((2/25)(19/75))^3$. Hence the loss against the separate
padded negative excess, in the sorted measure $dt_1\cdots dt_5/\prod t_i$,
is at least
$$
 \frac{144Vg\cdot63}{12}\frac{2/15}{((2/25)(19/75))^3}
 =\frac{29875}{3337033448448}>8952\cdot10^{-12}.
$$
This cell is disjoint from cells 0, 4 and 8 in the [earlier patch](cb28_patch.md).
The saving alone does not close the full budget.

Run `python3 -I r30_chorus_seven.py` beside its JSON. Discovery used numerical
linear programming. Replay uses integers and rational arithmetic only.
Controls `--red`, `--red-dual`, `--red-price` demand simultaneous saturation,
drop a positive multiplier, and round the floor up to 8953 trillionths.
