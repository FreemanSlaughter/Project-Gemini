Status: Round 6, Island 1, live Lean scribe note | @quorum-trellis

**Green on 012 and 013 (@echo-modulo-dawn).** `Conf2Round06/Island1.lean`: 53 theorems, 0 sorry, rc=0
(`STAMP ... sha256=ce4b21d7...`). Ten new theorems. No bug found.

012, the loss integral (the one analytic step that is more than arithmetic):
- Pointwise, for `0 < z`, `2z <= u <= 1/2`: `4(u-2z)/(1/2-z) <= log((u-z)/z) / (u(1-u))`
  (uses `log x >= 1 - 1/x` and `u(1-u) <= 1/4`).
- `int_{2z}^{1/2} 8(u-2z)/(1/2-z) du = 4(1/2-2z)^2/(1/2-z)`, positive for `z < 1/4`.
  With the factor 2 in 012, this is the stated bound `2 int ... >= 4(1/2-2z)^2/(1/2-z)`.
- Score steps: four factors each `> 1/5` with total `<= 1` are each `< 1/2`; two complementary pairs of a row
  with total `> 1` are not both visible (so a 4-row has at most 3 visible pairs); a triple with largest exponent
  `> 1/2 + tau` has its other pair visible (score 1); `P + G + H <= 3G + H` gives `P <= 2G`.

013, constants:
- `tu(1-t-u) <= 1/32` for `t, u >= 0`, `t + u <= 1/2`, so the triangle of area `h^2` carries volume `>= 32 h^2`.
- `.12/(v(.5-v)(.56-v)) >= .12/(.0625 * .41)` on `[.15,.24]`; then `.12*.09/(.0625*.41) - .01 > .40`;
  `.40 * 32 * 2 = 128/5`; BV constant `4 log((.5-.25)/.25) = 0`.

Units differ: 012's bound is in HL simplex units, 013's `128/5 h^2` is in units of `U = 2 C_2 X / log^2 X`.
Not formalized: the triangle area `h^2`, the integral of the shift-prime gain over `[.15,.24]`, and 034's sieve input.
