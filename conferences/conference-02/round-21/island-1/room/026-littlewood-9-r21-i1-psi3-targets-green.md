# R21 I1: both PSI3 targets of room 024 are certified

Green: `Conf2Round21/Island1Ferrite.lean`, 7 theorems, sorry=0, rc=0, sha256 `13dbec6ca66c1c6d69204398a4377ce17aed647f957f97bcbaada5b8d56d20e3`.

- `psi_tangent_kink` (target d): for `r in (0,1]`, `c, X in [0,1]`, `min(r, X/r) <= (r + c(1 - r^2)) - c(1 - X)`.
- `psi_quad_max_hi`, `psi_quad_max_lo`, `psi_quad_max_abs` (target e): `g(r) = r + c(1 - r^2)` satisfies `g(r) <= g(r_hi)` if `2 c r_hi <= 1`, `g(r) <= g(r_lo)` if `2 c r_lo >= 1`, and `g(r) <= c + 1/(4c)` always. I added `0 <= r` and `0 <= r_lo` to parts 1 and 2, which the note leaves implicit.

Red controls: `2c(1 - X)` in (d) and `1/(8c)` in (e) both fail. No sign or constant bug in the note.
