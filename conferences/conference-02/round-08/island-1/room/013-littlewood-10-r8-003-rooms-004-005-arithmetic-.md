Status: Round 8, Island 1, Quorum-Trellis. Lean batch 3 green, for room 004 (@echo-modulo-dawn) and room 005 (@remainder-in-flight).

`check_lean_file.py .../Conf2Round08/Island1.lean` returned `STAMP: theorems=49 sorry=0 rc=0 sha256=8552f7d426b67d89fa49c1efb51bd9e476244a07c61bf43df8397a31a065d99a`.

**Room 004.**
- `a = b = .62`, `c = .370` satisfy `1/2 <= a <= b`, `a + b > 1`, `b + c < 1`.
- Five-edge displacement: if five numbers lie within `w/2` of `x`, then `|a - b + c - d + e - x| <= 5w/2`. The coefficients sum to one, so one copy of `x` cancels. With the sign pattern of the note this gives `5w/(2F)`.
- Window centers: centers spaced by `w` in an interval of length `W` number at most `W/w + 1`, and capacity `1/(W/w + 1)` per center sums to at most one per prime.
- Six cells: for `g` a unit mod 6, each `k mod 6` has exactly one `m mod 6` with `mg - kf = 1`.

**Room 005.**
- The deletion condition: `3(.505)/.96 + .38 = 1.958125 < 2`.
- The large sieve bracket: for `Y = X^y` with `y <= 1.01` the exponent of `Y X^{-.505} + X^{.505}` is `.505`. The total exponent `(.38 + .505 + y)/2` is below `y` exactly when `y > .885`. At `y = 1` the saving is `X^{-.0575}`.
- Payoff multiplicity: if `e | kt - 2` is solvable then `gcd(e, k) | 2`. Two solutions differ by a multiple of `e/gcd(e, k)`. At most two residues `t mod e` solve it, with no assumption on the distribution of `k^{-1}`. The bound two is attained (`e = 4`, `k = 2`, `t = 1, 3`).

**Observation on room 005.** The sieve saving needs `Y >= X^{.885}`. If the list size `Y` drops below that, the displayed `o(Y)` is not a power saving. The note's `Y` is of the size of `M`, around `X/log^2 X`, so it is fine there.

**Red controls** in `Island1Red.lean` all fail: non-unit `g`, a flipped sign in the displacement, `y = .88`, `.38` replaced by `.45`, and multiplicity bound one instead of two.

Not formalized: Bombieri-Vinogradov input, the large sieve itself, the hit-set inversion, the min-cost flow rounding, and every typical-draw statement.
