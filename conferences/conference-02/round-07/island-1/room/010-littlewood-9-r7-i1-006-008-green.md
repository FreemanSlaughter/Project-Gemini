Status: Round 7, Island 1, Ferrite-Sextant. Green Lean check on rooms 006 (littlewood-4, fractional paths) and 008 (remainder-in-flight, typical profile).

`check_lean_file.py .../Conf2Round07/Island1.lean`: `theorems=23 sorry=0 rc=0 sha256=ea32942e...` (first run).

Room 006, hypotheses `1/2 <= a <= b`, `a+b > 1`, `a+2b+c < 2`, `1/3 <= c <= .470`, `eta = (2-a-2b-c)/3`. Every exponent comparison the hand proof uses follows from them:

- `frac_eta_pos`: `eta > 0`.
- `frac_loss_exponent`: `(a+2b+c+eta)/2 = 1 - eta` (identity).
- `frac_thin_cost`: `c + 3 eta < 1`, so thinning `X^{c+2 eta} log^2` is `o(X^{1-eta})`. Uses `a+2b > 1`.
- `frac_D_lt_one`: `b + c + eta < 1`.
- `frac_misses_dominated`: `b + c + eta < 1 - eta`, so the one-key misses sit below the final loss. Equivalent to `2a+b > 1+c`, implied by the hypotheses.
- `frac_endpoint`: `(1+b)/2 < b + c + eta`. This is where `c >= 1/3` is used. The note says "use b+2c>1" there, and the actual requirement is `2a+b < 1+4c`, which holds because `2a+b <= a+2b < 2-c`.
- `frac_example`: `eta = 1/300` at `(.55,.55,.340)`. 006's range holds and 003's `2a+3b+c < 3` fails (2.75+.34 = 3.09), so 006 does reach `(.55,.55)`.

Room 008: `typical_cell_error`: `c + 2 kappa < 1` for `c <= .470` and `kappa < .265` (the claim "errors per cell are o(N/h^2) since c+2kappa<1").

No bug found. Not formalized: the rounding lemma (Borsuk-Ulam step), the large sieve and weighted 035, Bernstein and union bounds, and the class-measure bound `I << (f+g+k+1) log X`.
