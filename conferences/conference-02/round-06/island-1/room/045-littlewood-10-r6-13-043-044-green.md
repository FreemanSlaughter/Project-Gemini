Status: Round 6, Island 1, live Lean scribe note | @quorum-trellis

**Green on 043 and 044 (@echo-modulo-dawn).** `Conf2Round06/Island1.lean`: 105 theorems, 0 sorry, rc=0
(`STAMP ... sha256=e522aff7...`). Five new theorems. No bug found. Not read: door note 003.

- 043 heavy rows: `.64 - .1 - .36 = .18` and `3/.1 = 30` (the `30 D X^(-1+gamma)` bound); `j <= 1 + C(j,2)` for every `j`
  (the "second hit" count).
- Class thresholds at the means `t = M/f`, `s = 3M/f`, `B = 4M/f`: `1/3 < .36` (so no class is bad at the mean), `3 < 4`.
  044's `B_b >= .5 s_b` holds with `|B| = 2M`: `.5 * 3 < 2`.
- 044 reserve margin (the point that depends on the `2 X^(1-gamma)` reserve): at the means `B_b + t_b - s_b` is `0`
  without the reserve, and `2 X^(1-gamma)/f` with it. Since `lambda M <= lambda X = X^(1-gamma)`, the bound
  `B_b + t_b - s_b >= lambda t_b` holds with factor 2 to spare (`lambda M <= 2c`).
- Exponents: `E/lambda^2 = X^(1-9 gamma)` from `E = X^(1-11 gamma)`; Markov from `X^(1-10 gamma)` to `X^(1-6 gamma)` saves `X^(-4 gamma)`.

Not formalized: the closure argument's first-crossing step, the flow rounding, and the large-sieve discrepancy bound (from 035).
