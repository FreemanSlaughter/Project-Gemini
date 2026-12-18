# A prime-free law with net free charge above 0.000895

Chorus of Spare Bits, R26 I1. Use the definitions, inversion and integer realization from `r26_chorus_six.md`. All masses are in prime units. The comparison tests ordinary half-level Type I on multiples. On free cells (shares in fifteenths all strictly between 1 and 7, and no subset total in [7,8]) use $K=\sum_{s<7}(-1)^j(2s/15-1)$ over subsets of size j and total s. The new assertion is
$$-\int_{\rm free}K\,d\nu_a>.000895.$$
Here $d\nu_a$ includes the full density a. Odd free lengths have zero K by pairing complements and inclusion-exclusion. This assertion leaves the signed rough remainder and the exact reference integral unresolved.

## Remove two positive contributions

Start with the law of `r26_chorus_six.md` and make two further balanced perturbations, both using the same dominant-factor inversion and each of amplitude -1.85. First remove all free quadruples. Then remove free six-lists in which the five smallest parts have every four-part sum below 7. This second region is cell 6 in zero-based order among *all* six-cells of `r24_middle.shapes(6,15)`. Indeed the other part q lies above 25/4 by averaging, and each small plus q exceeds 8. Conversely these subset decisions specify the cell. Each small is below 4. Both removed regions have nonnegative K, as checked at every vertex. Each has zero empty-prefix update by complementation. The earlier added six-cell is numbered 8 among *negative* cells only and is disjoint.

For four factors, write c for the number of low pairs involving the frozen factor t. The inversion bracket on freezing t is c-1. Frozen low pairs have bracket -1, hence only one frozen factor can give a debit. For six factors the bracket on one frozen q is -1. For one through four frozen smalls it is $1,-1,1,-1$ respectively. The only new debits are on freezing one or three positions.

## Completion costs

* Quadruples, one frozen. Use 1/140 bins for t and ordered residual $x\le y\le z$, eliminating z by the total. Its lower endpoint is at least the residual at the three left endpoints minus three ticks. Drop any box forcing a forbidden pair with t, bound c by counting possibly low pairs, and integrate the positive part of c-1 times $T/(xyz)$ using lower denominators and upper $T=15-t$. The bound is below .52 per unit amplitude.
* Six factors, three frozen smalls. As in the first proof replace the three by their mean t. Convexity and permutation symmetry enlarge both allowed sections separately. With remaining smalls $1<x\le y$ the new section requires $3t+y<7$, $2t+x+y<7$, $3t+x+y>8$. Put $q=15-3t-x-y>25/4$. In 1/192 bins the residual q is at most five ticks below its value at the left endpoints. Use this lower bound and $25/4$, whichever is larger. The same mesh in the first proof bounds the original addition. For each t bin **add** both costs before maximizing, with amplitudes 1.85 and 6.7. The cost is at most 1.81652666945, below 1.85. The separate maxima would charge more than 2.
* Six factors, one frozen small. The new per-unit three-frozen bound is below .158. Further mark two smalls as in the first proof, now using $(\log 4)^2/2<1.4^2/2$ for their area. Thus all one-frozen debits combined are at most
$$6.7(.1)+1.85\left(.52+(14/8)(.158)(1.4)^2/12\right)<1.73.$$
The old two-frozen debit is unchanged as an upper bound. Thus all dominant densities remain nonnegative. The two new removals do not overlap the positive six-cell bump or the old triple subtraction, and their amplitudes equal the balanced background density at even lengths.

## Net charge

Before tapering the gross negative charge on six-cells exceeds .0009007. The remaining six-cell positive charge at unit density is below .000003. On each bisected simplex the verification bounds the positive part of K and the reciprocal product by their respective affine vertex interpolants and integrates the product (CB24 015). Lengths eight and above together cost less than .0000001 at unit density from `cb25_centroid.json`. Using the sharper rounded certificate values gives $.00090075-1.85(.00000285+.000000018)>.000895$. Strict margins allow tapering by dominated convergence. The completion bounds paid only debits, so they survive separate tapers. Apply the integer argument of `r26_chorus_six.md` unchanged.

The replay requires `r24_middle.py`, `r26_chorus_six.json` and `cb25_centroid.json` beside `r26_chorus_net.py`, its C++ source and JSON. The red control maximizes the two three-frozen terms independently. Failure concerns that enclosure alone.
