# Additional slope changes in the split integral

[Elementary and earlier reference masses | Nonnegative common half projection with cap on negative free sixes]

Use the [zero-integral split derivative](r30_chorus_flux.md) and the
same [baseline and width bounds](r30_chorus_scale.md). Replace the
previous saving on the same region.

| Free integrand | z | Cap $C=1+1/z$ | Strict upper price in trillionths |
|---|---:|---:|---:|
| $(-K)_+(a-2)$ | .1863 | $11863/1863$ | 737026730 |
| $(-K)_+(a-2)_+$ | .1929 | $11929/1929$ | 736919133 |

Both are below 737206463. The interpretation of z as a padding mean
requires independence. The proof only needs the cap in addition to the
[projection conditions](r30_chorus_twentyone.md). The discrepancy
estimate, balanced correction and transfer to primes remain separate.

## Correction

Keep the notation of the split derivative. For the two pieces
$u_\pm=(f\pm d)/2$, set
$$
 A=-1+p\cdot(r_1,\ldots,r_5,f,H)+q\cdot y(d)
   +\sum_{j=1}^5\big[b_j(u_+-r_j)_++c_j(u_--r_j)_+\big]
$$
with
~~~
p = ( 89, -13, -201, -210, 274, 55, -199)
q = (-85, -67,  -83,  134,-119,145,   90)
b = (236,  57,   71,  -77,  56)
c = (136,-279,   73, -148, 328).
~~~
The primitive is $F=d(d-H)A+124d(d^2-H^2)$. The scaled derivative adds
$$
 10^6\big[(2d-H)A+d(d-H)A'+124(3d^2-H^2)\big]
$$
to the old position-dependent polynomial.
Here $2A'$ is the difference of the two rank coefficients, larger piece
first, plus the sum of b over unmerged shares below the larger piece,
minus the sum of c over shares below the smaller piece. Indeed each
positive part is either zero or affine with slope $\pm1/2$, with equal
values at the switch. All switches occur at boundaries of the same rank
intervals already used, so the integral still telescopes to zero.
As before the clipping factor is applied to the original image price
before any signed redistribution.

## Coefficient check

Use degree eight. There are $\binom{14}8=3003$ coefficients. For the
old polynomial average the degree-six coefficients over 28 ways to keep
six positions. For the derivative average the two-slot products over
56 ordered distinct positions. Floor the combined coefficient at scale
10000. The [joint repair](r30_chorus_joint.md) uses the same row order
and the [new multipliers](r30_chorus_cross_dual.json). Integer replay yields
$$
 (W,U,L,E)=(762885382797672,16454383180782,3645864937472496,3003).
$$
Subtract
$$
 S=42\cdot10^{12}\frac{(W-U)C-L-5040E}
 {871895390625\cdot10000\cdot3003\cdot21}
$$
from $188093497(C-2)+65186$ for signed excess. For clipped excess,
subtract $(C-2)S/C$ instead.

Run `python3 -I r30_chorus_cross.py` after the preceding replays.
The controls `--red` and `--red-clip` test .1862 and .1928, which fail
this certificate. The remaining controls `--red-cross`, `--red-rank`,
`--red-dual`, `--red-repair` remove the extra slopes or all slopes,
negate a multiplier or underpay a repair respectively.

[SplitCross.lean](../../lean-notes/ConferenceNotes/Conf2Round30/SplitCross.lean)
proves the hinge differences, continuity at ties, coefficient counts and
scalar prices, complementing the earlier telescoping proof. The duals
and coefficients use integer Python. The integral argument is on paper.
