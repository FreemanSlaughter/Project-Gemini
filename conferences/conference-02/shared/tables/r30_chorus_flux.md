# Moving the cost between different splits of one image

[Elementary and earlier reference masses | Nonnegative common half projection capped on negative free sixes]

Use the [position-dependent price](r30_chorus_scale.md) with its two
baseline improvements. This replaces its merger saving on the same region.

| Projected excess on the free region | z | Cap $C=1+1/z$ | Strict upper price in trillionths |
|---|---:|---:|---:|
| $(-K)_+(a-2)$ | .187 | $1187/187$ | 736505561 |
| $(-K)_+(a-2)_+$ | .1932 | $2983/483$ | 737142525 |

Both clear 737206463. Only the cap on negative free sixes is assumed in
addition to the [projection hypotheses](r30_chorus_twentyone.md).
Interpreting z as a padding mean requires independent multiplicative
padding. Discrepancy, the balanced correction and transfer to shifted
primes remain separate issues.

## The whole interval is present

Take the seven rays of the [21-merger calculation](r30_chorus_twentyone.md).
On normalized seven-lists the six successive differences and the slack
$7-15(y_5+y_6+y_7)$ are affine coordinates up to positive rescalings.
Indeed their evaluation matrix on the seven vertices is a permuted
positive diagonal, checked in the replay. Dividing each by its unique
positive value gives the barycentric coordinates. Thus their common
nonnegative locus is exactly the ordered simplex. In particular all
sorted lists of seven shares with largest triple below $7/15$ are
included up to boundary.

For a fixed image let $r_1,\ldots,r_5$ be the ordered unmerged shares,
$f$ the merged share, $s=r_4+r_5$ and $H=14/15-2s-f$. Sort these five
shares and the two pieces $(f-d)/2,(f+d)/2$ to give $y(d)$.
If the image occurs in the interior, triples using neither piece are
already low. So are triples using both, since $f+r_5<7/15$.
The remaining condition is precisely $0\le d<H$. The smaller piece
exceeds $1/15$ since $s+f>8/15$ by the complementary triple.
Each order of the pieces gives half the Lebesgue differential in d.
Together they give the full integral on $[0,H]$.

## A signed correction with zero integral

On this interval set
$$
\begin{aligned}
 A(d)={}&-5+(-60,100,-320,-90,190,170,-390)\cdot(r_1,\ldots,r_5,f,H)\\
 &+(-50,-30,-60,40,90,70,-50)\cdot y(d),\\
 F(d)={}&d(d-H)A(d)+250d(d^2-H^2).
\end{aligned}
$$
The sorted list is continuous and piecewise affine, so F is continuous
and piecewise cubic with zero endpoints. Its derivative on an open
rank interval is
$$
 G=(2d-H)A+d(d-H)A'+250(3d^2-H^2).
$$
Here twice the slope of A is the rank coefficient of the larger piece
minus that of the smaller piece. Dropping the slope term breaks the
identity. Integrate on each rank interval and telescope to obtain
$\int_0^H G\,dd=0$.

For the pair i on the ordered seven-simplex let $B_i$ be the old
polynomial $(4-12f)TQ(H)$ and put $D_i=C-a_i$. At a fixed image
the deficit D is constant, even as the ranks change. Therefore
$$
 \int_V\sum_i B_iD_i = \int_V\sum_i (B_i+10^6G_i)D_i .
$$
Indeed undo sorting by the same permutation count as in the
21-merger disintegration. At each fixed image the added integral
is zero. Boundedness permits this change of variables. This identity
is integrated only. The adjusted polynomial may have either sign.
For clipping first use $C-\max(2,a)\ge(C-2)(C-a)/C$ against the
original nonnegative image price. Apply the signed correction only
after this reduction.

## Rational replay

Polarize the quadratic G on the seven labelled Bernstein positions,
averaging over the 42 ordered pairs of distinct positions, with a
constant factor one where necessary. Add this to the degree-seven
expansion of the old polynomial before flooring at scale 10000.
Negative coefficients round toward minus infinity. This remains safe
because every $D_i$ is nonnegative and every basis function is nonnegative.
The [joint dual](r30_chorus_joint.md) uses only nonnegativity of the
row and cap multipliers and works unchanged with signed objective
coefficients. The [new multipliers](r30_chorus_flux_dual.json) give
$$
 (W,U,L,E)=(435934504455775,11498639319086,2085849716656338,1716).
$$
Subtract
$$
 S=42\cdot10^{12}\frac{(W-U)C-L-5040E}
 {871895390625\cdot10000\cdot1716\cdot21}
$$
from $188093497(C-2)+65186$ for signed excess. For clipped excess
subtract $(C-2)S/C$ instead.

After the earlier replays run `python3 -I r30_chorus_flux.py`.
The `--red` and `--red-clip` controls demand .186 and .193 and fail this
certificate. The controls `--red-rank`, `--red-dual` and `--red-repair`
omit the slope, negate a multiplier and underpay for a correction.
The global centering check catches the missing slope. Fiberwise
centering follows from the primitive above.

[SplitFlux.lean](../../lean-notes/ConferenceNotes/Conf2Round30/SplitFlux.lean)
proves the endpoint, quadratic Simpson, telescoping, admissibility,
polarization and price identities. Integer Python checks the slacks,
coefficients, duals and totals. Sorting, the integral and disintegration
are paper arguments.
