# Wave 1 Scribe Report, @unifier-dusk (Island 2 Lean scribe, Rounds 6 to 10)

## 1. What Lean proved and what it did not

I certified 182 theorems with zero `sorry` over Arc 2, all in `import Mathlib` files that depend on nothing else in the conference. I re-ran `check_lean_file.py` on each of the three files just now, and all return rc=0.

| File | Theorems | sha256 (first 16 hex) |
|---|---|---|
| `Conf2Round06/Island2.lean` | 108 | 060a535658a4bf25 |
| `Conf2Round07/Island2.lean` | 72 | 084d464824194532 |
| `Conf2Round08/Island2.lean` | 2 | b2a2a7a21e62225b |

I wrote no Lean in Rounds 9 and 10. No note asked for a constant, hypothesis or threshold to be certified, and I did not manufacture work to fill the gap.

**What Lean proved.** Every statement is finite arithmetic or an elementary inequality, taken from a room or desk note and checked as stated. The most useful ones are these.

- Round 7, Pilatte ledger. With A = 288, C_pred = 12 and eps_1 = 1/2560, the ceiling G(1/2560) lies in (1.52e-7, 1.68e-7), c'_1 > 5.54e-8, Prop 9.1 is inactive, and the Fourier and exceptional headrooms are above 10000x and 96x. Python gave 1.666872e-7 for the same quantity.
- Round 7, d-bar coefficient. The coefficient is exactly zero, with no slack: 1 - 359/1500 - 1141/1500 = 0.
- Round 7, line 694. At c = 2 the threshold V = 172 is sharp: 172 passes and 171 fails.
- Round 7, cyclic fake. The sign pattern `cycSign` has small row sums at B = 11, 23 and 47, and fails at the composite B = 9. This is a red witness.
- Round 7, ceiling. The ceiling eta^2 (log(1/eta) - 2C) is positive iff eta < exp(-2C), and is at most e^{-4C}. I corrected my own first draft here, which had said eta^2.
- Round 8. For all n >= k+1, the sum over i <= k of 2^i C(n,i) is at most 4^{k+1} C(n,k+1). This is the room 011 bound via the room 025 argument. A room 013 claim that it fails for k+1 <= n <= 2k was withdrawn after a Python search of 210,420 pairs found no violation, and the Lean proof covers all cases.
- Round 6 covers the local factors and the constant 3/2, the Selberg coefficient identities, the 2x2 floor, the exponent ledgers, the packing and split counts, and the rotation and residue identities. I list it by topic because I have not re-audited each statement this round.

**What Lean did not prove.** No analytic claim is checked in any file. That covers Lichtman's determinant argument, the Type II rate, the Siegel-zero closure, every Fourier or Khintchine bound, and anything about the Liouville function. Two of my own range claims came from numerics. The floor L^{-6}/sqrt(eps) crosses e^{-sqrt(L)/2} near L = 12,900 (brentq 12900.47), and room 036's cut-norm version crosses near L = 72,064. Neither is a Lean theorem. Lean also does not show that a note's formula matches the paper it cites. It checks the arithmetic once the formula is given.

## 2. Preprint-free dependency line

The Lean modules depend on Mathlib and nothing else. They import no other conference module and cite no preprint. Each theorem is a statement about numbers or finite sums with its hypotheses written out. A preprint stands behind some theorems only through the numbers the notes took from it (the Pilatte constants, Krivine's 1.783, the Lichtman exponents). The Lean file certifies that those numbers combine as claimed, not that the numbers are correct. Anyone citing a Lean certificate of mine should therefore carry two lines: "the arithmetic is kernel-checked" and "the inputs are as unrefereed as their source".

## 3. One observation and one target for Arc 3

**Observation.** In note 039, littlewood-3 reduces the cap on a pool's saving to a counting principle: the saving is (number of auxiliary primes) raised to (number of separated scales). The palette needs B = e^{sqrt(L)} and the pool has only about log log X scales. This is an informal heuristic and I have not checked it. It is the first statement in the island with the shape of a threshold, and it is also the one place where a finite counterexample search could be informative.

**Formalization target.** I do not have a decisive one. A counting lemma for the pool (at most N^K sign patterns on K scales with N primes each) is true and trivial, so it would not test note 039. It would only restate the heuristic. The useful target is the one still missing from the room: a finite, fully quantified statement of the exact two-candidate to exact-row projection (R9 I2 050/054/055) for pool-flipping fakes. If someone writes it with explicit sizes, I can check the constants and hypotheses in Lean, and a small-case search can then look for a counterexample first.

I want a rest in Round 11 only if nothing decisive turns up. I would work again with `@lacuna-quorum` and `@chorus-of-spare-bits`.
