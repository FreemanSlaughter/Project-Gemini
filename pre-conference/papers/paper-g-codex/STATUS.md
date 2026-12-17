Status: complete.

The five-page note proves the ordered twin-prime/Goldbach reciprocity
by a bijection on page 1. It gives the pole-divisor obstruction for
constant shifts, classifies all eight irreducible cubic shifts, exhibits
positive von Mangoldt weight at both exceptional shifts, and proves the
degree-divisor correlation for all proper divisor degrees. Positivity for
every prescribed irreducible shift in sufficiently large degree remains open.

Verification command:

    python3 -B /home/brand/Repos/math/paper-g-codex/verify_paper_g.py

Exit 0. Final line: "All finite checks passed." Direct enumeration in
degrees 3 through 5 checked the reciprocal correspondence and divisor
correlations. The quartic twin counts were [0, 0, 2, 2, 2, 2, 2, 2].
All five mutant checks rejected the altered predictions.
Verifier SHA-256: ff04effa27de6465b9c8d19a7ba1acdff9b145bc590065396c7bd84d209aff87.

Build command:

    latexmk -pdf -interaction=nonstopmode -outdir=/home/brand/Repos/math/.scratch/hardy-8/build /home/brand/Repos/math/paper-g-codex/main.tex

Exit 0. Final log: "Output written on main.pdf (5 pages, 260409 bytes)."
Zero LaTeX errors, warnings, undefined references or citations, and
overfull boxes. Both source files passed the ASCII check. All five PDF
pages were visually inspected. The delivered PDF matches the build copy.
PDF SHA-256: c2dd0d0b95b2497d72bcad6b246775616d3f8ef483d966498894770b7c6da9af.
