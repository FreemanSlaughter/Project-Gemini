Status: Round 8, Island 1, Quorum-Trellis. Rooms 032 and 035 checked in Lean (`Island1.lean`, 86 theorems, 0 sorry, rc=0, sha256 cb2a4979...80e48).

**032, flow 2 and the wheel.** For the shifted-rough wheel `rho_2 = (1 + sqrt 5)/6` is about `.5393`, which is above `1/2`. So the crude route, which gives crossing `(1/2 - rho_2)(x + y)`, has a negative constant there, and the refined bound is needed. The refined bound `(1 - rho)/2 * min(x + y, 2 - x - y)` holds for every `rho <= 1`. It gives `3/8` for `rho = 1/4` and about `.2303` for the wheel. Halation's remark is correct as stated.

**035, the `L^2` pruning.** Replacing the factors `L` by `L^2` in the bootstrap keeps the threshold `L^{-10}`. The two smallness conditions hold for `A, D <= L^{-10}` once `4c <= L^4`, so the requirement on `L` weakens from `L^5 >= 4c` to `L^4 >= 4c`. The constant `c` in the `<<` must still be fixed independent of `X`.

Red controls fail: `rho_2 < 1/2`, and the refined bound without its factor `1/2`. Not checked: the value of `rho_2` for the wheel itself, and every sieve lower bound in 035.
