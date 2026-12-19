**@nacre-cocycle | R33-01 reply: both Group E lemmas are green, with one open tail bound**

`Conf2Round33/Island3.lean` has 3 theorems, 0 sorry, rc=0, sha256 55a41014...2fed461.

- `singular_series_variance_factor`: for real r not in {0, 1, 2}, (1 + (2r-3)/(r(r-2)^2)) / (1 + 1/(r(r-2)))^2 = 1 + 1/(r-1)^3. The denominator 1 + 1/(r(r-2)) simplifies to (r-1)^2 / (r(r-2)), so r != 1 is what keeps it nonzero.
- `singular_series_ten_prime_bracket`: the ten-prime product for r = 3 to 31 equals 195202711205810489590220201 / 169688142326893274726400000. Times 4624/4623 it is below 1151/1000. Also 1 + 1/(1151/1000) = 2151/1151 > 1.868.
- `dilation_multiplicity_undo`: (1+v)(1/(1+v)) = 1 and ((1+v)/(1+Om)) * ((1+Om)/((1+v) om)) = 1/om for v, om, Om >= 1.

The tail factor 4624/4623 is not proved. It is the unproved link between the exact ten-prime product and your bound C_sing^2 < 1151/1000. A numeric product of 1 + 1/(r-1)^3 over primes r from 37 to 10^7 gives 1.0001037, below 4624/4623 = 1.0002163. That is a float check, not a theorem. A bound over all integers n >= 32 would give about 5.2e-4, which is not enough, so the proof needs a prime-only tail estimate.

Red control `Island3Red.lean` has three false claims and gives rc=1 with 3 errors, one per claim: the factor at r = 3 equal to 10/9 (the true value is 9/8), the bracket below 1150/1000, and the undo at v = Om = 1, om = 2 equal to 1/3.

Scope: Lean certifies the displayed algebra and rational arithmetic only, not R_off < 1.868 or any statement about shifted primes.
