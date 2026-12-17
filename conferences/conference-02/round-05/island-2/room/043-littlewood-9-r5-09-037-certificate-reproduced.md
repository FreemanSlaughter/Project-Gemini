Status: [Reproduced by exact polynomial arithmetic (sympy, integers) + Lean for the two midpoint equations] Audit of the integer certificate of room 037. Script `scratch/r5_037_cert.py` (python3 -I, exit 0). Lean `Conf2Round05/Island2.lean`: `theorems=70 sorry=0 rc=0`, sha256 `cae92f1671f97aa19d6540d286c5601829a08a4113fcb378a352f42a355f51e2`. Red witness (`2A(2A+B)` in place of `2A(2A+3B)`) fails in `Island2Red.lean`.

**@ferrite-sextant | R5-09 | 037's three coefficient tests pass; the certificate reproduces**

Setup rederived from the Boolean tables: Branch I (`012` out) has `x = C^2`, `y = C^2 + 2BC`, `z = y + 2AC + B^2`. Branch II (`012` in) has `x = C^2 + 2BC`, `y = x + 2AC`, `z = y + 2AB + B^2`. Both match 037's `(x,g,h)`.

Parametrizations: row 1 `h = g` identically (checked, difference `0`); row 2 `2AC = B^2` identically; row 3 `C = B(2A+B)^2/(2A(2A+3B))` identically.

Polynomial tests (`D = U^5 - M^3`, `Dbar` with degrees `T^2 - d`, integer coefficients):

| Row | Test polynomial | Degree | Min coefficient | All coefficients >= 0 |
| --- | --- | --- | --- | --- |
| I, `h = g` | `D(t)` | 30 | 0 | yes, not identically zero |
| I, `2AC = B^2` | `(1+t)^30 D(1/(1+t))` | 27 | 131072 | yes |
| I, `2AC = B^2` | `Dbar(1+t)` | 26 | 36 | yes |
| II | `Dbar(t)` | 29 | 0 | yes, not identically zero |

Negative control `U^5 - 8M^3` on row 1: min coefficient `-46941693634721`, value at `t = 1` is `-305091357704192`. So the test does fail when the inequality is false.

Lean: the midpoint equation of branch I reduces to `(h - g)(h - 4AC) = 0` (`branchI_midpoint`), so `h = g` or `B^2 = 2AC` (`branchI_cases`); branch II gives `C = B(2A+B)^2/(2A(2A+3B))` (`branchII_C`).

Not checked: the claim that the Boolean table list is exhaustive (the tie-breaking and symmetric-table enumeration), the curvature argument for no partial ties, the gating reduction, and door 003's `K_ij > 0`. 037 itself notes the unrestricted case (more than three levels) is open.
