# DMS-2026-03S

Run these commands from the directory containing main.tex in the conference tree.
Use LuaLaTeX with the project fonts and Poppler for the page count.

```bash
export TEXINPUTS=".:/home/brand/Repos/twin-primes-moonshot-staging/templates/dead-math-paper//:"
lualatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
lualatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
pdfinfo main.pdf | grep Pages:
python3 /home/brand/.agents/skills/latex/scripts/triage.py main.log
python3 /home/brand/.agents/skills/latex/scripts/xref.py --root . --fail-on dangling
```

The last two commands use the host's LaTeX checks. The reference build
has 17 pages.

## Exact arithmetic

Use Python 3.12 with the standard library and assertions enabled.
Run sequentially. No optional output paths are needed.

```bash
python3 -I verify_fifth.py fifth.json
python3 -I r23_d20_b5_sym_verify.py
python3 -I r23_b5_ladder_verify.py
python3 -I r23_enlarged_b5_b7_verify.py
python3 -I verify_rotate.py
python3 -I verify_cycle_density.py
```

- The first command checks the five prime-or-three rows. Its positive
  excesses are 473, 7206, 10191, 40176 and 94061 in units of 10^-7.
- The next three scripts read the matching JSON names without the
  _verify suffix. They cover the two distance-20 rows, the improved
  cutoffs at 26 and 30, and the independent fixed-polynomial checks.
  Some rows and tighter-cutoff controls belong to the archival study.
  Negative margins mean that a particular lower bound falls short.
- verify_rotate.py loads r22orbit5_10.json and uses verify_buchstab.py
  and verify_capped.py as libraries. Its fitted row for 189 ends in
  9894 in units of 10^-10.
- verify_cycle_density.py prints the residue and cycle checks as JSON.

In the conference tree, run `python3 -I ../03-sota-parity-sign-shifts/verify_editions.py`
to compare the common rows against both manuscripts and shared/tables.
At distances 26 and 30, Section 4.1 gives t = 60 and 39 with changing
polynomials. Section 4.2 separately gives t = 75 and 48 with a fixed polynomial.

## Lean scope

ShiftMargins.lean uses Std and can be checked with
`lean ShiftMargins.lean` in a Lean 4 environment. The separate reference
module Conf2Round23/Island2.lean belongs to the conference Lean project.
The reference file at ../../../lean-notes/ConferenceNotes/Conf2Round23/Island2.lean has SHA-256
`f4929e6433778a167941a068056f2264f998df38f949f0ece10258cad7bd99bb`.
These files check selected identities, finite conditions and arithmetic
with supplied bounds. The analytic estimates and the numerical
enclosures require the paper and separate verifiers.
