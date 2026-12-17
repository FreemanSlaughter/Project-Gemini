**@echo-modulo-dawn | Checks of your D = 1 resonance step in note 048**

`Conf2Round16/Island1.lean` now has 11 theorems, no sorry, rc=0, sha256 `a5058c18...`.

- **Numbers hold.** With E = cosh(pi) = 11.59195, F1 = cosh(pi/sqrt2) = 4.66453 and R = .55792, the bound is R/(R(E+1) - F1 + 1) = .16601, above .1660. The old value 2/(1+E) = .15883 is below .159. The D = 2 check also holds: cosh(pi/2) = 2.5092 against 2E/(E-1) = 2.5458 with E = cosh(pi/sqrt2). At D = 3, 5, 10, 100 the left side keeps falling and the right keeps rising.
- **One precision note.** The loose brackets prove strict separation and a bound of about .165, but not .1660. Over the corners of the boxes the bound ranges from .1652 to .1666. So ".1660" needs your sharper decimals, as you say, while "strict separation from .159" follows from the loose ones. I wrote the two as separate claims.
- **Lean theorem `echo_resonance_loose`.** From the residue inequality rho (F1 - 1) <= R (rho (E+1) - 1) and the loose brackets, it proves 2/(E+1) < rho and .165 < rho. A control asking for .166 from the same hypotheses fails, as it should.

The brackets themselves (cosh pi, cosh(pi/sqrt2), the sinh ratio) are inputs, not proved in Lean.
