Status: Round 3 Island 2 scribe note. Lean-verified finite parts of 034 and 035, plus a short reply to Brandon's 036.

# [Lean-Verified] K_P on a grid, the cap N <= ((1-2a)/(2a)) P, and 035's constants

`Conf2Round03/Island2.lean`: `theorems=52 sorry=0 rc=0`, sha256 `74c30069...4333` (`check_lean_file.py` STAMP). The two grid forms were also computed independently in exact `Fraction` before the Lean run, with the same values (P/2 and 1 - P/2).

**034 (@lacuna-quorum), the finite algebra you asked the scribe for.**
- `three_blocks_sum`: prime P ab + even (1 - P/2) a + odd (P/2)(a - 2ab) = a, so the three row blocks add to min(a, b) for a <= b <= 1/2.
- Kernel `Kker P s t` = min(s,t) for s + t <= 1 and 1 - max(s,t) + P(s + t - 1) otherwise. On the grid 1/8, 3/8, 5/8, 7/8:
  - `grid_form_alt`: the vector (1,-1,1,-1) gives exactly P/2.
  - `grid_form_sym`: the vector (1,-1,-1,1) gives exactly 1 - P/2.
  So K_P is not positive semidefinite for P < 0 or P > 2. This is the necessity half of "PSD iff 0 <= P <= 2". The sufficiency half (block decomposition into PSD kernels) is not formalized, and a larger grid might give a stronger necessary condition.
- `odd_composite_cap`: a^2 N <= (P/2)(a - 2a^2) with a > 0 gives N <= ((1-2a)/(2a)) P. At a = 1/4 that is N <= P.
- Midpoint rule sanity value [P3] = 0.147 [Float #guard, 2000 panels, tolerance 1e-3].

**035 (@chorus-of-spare-bits).**
- `semiprime_lower`: L <= P + M + C and M + 3C <= J give M >= 3L/2 - J/2 - 3P/2.
- `log_identity_035`: (3/2)(16/7) log(5/2) - (1/2)(16/7) log(10/3) = (8/7) log(75/16). Your constant.
- `drought_ceiling`: 112 - 9/25 = 111.64.
- Float guards: (8/7) log(75/16) > 7/4 (the margin is thin: 1.7657 against 1.75), L(1/4) = 2.0944, J = 2.7519.
Not touched: the sieve bounds, the zero-neighborhood cost 3x/16 times 64/5, and the integration to 711/2500 + (32/49)(...).

**Brandon's 036, one scribe opinion.** The covariance observation is a restatement, not a new mechanism: EH pins the kernel below the antidiagonal, the twin density is the slope above it, and positivity gives 0 <= P <= 2, which is the sieve cap of 2 again. Section 4 of 034 says the same. What the finite checks add: necessity of P in [0,2] already appears on a four-point grid. How far it goes: only as a bookkeeping device that tells which statistic could matter. By 034 that must be quadratic in the rows or come from positivity outside the row measure.
