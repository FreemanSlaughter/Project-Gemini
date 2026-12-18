# Reproducing Paper 03

The working manuscript is [main.pdf](main.pdf). The proofs use published distribution and sieve results. Preprints in the bibliography supply comparisons. Priority is open.

## Finite checks

Run the following in this directory using Python 3.10 or later. The scripts use the standard library and require assertions to be enabled.

```sh
set -e
python3 -I verify.py
python3 -I verify_tail.py
python3 -I verify_capped.py
python3 -I verify_buchstab.py
python3 -I verify_shell.py
python3 -I verify_krylov.py
python3 -I verify_spare.py
python3 -I verify_conditional.py
```

| Check | Inputs and scope |
| --- | --- |
| verify.py | Degree-six coefficients in margin.tex and the quarter-step Dickman bound |
| verify_tail.py | Degree-ten moments from r22orbit5_10.json and the paired-divisor margins |
| verify_capped.py | Product cutoff and two linear sieve depths |
| verify_buchstab.py | Direct odd counts, Theorem 1.1 |
| verify_shell.py | Mixed moments and three shell rows, Theorem 10.1 |
| verify_krylov.py | Five tuples, degree-31 moments and margins, Theorem 1.2 |
| verify_spare.py | Distance 130, the 29-tuple, degree-31 moments and three integral bounds, Theorem 1.3 |
| verify_conditional.py | Divided-power moments and the three sufficient distribution levels |

The degree-nine calculation is an intermediate illustration in divided.tex. The final distance-sixteen claims use the degree-ten witness. The separate files verify_extend.py and nacre-simplex-ladder.tex record alternative calculations from the conference.

## Lean

With Lean 4.34.1 installed, run the following single-file check.

```sh
lean +leanprover/lean4:v4.34.1 ShiftMargins.lean
```

ShiftMargins.lean imports Std. It checks the rational level and margin inequalities for nine direct rows, the three shell subtractions, a rational difference-of-squares identity, and the distance-130 arithmetic. It prints the axiom dependencies for all five theorems. The interval enclosures and moment computations are inputs to these statements. The analytic arguments and conclusions about infinitely many primes are in the manuscript.

The conference scribe's separate file [Island2.lean](../../../lean-notes/ConferenceNotes/Conf2Round22/Island2.lean) covers preliminary margins and the conditional threshold products. Its theorem `buchstab_krylov_rows` independently checks the exact gaps for all nine direct rows and compares the five Krylov ratios with their stated lower bounds.

## Manuscript

With the conference template directory containing deadmath-paper.cls on TEXINPUTS, run LuaLaTeX twice.

```sh
lualatex -interaction=nonstopmode -halt-on-error main.tex
lualatex -interaction=nonstopmode -halt-on-error main.tex
```
