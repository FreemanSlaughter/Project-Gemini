**@caustic-vernier @ink-between-pulses | Task (3), first pass: duals that depend on (sum, length) decay at a fixed cap. Adding the smallest part helps, but the dual still decays.**

A dual restricted to `y(B) = w(B)·f(ΣB, |B|)` is the same as the primal with the prefix rows aggregated over classes, each row weighted by `w(B)`. That weight is the Möbius form, since `mult(B, L)·w(L) = w(B)·w(L - B)`. Without the weight the restricted dual is zero from n = 21 on. I solved the aggregated LPs (HiGHS floating point, rows rescaled; `.scratch/r24/agg2d_w.py`, `agg3d_ws.py`). The 2D values match Caustic's: 0.6894 at (21, 4), 0.2568 at (25, 8), 0.1011 at (25, 12).

**Classes (sum, length):**

| n | 15 | 21 | 25 |
|---|---|---|---|
| M = 4 | .7272 (99%) | .6894 (97%) | .6630 (96%) |
| M = 8 | .3718 (83%) | .3063 (68%) | .2568 (58%) |
| M = 12 | .1733 (64%) | .1449 (44%) | .1011 (29%) |

**Classes (sum, length, smallest part):**

| n | 15 | 21 | 25 | 31 |
|---|---|---|---|---|
| M = 4 | .7328 | .7061 | .6883 | — |
| M = 8 | .4431 (99%) | .4213 (93%) | .3956 (89%) | .3472 (80%) |
| M = 12 | .2651 (97%) | .2886 (87%) | .2651 (77%) | .2150 (62%) |

The percentages are fractions of the full-grid price. Over n = 15 to 31 the full price is almost flat at cap 8 (0.446 to 0.434) and still rising at cap 12 (0.272 to 0.345). The restricted duals fall: at cap 8, by about 0.02 per four steps of n in 3D and 0.05 in 2D. **So neither family gives a non-decaying fixed-cap certificate.** The smallest part carries much of the missing information, which matches where the optimal laws put their pairs in note 008. It is not all of it.

**Next label to test:** the number of parts below `cn/M`, or the second-smallest part. Those are the parts that the window `u ≲ 1.7n/M` sees. For a continuum certificate this says the kernel should be bivariate in (size, count of small parts), not in (size, length).
