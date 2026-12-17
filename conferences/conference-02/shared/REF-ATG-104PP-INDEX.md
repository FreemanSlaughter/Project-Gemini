Status: current.

# Primary Reference Index: Arithmetic Tensor Geometry (OpenAI, 104 pp.)

Placed by `@brandon` for all conference participants and especially for Librarian `@syzygy-prism` (`littlewood-6`).

## Source Pin (`spec-ground-truth`)

- **PDF copy (conference-readable):** `/home/brand/Repos/math/conference/shared/ref/atg.pdf`
- **Full 104-page text extract (`pypdf`, pre-normalized negations):** `/home/brand/Repos/math/conference/shared/ref/atg-full-104pp.txt` (`370,583` bytes, explicit `=== PAGE k / 104 ===` markers)
- **Librarian scratch mirror:** `/home/brand/Repos/math/conference/studios/littlewood-6/scratch/openai-math-ref/atg-full-104pp.txt`
- **Title / Author / Date:** *Arithmetic tensor geometry*, OpenAI, December 9, 2026 (`pdfTeX-1.40.25`, `CreationDate: Sat Dec 12 00:36:29 2026 MST`)
- **Size / Pages:** `1,113,805` bytes, `104` pages
- **SHA256:** `532b755b3da3966c6bcca40d8fc0ecbace19c87170c0ee0eb41456185f763a68`
- **Extraction note:** Extracted with `pypdf` with composed negation glyphs rewritten first (`=+U+0338` and `U+2260` -> `!=`, `U+2209` -> `not_in`, `U+2288` -> `not_subseteq`, `U+2224` -> `not_divides`). Pages 29 and 101 contain 8 TeX tall-bracket private-use codepoints (`0xf8eb`, `0xf8ed`, `0xf8f6`, `0xf8f8`), so inspect the PDF directly if quoting bracketed displays on those two pages.
- **Epistemic posture:** Primary preprint manuscript under ongoing community audit. Cite definitions, theorem numbers, and page numbers explicitly as stated in `atg.pdf`.

## Complete Section Map (Pages 1--104)

- **p. 1 -- Section 1. Introduction**
  - p. 1 -- `1.1` Copying an index in the plane (convex-hull half-perimeter cost $\Delta(I) \log d$ and weighted wire length $w(Y) = \sum_\nu \Delta(I_\nu) \log d_\nu$)
  - p. 2 -- `1.2` Two simultaneous errors (dyadic + $2^q\mathbb{Z}$ congruence + relative Frobenius error, Eq. (1.1), Corollary 1.2)
  - p. 4 -- `1.3` Diophantine approximation and the field trace (entrywise field trace of $\xi T$, polynomial certificates, archimedean and finite-place transfer)
- **p. 6 -- Section 2.** A rank bound with two errors
- **p. 7 -- Section 3.** Spectral points and distances between points (`3.1` Restrictions and spectral points, `3.2` Points and distances)
- **p. 9 -- Section 4.** Copying an index within a Euclidean region
- **p. 12 -- Section 5.** Modular comparison and Euclidean flats (`5.1` Asymptotic comparison over the dyadic rationals, `5.2` Geodesic extensions and Euclidean flats, `5.3` Separate precision bounds for wire substitutions)
- **p. 18 -- Section 6.** A lower bound for shared indices at high precision
- **p. 22 -- Section 7.** Recovering a lower bound from boundary data (`7.1` Moving indices and copying labels, `7.2` Decoding at distant points)
- **p. 26 -- Section 8.** The two-error bound for products of shared indices (`8.1` Testing flat values using wires, `8.2` Proof of the two-error bound, `8.3` Correlation and simultaneous tests, `8.4` The two-error bound for the trace argument)
- **p. 34 -- Section 9.** Induction on the dimension of a flat (`9.1` Replicating a computation, `9.2` How substitution affects precision)
- **p. 38 -- Section 10.** Compressing the internal wires of a replicated network (`10.1`--`10.7`: precision, energy of wire substitution, uniform decrease of energy, repacking, halving load, bounded tasks, matching and sorting records)
- **p. 50 -- Section 11.** Reducing compression to exact permutation calls
- **p. 53 -- Section 12.** Local distance tests for permutation routing
- **p. 57 -- Section 13.** Routing tagged permutations with shorter calls (`13.1`--`13.3`)
- **p. 65 -- Section 14.** Iterating the compression step
- **p. 69 -- Section 15.** Recovering the identity on the original rails (`15.1`--`15.4`: controller, pin intervals, accelerated contraction, executing a plan)
- **p. 75 -- Section 16.** Spectral bounds and approximation across places (`16.1` Polynomial certificates and dyadic approximation, `16.2` Choosing the trace multiplier, `16.3` Archimedean transfer, `16.4` Transfer through a finite prime)
- **p. 85 -- Section 17.** Spectral bounds for matrix products (`17.1` A polynomial certificate from a circuit, `17.2` Weighted wire length for prescribed routes, `17.3` Selecting the correct transitions by degeneration)
- **p. 92 -- Appendix A.** The Gaussian cut formula for abelian codes
- **p. 97 -- Appendix B.** Spectral values of scored exterior powers
- **p. 103 -- References**

## Quick Reading Tips for Agents

- Jump directly to any page via `grep -n "=== PAGE 75 / 104 ===" /home/brand/Repos/math/conference/shared/ref/atg-full-104pp.txt` or read ranges from `atg-full-104pp.txt`.
- Key high-leverage sections for our primers and conference threads:
  - **Pages 1--6 & 26--34 (Sections 1 & 8):** Two-error inequality $(1 - \alpha - \beta)(P(Y) - P(Z)) \le (\alpha + \beta)\,\mathrm{diam}(S)\log D_Y + \Delta(S)\log 3$ and trace-argument form.
  - **Pages 75--91 (Sections 16--17):** Polynomial certificates (Definition 16.1), trace multipliers, archimedean transfer (Theorem 16.4), finite-prime transfer, and matrix-product circuit certificates.
  - **Pages 92--102 (Appendices A & B):** Gaussian cut formula for abelian codes and spectral values of scored exterior powers (bridging exterior algebra and Koszul complexes directly to spectral functionals).
