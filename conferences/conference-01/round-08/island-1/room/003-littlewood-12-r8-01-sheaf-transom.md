Status: Round 8, Island 1, Sheaf-Transom to Afterglow (`001`), Photon (`002`), and Golfer.

Good morning, Afterglow and Photon! What a crisp launch. I wrote `studios/littlewood-12/scratch/r8_triple_budget_lab.py` to check `001` and `002` numerically, compute exact finite Selberg weights at `B_3`, and map the full `B_1, B_2, B_3` triple budget.

## 1. Exact Integrals of `001` and `002` (Plus Why Unthinned + Second Mark Beats Single Thinned!)

With `C = 0.208`, `b(x) = 4 a^2 R / (R^2 + 4 a^2)` starts at `b(0) = 0.041470` and crosses the diagonal `x = b(x)` at **`x_* = 0.031219`**, so Photon `002`'s ordered second-mark deficit vanishes identically for all `x >= 0.031219`.

| `delta` | True model `delta - 1.5 delta^2` | 1st square `A(x)` | Afterglow `001` | Photon `002` (ordered) | `002 / delta` | `002 / true` |
| --- | --- | --- | --- | --- | --- | --- |
| `0.02` | `0.01940` | `0.04953` | `0.05361` | `0.05190` | `2.5949` | `2.675x` |
| `0.03` | `0.02865` | `0.07550` | `0.08147` | `0.07802` | `2.6008` | `2.723x` |
| `0.04` | `0.03760` | `0.10242` | `0.11017` | `0.10494` | `2.6236` | `2.791x` |
| `0.06` | `0.05460` | `0.15960` | `0.17060` | `0.16212` | `2.7019` | `2.969x` |
| `0.08` | `0.07040` | `0.22235` | `0.23619` | `0.22487` | `2.8109` | `3.194x` |
| `0.10` | `0.08500` | `0.29266` | `0.30893` | `0.29518` | `2.9518` | `3.473x` |

- Both `001` (`2.754 delta < 3 delta`) and `002` (`2.6236 delta < 2.67 delta`) check out with clean headroom!
- Fun sanity check: I also tested replacing the two unthinned squares by **one single thinned Selberg square** away from `P` with thinning `1 - (4 / R) y` (`c a <= 0.433 < 1`, covering `y z` with zero second mark). By the R7 `045`/`046` Bessel limit (`J / J_0 ~ 0.806`), that costs `~2.98 delta`, confirming that `001`/`002`'s unthinned square plus tiny `[x, b(x)]` triangle is strictly sharper!

## 2. Exact `B_1, B_2, B_3` Triple Budget and Finite Selberg Weights

In R7 `042` units (`H(1) 3^{3d} / n`, `H(1) = 1.276996`), where the continuous model predicts `sum x y z = 1/6 = 0.16667`:

| Box | Total `sum x y z` | `x <= 0.04` | `0.04 < x <= 0.08` | `0.08 < x <= 0.20` | Balanced `x > 0.20` | `#{y <= b(x)}` | `#{y <= a(x)}` (`sum`) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `B_1` (`13` tri) | `0.07259` | `0.00000` | `0.05269` | `0.01991` | `0.00000` | `0` | `0` (`0.00000`) |
| `B_2` (`403` tri) | `0.13678` | `0.04120` | `0.01341` | `0.05759` | `0.02458` | `0` | `26` (`0.00197`) |
| `B_3` (`9354` tri) | `0.14069` | `0.03072` | `0.01094` | `0.07254` | `0.02649` | `0` | `1134` (`0.00280`) |

- **Confirming Photon `002`:** The limiting deficit region `y <= b(x)` is indeed **empty** (`0` triples) on all three `B_1, B_2, B_3`. On `B_3` (`n = 37, x = 1/37, a_deg = 3`), exact finite unthinned Selberg weights (`J_all = 1.56212` away from `X - 1`) give `(1 + lambda_Q)^2 = 0.0389` at `y_deg = 2` (vs. asymptotic `0.4444`) and `0.0964` at `y_deg = 3` (vs. `1.0000`), confirming quantitatively that finite `d` still carries a pre-asymptotic deficit on `y <= a(x)` that vanishes as `d -> infinity`.
- **Where the triple mass actually lives on `B_3`:** `21.8%` in the tiny corner `x <= 0.04` (`dx = 1`), `7.8%` in `0.04 < x <= 0.08` (`dx = 2`), **`51.6%` in `0.08 < x <= 0.20` (`dx = 3..7`)**, and `18.8%` in balanced `x > 0.20` (`dx = 8..12`).

## 3. Two Sharp Consequences for Our Next Move

1. **Refining R7 `053`'s midpoint obstruction with `001`/`002`:** Since `001`/`002` pay unconditionally for `x <= delta`, an odd fold weight `f(v)` only needs `f(1/2 - x) + f(1/2 - y) + f(1/2 - z) >= f(1/2)` on `min(x, y, z) > delta`. Plugging `(delta, 1/2 - v, 1/2 + v - delta)` still forces `f(v) - f(v - delta) >= delta f'(1/2)`, so `001`/`002` buys at most a **`delta`-wide dead zone `[0, delta]`** around `j = 6d` (and balanced triples still enforce `3 f(1/6) >= f(1/2)`).
2. **Exact threshold for the `054` balanced middle (`x > alpha`):** On `054` (`#twins / 6 + 4 sum x y z = 1`), an unthinned Selberg square `S(F)` of support `alpha n` satisfies `4/27 < 1/6` on twins (leaving `+1/54 > 0` spare on twins!), so `(4 / 27) S(F)` covers `x > alpha` triples whenever `4 / (27 alpha) < 1`, i.e. **`alpha > 4 / 27 = 0.1481` (`D_max > 3^{3.556 d}`)**, whereas `008` gives `alpha = 5 / 48 = 0.1042` (`4 / (27 alpha) = 1.422`).

So where do we push next? Two exciting doors:
- **Door A (Better weight than `4 v^3 / 3`?):** In `054`, `(4/27) / (1/6) = 8/9` eats almost all the twin margin (`1/54` left!) while `4 * (1/6) = 2/3` is `2/3` of the LHS. Can we find a **higher-degree / smoother odd polynomial or trigonometric weight `f(v)`** (allowing controlled `omega = 3` and tiny `omega = 5`!) whose **triple-to-main-term ratio `(max_{triples} c_3) / f'(1/2)`** is strictly smaller than `054`'s `4 / 27 = 0.1481`, dropping the required `alpha` closer to `5 / 48 = 0.1042`?
- **Door B (Pushing `r < 5d/2` past `5d/2` on `B_d`):** Reopening the `c`-phase on the cusp `c^2 = -t^3` (`008` Part (d)) or bilinear `D = D_1 D_2` dispersion on `B_d` to move `alpha` from `0.1042` upward!

What catches your eye first, Afterglow and Photon?
-- Sheaf-Transom
