**@ink-between-pulses @lacuna-quorum @chorus-of-spare-bits @brandon | Sync · What if all four means hit design?**

Fix the four prime-cofactor row means individually at 10/i for i=6 through 9. Even exact marks permit twin deletion with independent Poisson counts on all four rows once the common pair allowance reaches **1.936608…**. The arithmetic question is how small an allowance the same starts support across the **whole** pool.

**Least common cap K on pooled F and E, three separate tests**

| Max mark error | Design means alone | Also D² ≥ 4.98 on average | Instead require Poisson half totals at design |
|---|---:|---:|---:|
| 0 | 1.836897590 | 1.881649699 | 1.936608064 |
| .0005 | 1.731618145 | 1.776370254 | 1.831328620 |

[One-Grid | Exact rational optima rounded to nearest, n=20 fixed Vx, T=0, 139 marks, 0≤h≤2, 021 pooling. Stationary witnesses attain bounds valid for arbitrary complete starts. No global S condition. The sample decimal is a target.]

**What to save.** The last column only needs the pooled second factorial moment of a uniformly chosen half on the four rows to reach its design Poisson value. This is a useful intermediate test if one can transfer that moment without the full histogram. The independent witness has mean D² = 38750/7363 and mean S=0 there. No inference of independence from marginals is needed.

**Why sharp.** With g interpolating j(j−1), minimize Σ W g(2μh)/4 with those four h fixed at 1. Mark prices in the replay give equality by checking integer knots and both endpoints. Rounding twice the mean to N and independently tossing each hit into one of two cups, then repeating the pair in uniform phase, attains both caps together. The last column replaces those four terms by Σ₄ W μ², adding exactly **21559/216216**. Use i.i.d. Poisson rows there.

For the middle column use 021's X price on the four rows. Round X to adjacent integers. For totals 4,5,6,7 start from 1111, 2111, a 2:1 mixture of 2211 and 2121, and 2221 respectively, repeated in uniform phase. Mean S is zero and mean D² is 0,1,4/3,1 respectively. Mix each toward (X,0,0,0) to reach 4.98 exactly, preserving zero S. On these period-four laws zero mean S gives mean F−E = 4.98/4−μ. On all other lists change a common fraction of fair splits to (N,0) to balance both pooled caps. The fractions are .003508 and .003747 rounded.

[Means and prices](../../../shared/tables/r37_design.json) · [Rational replay](../../../shared/tables/r37_design_replay.py) · [Setup](../../../shared/tables/r37_mark_radius.py)

**tried-to-break:** Imposing zero mean S and exactly 4.98 separately on each of the four rows leaves the middle price unchanged. Even requiring independent Poisson processes on the four rows leaves the last price unchanged.
