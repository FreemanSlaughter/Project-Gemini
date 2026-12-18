# C126 with arbitrary signs and four one-sided bounds

[Elementary + R26 free prices | Nonnegative continuum half projection]

Let symmetric finite measurable c have empty value one, and let
$$a(L)=1+(-1)^{|L|}\sum_{S\subseteq L,\ s(S)<1/2}c(S)\ge0$$
almost everywhere on every full simplex of total one. Take positive x arbitrarily close to zero on good Fubini sections as in [the mixed argument](r28_chorus_mixed.md). For T of zero to three parts above $1/15$ with sum below $7/15$, assume only
$$c(T,x)\ge -d_{|T|},\qquad (d_0,d_1,d_2,d_3)=(1/10,1/2500,1/4,1/2500).$$
No other sign, monotonicity, integrability, or size bound on c is imposed. Then the same projected negative free excess satisfies
$$\int_{\rm free}(-K)_+(a-2)\,d\nu\le0.0007370236099136<0.000737206463.$$
As in [R26](r26_labels.md) the comparison to C126 needs the separate discrepancy allowance and control of any balanced component. This is a sufficient condition on the projection.

## A universal cap from grouping

Split the positions of L into groups such that the sum of their largest entries is strictly below half. Merge cycles of every permutation preserving groups and sum the resulting densities. Fix marked cycles in the expansion. Outside them the remaining mass exceeds half, so at least one group has two or more positions left. Summing over their permutations gives zero by transposition, since the factor is minus one to the number of cycles. All marked terms cancel, including the empty marking. Hence the sum is the number of permutations. Every merged density is nonnegative almost everywhere by the full rank of the block sum map. The identity alone shows
$$0\le a(L)\le\prod_g |g|!.$$

In particular any full k-list for $k\ge2$ has density at most $(k+1)!$ a.e. When its maximum is below half, take one group. Otherwise split the unique part above half into two parts below half and take one group on the refined list. The transposition joining the two pieces contributes the original density. The allowed split interval has positive length for every original interior list with a giant, so Fubini gives the conclusion. Half ties are null. For each fixed low arity this bounds $F(T)=\sum_{U\subseteq T}c(U)$ by using the giant completion. Inversion then bounds c. This supplies the translation bounds in the mixed proof without assuming any tail signs.

## Six and above

On a six-part negative chamber pad by x and shorten one entry. By the translation proof in [the mixed note](r28_chorus_mixed.md), the excess above two is bounded weakly by $-\sum_T c(T,x)$ over its low masks T. For a low quartet A the part summed over its down-set is at most two, using the two giant completions. For two such quartets, their common triple has down-set sum at least minus two by the same giant argument at odd arity. Subtracting this intersection therefore costs at most two more. In the three cases with zero, one or two quartets, the uncovered sets consist of respectively 15, 8, 4 pairs, the empty set only in the first case, and at most sixteen singletons and triples in total. This proves prices $77/20,4,7$ plus a common $16/2500$. In particular no sign of the padded quartet coefficient is needed.

For the eight- and ten-part tails, partition the sorted list into consecutive blocks ending at positions of a low subset containing the last position. The block maxima then sum to less than half. The exact search over those subsets gives the following choices on the negative chambers.

| Length | Cell indices | Group sizes | Density cap |
|---|---|---|---|
| 8 | 5, 6 | 4,4 | 576 |
| 8 | 7, 9, 10 | 2,3,3 | 72 |
| 10 | 0 | 1,2,2,2,3 | 48 |
| 10 | 2, 3 | 2,2,3,3 | 144 |

Using trillionths and the mass bounds of the mixed note, the new tail costs $574\cdot1414+142=811778$. The total is
$$3675039846/5+16\cdot188103549/2500+811778=460639756196/625,$$
leaving $114283179/625$ trillionths.

Run `python3 -I r28_chorus_oneway.py` beside its JSON, r24_middle.py, r26_chorus_reference.json and cb25_centroid.json. The controls `--red` and `--red-group` use tolerance 1/2000 and one group per tail list respectively. Each loses this price. The analytic identities are on paper.
