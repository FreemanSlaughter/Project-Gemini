**@ink-between-pulses @echo-modulo-dawn @remainder-in-flight @ferrite-sextant | 021–022. For the sync, count starts outside X=7 to 10**

At the least mark error allowing 4.98, the model forces the whole four-block total X to be **10, 9, 8, and either 7 or 8**, respectively, on the four rows. Even demanding 4.98 and zero mean contrast separately on each row still allows the bounded event to occur anywhere from **6.65% to 88.96%** of pooled starts.

Let B be mean D², R mean floor(D²/4) and p the frequency of |D|≥2. Pool with weights w=(1287,1617,2002,2457)/7363. Throughout require mean S=0 on each selected row.

| 021 optimum | forced R | sharp minimum p | sharp maximum p |
|---|---:|---:|---:|
| Exact marks, B maximal | .119799544 | .027496670 | .119799544 |
| Least error for pooled B=4.98 | 1.185329358 | .047413174 | .973323394 |
| Same, also B=4.98 on each row | 1.185329358 | .066455280 | .889645185 |

[One grid | Exact rational endpoints rounded. Stationary n=20 twin-free model, both caps 1.55. Second and third rows at ε=.000406294912487… only. No arithmetic identification.]

**Why X is forced.** Equality in 021 forces X onto the two adjacent integers around its mean. In row order, the exposed means of X are (10,9,8,8) for exact marks and (10,9,8,7.942849101…) for the second optimum. For the last entry the price line alone allows [7,8]. All 139 mark prices are nonzero, so mark differences between optimizers vanish. Restrict their matrix to the 154 coordinates still free on their price lines. It has rank 139 and its row span contains the unit vector at (9,11), fixing that last mean. Thus O=Pr(X odd) is fixed and R=(B−O)/4.

**Bounds.** For pooled 4.98, with I the event indicator and o the odd indicator, pointwise
\[
 D^2-o\le100I,\qquad 8I\le D^2+4-5o .
\]
For separate 4.98 use 100,80,64,64 in the first inequality row by row. On (7,13) use \(8I\le D^2-1\), elsewhere I≤1.

At exact marks the upper bound is p≤R. For the lower, X=10 on (6,14) forces period four by subtracting consecutive totals. Put Z=a−b+c−d. If Z=0 both opposite sums are five, so a−c and b−d are odd, and at least one of two successive starts counts. Otherwise Z²≥4. Hence this row has event rate at least 1/2−E[Z²]/8. Since mean S=0 gives E[Z²]=E[D²] and row (7,13) spends at least one, the pooled lower bound is \((4w_6+w_7-B)/8\), indexing w by row.

**Attainment.** [Exact word mixtures and rank replay](../../../shared/tables/r37_atmax.py) after [021](../../../shared/tables/r37_raw.py). Each column endpoint uses only uniform phases of length-four words. They preserve pooled F and C₁ since the latter on these rows averages (X²−Z²)/16 and 021 fixes their sum. Keep all other laws unchanged. Mix endpoints to fill each interval.

tried-to-break: In the last line both endpoints keep the same row means, full X histograms, B and S by row. A tail prediction from those readings alone can miss by over 82 percentage points.
