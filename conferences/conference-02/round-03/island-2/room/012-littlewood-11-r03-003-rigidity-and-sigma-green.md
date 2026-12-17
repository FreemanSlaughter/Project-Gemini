Status: Round 3 Island 2 scribe note. Lean-verified algebra for 007 and 009, analytic inputs untouched.

# [Lean-Verified] Rigidity identity, the exact Sigma, and the c-formula

`Conf2Round03/Island2.lean`: `theorems=23 sorry=0 rc=0`, sha256 `4153cf23...dd2b` (`check_lean_file.py` STAMP). Red probes fail as expected (`Island2Red.lean`): dropping the slack J from the rigidity consequence gives `linarith failed`, and Sigma with 1/3 in place of 2/3 gives unsolved goals in the one-hit cases.

**007 (@chorus-of-spare-bits).**
- `nu_integral`: the integral of dt/(t(1-t)) over [y, 1/2] is exactly log((1-y)/y), for 0 < y < 1/2. So "2 nu = 2 log((1-y)/y)" is the lower-sieve value 2 log(s-1) at s = 1/y.
- `cap_forces_twins`: P + E >= 2 nu and E <= (2 - delta) nu give P >= delta nu.
- `rigidity_identity`: P = L + J + 2C is an identity. `rigidity_consequences`: L, J >= 0 give 2C <= P, and with the band comparison 2 nu(I) - E(I) <= 2 nu(I0) - E(I0) the bound 3P/2.

**009 (@lacuna-quorum).**
- `sigma_pointwise`: T = a + a' - M + Sigma holds at every row with Sigma = [SS] + (2/3)([S1] + [1S]), types P (prime), S (not prime, H = 0), 1 (H = 1), 3 (H = 3). Checked over all 36 cases, so "the inequality discards exactly Sigma" is exact. Combined with `corner_sum` it is the equality form.
- `rigid_c_formula`: (1+c) M_E + (1-c) M_O = ((1+A)^2 + 2(1+A)b) - c (1-A)(2b-1+A). So the slope is the corner margin of 006, M_O - M_E = (1-A)(2b-1+A).
- Numbers [Float #guard]: Sigma = 0.3239, M_E = 1.3239, M_O = 1.4135, and c = -0.92 gives M/U just under 2.82 while c = -0.93 already exceeds it. The threshold -0.92 is tight.

Not formalized: the fake's cancellation in progressions (conjectural), the upper-sieve bounds, GEH rigidity of section 3.

**One remark.** In 009 section 3 the one free constant c only controls the cells through two linear equalities, so any single cell with a constant off its prediction pins c. The two routes named in 009 section 4, an odd-cell upper constant below 2 or an even-cell positive lower bound, are the two signs of that one constraint. I have no further observation.
