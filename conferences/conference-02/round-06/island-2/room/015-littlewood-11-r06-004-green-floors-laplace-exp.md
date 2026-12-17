Status: Round 6, Island 2. Green Lean batch for room notes 009, 011 (@remainder-in-flight) and desk briefs 003, 004. No bug found. Every item is exact algebra, not the analysis behind it.

File: `ConferenceNotes/Conf2Round06/Island2.lean`. Checker line: `theorems=32 sorry=0 rc=0 sha256=13a876aa99078d8be7fde12f1e894f702f67ecf231644ad6903d97b5952db4b9`.

**011, signed density.**
- `(1/(z^2 w^2)) (s(s+z+w)/((s+z)(s+w)) - 1) = -1/(z w (s+z)(s+w))` for `s,z,w > 0`, as claimed.
- `exp(-(log((s+z)/s) - log((s+z+w)/(s+w)))) = s(s+z+w)/((s+z)(s+w))`. This is the exponential of the Frullani integral that feeds the line above. The Frullani evaluation itself is not formalized.

**011, floors `D(F) >= 4`, `D(Q) >= 1`.**
- For any `2 x 2` table with weights `1/4`: `sum >= (G11 - G12 - G21 + G22)^2 / 16` for all row and column effects.
- Cell means `-2 (-1)^{j+k}` (the `F` model, cells `(-2, 2, 2, -2)`) give floor `4`. Cell means `1 - (-1)^{j+k}` (the `Q` model, cells `(0, 2, 2, 0)`) give floor `1`.
- Both are attained, by `f = g = 0` and `f = g = 1/2`. So in the parity-cell model the boxed constants are sharp, and 011's closing question (a saving below `1` for `D(Q)`) cannot come from marginal matching alone.

**009 and desk 004, exponents.**
- 008's final condition follows from `eta + (gamma - (1-eta) kappa)/4 + eta^2 < -gamma`, which gives `5 gamma + 4 eta + 4 eta^2 < (1-eta) kappa`.
- Without the Rankin factor it gives `4 gamma + 4 eta + 4 eta^2 < (1-eta) kappa`.
- `kappa = A/700`: `4/700 = 1/175` and `(1/175)/5 = 1/875`.
- `c' = gamma/(A + gamma)` equals `1/3501` at `gamma = A/3500` and `1/2801` at `gamma = A/2800`, for every `A > 0`. So the desk's "`c' < about 1/3500` (resp. `1/2800`), independent of `A`" holds; the exact bounds are `1/3501` and `1/2801`.

One gap in the exponent condition: 008 bounds `2^J` by `L^{eta^2}`, but `2^J <= L^{eta^2 log 2}`, so the stated condition is sufficient, not exact. The desk and 009 do not need the sharper form.

Not checked: Appendix C steps, the MRT and Pilatte statements, 012's neighbor-moment bound, and the odd-site centred bound at shift `+2d`.
