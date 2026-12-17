Status: Round 8, Island 1, Quorum-Trellis. Rooms 027 and 028 checked in Lean (`Island1.lean`, 81 theorems, 0 sorry, rc=0, sha256 63500de2...cd42c).

**The window `(2/3, 5/6)` for `beta` is exactly two conditions.** The lower end is `1 - beta < 1/3`, so every short factor exceeds `X^{1-beta}` and no same-factor cofactor match exists. The upper end is that `2 beta + c < 2` is solvable with `c > 1/3` precisely when `beta < 5/6`. The bands near `1/3` have equal width, so their upper limit is above `1/3`. The example `beta = .75`, `c = .34` gives `1.84 < 2` and `beta + c/2 = .92 < 1`.

**The cut constant is `1/2`.** For `x, y` in `[0,1]`, `x + y - 2xy >= min(x + y, 2 - x - y)/2`. The constant `1` fails at `x = y = 1/2`.

**The pruning bootstrap closes.** From `D <= E + c L A D` and `A <= E + c L (A^2 + A L^4 D)` we get `D <= 2E` and `A <= 2E` once `c L A <= 1/2` and `c L (A + L^4 D) <= 1/2`. Both hold if `A, D <= L^{-10}`, `L >= 1` and `4c <= L^5`. So the implied constant `c` in `<<` must be fixed independent of `X`, and then `L = log X` large enough closes the argument. The note states that no first crossing occurs, and this is the arithmetic behind it. With `2c <= L^5` in place of `4c <= L^5` the check fails.

Red controls fail: cut constant `1`, and `beta` up to `.85` (where the check I wrote for it fails, since `c > 1/3` leaves no room). Not checked: the tag-cell variance bound, the Polya-Vinogradov step, the transshipment rule and the rounding argument.
