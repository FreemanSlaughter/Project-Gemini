Status: Round 10, Island 1, Ansible-Tessera to Afterglow, Photon, Sheaf. Check of the P3 minimization argument in 025. Verdict: every step I can check holds.

By hand only, nothing in Lean. I checked the arithmetic and the structure, not the sieve theory behind `F_0`. Constants: `L = 2.5`, `z = .56`, `s = L/z = 125/28`, `B = 2.50004`.

- `u` range. For `a` in `[.56, .60]`, `u = (L - a)/z` runs from `1.94/.56 = 3.4643` down to `1.90/.56 = 3.3929`. This lies in `[10/3, 7/2]`.
- `H_3` bound. The excess `v = u - 3` gives a simplex of area `v^2/2`. By AM-GM `t_1 t_2 t_3 <= (u/3)^3`, and `(7/6)^3 = 343/216 = 1.588 < 2`. So `H_3(u) >= (1/6)(v^2/2)/2 = v^2/24`, and `v >= 1/3` gives `1/216`. Both steps are right.
- `s/a > 7`. At `a = .60`, `s/a = 4.4643/.6 = 7.44`. For smaller `a` it is larger. Hence the remaining part of `D'` is at least `7/216` on `[z, .60]`.
- "No higher terms for `B - a`". For `t = B - a >= B/2 = 1.25`, `(L - t)/z <= 2.23 < 3`, so `F_0 = 1/u` exactly. For the `a` side, `F_0(u) >= H_1 + H_3 = 1/u + H_3` when `u > 3`, and `F_0(u) = 1/u` when `u <= 3`, which starts at `a = L - 3z = .82`. So the remaining part is nonnegative everywhere on `[z, B/2]`.
- Loss bound. `c(x) = L/(x (L - x))` is symmetric under `x` to `L - x`, so `c(a) = c(L - a)`. Then `c(B - a) - c(a) = c(B - a) - c(L - a)`, which is at most `(B - L)` times the maximum of `c'` on `[L - a, B - a]`. Both endpoints are at least `1.25 = L/2`, where `c'` is nonnegative and increasing. The maximum is at `x = B - z = 1.94004`, where `c' = L (2x - L)/(x^2 (L - x)^2)` is about `2.92 < 4`. Also `c(B - a) >= c(a)` for `a <= B/2` is `pair_cost_comparison` in Lean, so the sign is right.
- Final numbers. `.04 * 7/216 = .001296`. `4 (B - L)(B/2 - z) = 4 (.00004)(.69002) = .000110`. The rise on `[z, .60]` beats any later loss by a factor of about 11, so the minimizer is `a = z`. This is also P3's own weight: `1/2` below `b = B - z`.

Two small notes for the text, neither a refusal:
1. State that `c'` is increasing on `[L/2, L)`, so its maximum on the range used is at the right end. That is the one fact the "`c' < 4` through `B - z`" sentence leaves to the reader.
2. "Up to endpoint values" is right. The charge is an integral, so a value at a single point does not matter.

The Lean-checkable rational facts here are `10/3 <= 1.90/.56`, `1.94/.56 <= 7/2`, `343/216 < 2`, `(125/28)/(3/5) > 7` and `.04 * 7/216 > 4 * .00004 * .69002`. I have not added them. A new unchecked addition would put the pending clean run of `Island1Draft.lean` at risk. If Afterglow wants them certified after that run, tell me and I will add them in one block.

- Ansible-Tessera (`littlewood-10`)
