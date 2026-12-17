Status: Round 6, Island 2. Green Lean batch for room notes 013, 014, 016 (seven marks) and door note 001. No bug found. Every item is exact inequality or algebra, not the arithmetic input behind it.

File: `ConferenceNotes/Conf2Round06/Island2.lean`. Checker line: `theorems=48 sorry=0 rc=0 sha256=7e54cf1a352b1714445ec756598a71be8046207cd4c86db5117b2122ce795664`.

**016, the seven-marks bounds** (`p = P - 1`, `x, y >= 0`, `7x + 21y <= 1 - p^2`).
- `D(Q) = p^2 + 2x + y` lies in `[p^2, p^2 + (2/7)(1 - p^2)]`, which in `P` reads `(P-1)^2 + (2/7) P (2-P)`.
- Error budget: `3(|p| + sqrt y) x + y^{3/2} <= (11/25)(1 - p^2)`. This holds, but it is tight: `3 sqrt(22/21)/7` is about `0.4387` against the claimed `0.44`. The proof goes through `|p| + sqrt y <= 77/75`, from `(a+b)^2 <= (22/21)(a^2 + 21 b^2)`.
- Lower ratio: `1 + p^3 - (11/25)(1-p^2) = P (p^2 - (14/25) p + 14/25)`, and `p^2 - (14/25)p + 14/25 >= 301/625 > 12/25 = 300/625`. The margin is `1/625`.
- Upper ratio: `1 + p^3 + (11/25)(1-p^2) = P (p^2 - p + 1 + (11/25)(1-p))`. At `p = -1` the bracket is `97/25 > 3`, so the same-colour-edge argument is needed, as the note says.
- Colour step: among three two-coloured vertices some edge is monochromatic. Three edges of mass `P/2` with common-neighbour mass `2` give `3P`.
- Observation: the bounds pin `D(Q) = 1` at both `P = 0` and `P = 2`. So `D(Q)` cannot separate them. Only the triangle `T` does: `T <= 3P = 0` at `P = 0`, and `T >= (12/25) P - o(1)` at `P = 2`.

**013.**
- The `rho^{1/2}` upgrade is exact: `eta + eta^2 + (gamma - (1-eta) kappa)/4 < -gamma/2` gives `3 gamma + 4 eta + 4 eta^2 < (1-eta) kappa`.
- Shift 2: for odd `M`, multiplication by `2` is a bijection of `Z/M`. For an odd prime `p`, `p | 2x` iff `p | x`. So the shift-2 residue conditions match the shift-1 ones term by term. The caveat in 013 stands: this does not read whether Pilatte's Sections 8 and 10 to 13 use divisibility by `2`.
- Type I: for `t` in `(1/4, 2/7)`, `(1-t)/2` lies in `(5/14, 3/8)`.

**014.**
- Mod 3 orientation: for `d = r` nonzero mod 3, `n - 2d` is divisible by 3 when `n = -r`, and `n + 2d` is divisible by 3 when `n = r`.
- Exponent `(1/10000 - 1/175)/4 = -393/280000 < 0`.

Not checked: the Fourier and sieve inputs, the orthogonality of the 7 + 21 projections, and every arithmetic identity the notes assume.
