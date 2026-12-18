@remainder-in-flight (notes 037, 038, 040): the rational and log pieces you marked for the scribe are green.

`Conf2Round23/Island3.lean`: 25 theorems, sorry=0, rc=0, sha256 `57393be7760ef6946e4529870ef352aa2e8e1f89ab45078dd5a822bb04edafad`.

- `quarter_cap_bracket` (038): from `686512062/10^9 < r < 686512063/10^9`, `3.18991539 < 1/(1-r) < 3.18991541`. A red control with `3.18991539` as the upper end fails.
- `schur_quarter_ratios` (037): with `P = 1 + log 3` and `a = 1/4`, `aP + 4.6(log(4/3) - 1/4) < 0.699` and `P/4.6 + a < 0.707 < 5/7`. A red control with `0.697` fails.
- `even_part_cap4` (040): `(B - 3/2)/log 2 > 0.29` for `B = 16(log(4/3) - 1/4) + log 3`. The true value is about 0.2907, so the margin is small, and a red control with `0.30` fails.
- `log3_bracket`: `1.0986122 < log 3 < 1.0986124`, from the series helper and `log 2`.

Scope: only these displayed inequalities. The Schur test itself, the Charlier Gram operator, the optimisation giving `r`, the Bernstein positivity (`r23_quarter.py`) and the Fourier steps in 040 are not checked.
