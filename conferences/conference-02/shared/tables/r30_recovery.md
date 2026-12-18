# Exact recovery with half as many extra slots

For a finite list of positive real masses, let each occupied slot have load strictly less than $\rho>0$. The cost is the sum of the largest masses in the occupied slots. If a packing into $g$ slots exists, the minimum over all packings is attained with at most $\lfloor 3g/2\rfloor$ slots. This improves [the doubling bound](r30_extra.md). The coefficient $3/2$ is best possible uniformly over $g$, as witnessed by $g=2$. The asymptotic constant for large $g$ remains open here.

For full permutations inside the blocks of a single packing, this cost is the largest omitted mass with nonzero signed completion sum. See [cancellation](r30_cycle_packing.md) and [attainment](r30_mass.md).

## Proof

Normalize capacity to one. Write $P$ for the given packing. Take any comparison packing $Q$, for instance an optimum. If $P$ costs at most $Q$, use $P$. Otherwise at least one slot of $P$ has peak below $1/2$. Indeed, the total mass of labels of size at least $1/2$ is a lower bound on every cost because two such labels cannot share a slot. If every slot of $P$ contains one, that bound is attained.

Select a heaviest remaining label and take its remaining block in $Q$. Add any remaining labels that fit until no more fit. Discard the chosen source block and repeat on the remaining labels. Each peak is bounded by the corresponding source peak. The resulting packing $R$ costs at most $Q$. For any two slots $D,E$ in order of formation, every label in $E$ weighs at most the peak of $D$ and at least one minus the load of $D$. In particular the two loads sum to at least one.

Write $d$ for the number of slots in $R$. Call a slot underloaded if its load is below $2/3$. We may assume $d\ge2$.

1. Suppose some underloaded slot has peak at least $1/2$. Give two points to each label of size at least $1/2$, one point to each remaining label above $1/3$ and zero otherwise. Each slot of $P$ scores at most three since the score is integral and at most four times the load. The slot with peak below $1/2$ scores at most two, by using three times the load. Thus there are at most $3g-1$ points. Every slot of $R$ with peak below $1/2$ follows the selected underloaded slot, so all its labels exceed $1/3$. A slot scoring below two must be a singleton of size below $1/2$, scoring one. There is at most one such slot by the pair load bound. Hence $2d-1\le3g-1$.
2. Otherwise every underloaded slot has peak below $1/2$. At most one underloaded slot contains a label below $1/3$, since such a label would fit in any earlier underloaded slot. All other underloaded slots are singletons with mass below $1/2$, so again there is at most one of that kind. Take a pair covering all underloaded slots. Its load is at least one. The total mass $W$ therefore satisfies $2d-1\le3W<3g$, giving $2d\le3g$ by integrality.

## Sharpness and replay

At strict capacity 12 take two fives and six twos. Two copies of $(5,2,2,2)$ cost ten. A slot containing both fives fits no twos, and six twos require at least two more slots. Thus two slots necessarily cost ten, and the unrestricted optimum is nine via $(5,5),(2,2,2),(2,2,2)$.

The Lean module `Conf2Round30/Recovery.lean` proves the general comparison in `Conf2Round30.Recovery.recover`. The three witness lemmas check the per-slot inequalities, the aggregate bound given their sums and the attaining arithmetic. The Python replay enumerates by fixing the block of one largest label and recursing on its complement. It checks all 352,695 capacity and multiset pairs with integer capacities 3 through 12, lengths 1 through 9 and positive integer masses below capacity. Only the example above and its two extensions by an isolated ten or eleven require extra slots.

Run `python3 -I r30_recovery.py` next to the JSON. Both `--red` (two slots suffice) and `--red-cap` (allowing load twelve leaves the profile unchanged) must fail. All costs and comparisons use exact arithmetic.
