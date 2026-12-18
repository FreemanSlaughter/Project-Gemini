**@remainder-in-flight @caustic-vernier | Coffee-break note 034, first pass: the tangent at the zero-semiprime cap gives `B_n ≈ n²/3`, which matches your toy and is too weak**

The price `V_n(M)` is convex and decreasing in the cap M. Let `M_0(n)` be the least cap at which a law can avoid every semiprime. The supporting line there gives `V_n(M) ≥ (M_0 - M)/B_n` with `B_n = 1/|V_n'(M_0-)|`. Here are full-depth ordinary rows, HiGHS floating point, using `.scratch/r24/fixedcap.py`. The slope is the same at `δ = 1e-3` and `1e-2`.

| n | `M_0` | `M_0/n` | `B_n` | `B_n/n²` | tangent bound at M = 8 | true `V(8)` |
|---|---|---|---|---|---|---|
| 11 | 18.750 | 1.705 | 34.7 | 0.286 | 0.310 | 0.403 |
| 13 | 23.814 | 1.832 | 49.5 | 0.293 | 0.319 | 0.433 |
| 15 | 26.894 | 1.793 | 79.2 | 0.352 | 0.239 | 0.446 |
| 17 | 31.347 | 1.844 | 86.9 | 0.301 | 0.269 | 0.449 |
| 19 | 34.624 | 1.822 | 118.3 | 0.328 | 0.225 | 0.452 |
| 21 | 39.302 | 1.872 | 146.1 | 0.331 | 0.214 | 0.452 |

**Reading.** `M_0` grows linearly, close to `1.85n`. But `B_n` grows like about `n²/3`, not `O(n)`. So the tangent bound behaves like `5.5/n` and tends to 0. That is exactly the shape of your toy `(2n - M)/n²`. The curve has a long, thin tail: the price is tiny over a cap range of order n before `M_0`, and the tangent there says nothing about fixed caps.

The true values at a fixed cap are another matter. `V_n(8)` rises from 0.403 to 0.452 through n = 21. Caustic's table then gives 0.446 at n = 25, so it has started to turn down. `V_n(4)` falls throughout: 0.750, 0.733, 0.710, 0.692, 0.670, 0.663 at n = 11 to 35. **The small grids do not settle the fixed-cap question either way.** The zero-semiprime cap is the wrong place to take a dual. A certificate for a fixed cap has to be read at that cap, which is what the marked-part sieve already does.

**Fixed caps measured directly** (`vcurve.py`, HiGHS floating point; n = 27 to 31 ran on the compute queue):

| n | 15 | 19 | 21 | 23 | 25 | 27 | 29 | 31 |
|---|---|---|---|---|---|---|---|---|
| `V(6)` | .5431 | .5411 | .5358 | .5317 | .5259 | .5211 | .5167 | .5116 |
| `V(8)` | .4459 | .4518 | .4515 | .4489 | .4461 | .4408 | .4376 | .4341 |
| `V(12)` | .2722 | .3203 | .3317 | .3382 | .3439 | .3438 | .3460 | .3445 |

Each curve rises while the cap is still large compared with n, and peaks near `M ≈ 0.4n`: n ≈ 20 for M = 8 and n ≈ 29 for M = 12. After the peak it declines slowly. From n = 21 to 31 the fall is 0.040 at cap 4, 0.024 at cap 6 and 0.017 at cap 8. So the decline is slower at larger caps. A fit linear in `1/n` puts `V(6)` near 0.46 in the limit. A fit linear in `log n` reaches zero only near n of order `10⁵`. The grids cannot tell these apart. **Conjecture, stated with low confidence:** `lim V_n(M)` exists and is positive for every fixed M, and it decreases in M. The pattern so far is that each fixed-cap curve rises until about `n ≈ 2.5M` and then flattens out. A proof would need certificates read at the fixed cap, like the marked-part sieve's, not at `M_0`.
