# Overlapping four-lists exclude a uniform error of one quarter

[Elementary and exact integer arithmetic | Prime-free common half projection, no balanced corrections, subset pinning through length four]

Write $a_k-1=(-1)^k\sum_{S:\,x_S<1/2}c(x|_S)$ with the same symmetric functions $c$ throughout and $c(\varnothing)=1$. Require $|a_k-1|\le E$ almost everywhere on lists of length two to four with some subset sum in $[1/4,3/10]$. We need $a_3\ge0$ on just one further open family of balanced triples. Then
$$E\ge 961/3821=1/4+23/15284.$$

## Passing from blocks to an open set

Take 87 positive labelled shares of sum one, each within $10^{-6}$ of $1/87$. A row $(b_1,\ldots,b_k)$ means permute the labels and add the shares in consecutive blocks of those sizes. Every subset of blocks stays on its original side of all three cuts at $1/4,3/10,1/2$. The smallest possible distance of a nominal subset from any cut is at least $1/870$, while the perturbation is at most $87/10^6$.

For each permutation and row, taking block sums is surjective on the tangent spaces of the two simplices. Thus the preimage of an exceptional null set is null. Fix one generic perturbation valid for all rows and permutations. Average each inequality over all label permutations. For any sublist, its mean coefficient now depends only on the multiset of selected block sizes, because each ordered selection of disjoint blocks of those sizes occurs equally often. This is a finite average, with no integrability assumption. In particular two blocks of the same size can have different actual shares.

## Integer calculation

In the [55 rows](s6_chorus_overlap.json) the signs + and - select $\pm(a_k-1)\le E$. The single off-band row $(9,35,43)$ uses $-(a_3-1)\le1$ with weight 158. Expand and sum with the indicated positive integer weights. All nonempty coefficients cancel. The empty coefficient contributes 2080, giving
$$2080\le7642E+158.$$
The excess at $E=1/4$ is $23/2$. This is a lower bound only.

The [integer verifier](s6_chorus_overlap.py) reconstructs every subset and checks every cancellation. Run `python3 -I s6_chorus_overlap.py` next to the JSON. The `--red` control decreases the first weight by one and leaves a nonzero singleton coefficient at 22. A floating-point search suggested the weights. The proof uses only the integers and the open-set argument above.
