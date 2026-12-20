# Adaptive levels for the distance-two sieve

[Part III, 17 pages](../../reports/AdaptiveSieve.pdf) · [Source](adaptive-sieve.tex) · [Part II and its checks](LOWER-BOUND.md) · [Part I](README.md)

**The twin prime conjecture and the requested unbounded sequence remain open.** The new draft narrows the numerical interval in Part II. It also gives two sufficient inequalities about pairs at distance two. Both involve integers with exactly two or three prime factors.

## The transfer

Use the interval $I=[X,2X]$ and count pairs with both endpoints in $I$. Write $T$ for the number of twin pairs, $M=2C_2 X/\log^2 X$ with the usual twin prime constant $C_2$, and $c$ for the indicator of composites with no prime factor below $X^{1/8}$. For fixed $0<\eta<1/3$ put $Y=X^{1/3-\eta}$. The minor arcs are what remains after deleting the intervals of radius $Y/(qX)$ centered at reduced $a/q$ with $q\le Y$. The integral $\mathcal J_Y(c)$ uses $|\widehat c(\alpha)|^2\cos(4\pi\alpha)$ on these arcs.

| Draft | Interval for $(T-\mathcal J_Y(c))/M$ | Lower bound for $\mathcal J_Y(c)/M$ from $T\ge0$ |
| --- | --- | --- |
| Part I, classical estimate | $(0.942,1.059)$ | $-1.059$ |
| Part II, Theorem 5 | $(0.97421,1.02336)$ | $-1.02336$ |
| Part III, Theorem 1 | $(0.980019,1.017503)$ | $-1.017503$ |

These are eventual estimates. In Part III the remaining gap to $-0.94M$ is $0.077503M$. A lower bound $T\ge 0.077503M$ would suffice. Conversely, $\mathcal J_Y(c)\ge-0.94M$ would force $T>0.040019M$ on the same sufficiently large scales. Infinitude alone gives no such quantitative guarantee.

### How the bound changes

- **Pages 2–4** use the same upper and lower divisor weights for both orientations of a prime next to a rough integer and for pairs of rough integers. A Buchstab expansion retains up to five distinct prime divisors. For each list the sieve can choose which subset to put into the second group of the modulus.
- **Pages 5–9** check the required distribution conditions, including a new range of the packing lemma, fixed power margins, small primes and restoration of the original cutoff. The argument uses [Pascadi, Proposition 4.4](https://arxiv.org/abs/2505.00653v2) and the prime decomposition from Part II. It does not assert arbitrary distribution of primes to level $5/8$.
- **Pages 10–13** express the improvements as nonnegative integrals. A delay-equation identity evaluates the first one. One-sided sums over ordered cells bound the remaining integrals. The estimated errors of the rough-pair count enter quadratically.
- **Pages 14–17** prove the implications below using additional estimates at a cutoff of $X^{1/5}$. The original Fourier integral keeps its cutoff $X^{1/8}$. Page 17 gives counterexamples to any uniform increase of the normalized packing constant $4.50$ in the unrestricted lemma for either parity.

## Two unsigned tests

Write $f$ for the prime indicator and $S$ for the indicator of products of two or three primes, all at least $X^{1/5}$, counted with multiplicity. Let $\mathcal C(A,B)=\sum_n A(n)B(n+2)$. Part III gives either of the following as a sufficient condition for the target on an unbounded sequence.

| Open condition on that sequence | Independent-density prediction |
| --- | ---: |
| $\mathcal C(f,S)\le 2.160M$ | $1.7924M$ |
| $\mathcal C(c,S)\ge 5.900M$ | $6.2584M$ |

The predictions help compare sizes. They are not estimates for the actual correlations. The first test uses a lower bound for primes followed by an $X^{1/5}$-rough number. The second uses only pairs of composites, including a separate lower bound for those with four factors on the right. Neither test counts a pair with two prime endpoints.

## Three associated drafts

- [Three product tests at distance two](../../reports/ProductTests.pdf) ([source](product-tests.tex)) derives two preliminary unsigned conditions and a signed condition giving credit for certain triples. The extension of the even grouping lemma on pages 4–5 feeds into Corollary 2 of Part III.
- [Presieving the dilation moment](../../reports/DilationRefinement.pdf) ([source](dilation-refinement.tex)) gives a sufficient upper bound for a one-sided second moment of Möbius sums. The classical argument allows the auxiliary cutoff $y=X^{1/u}$ for arbitrarily slow $u\to\infty$, $u=o(\log X)$, with a corresponding choice of the split point. With Part III, $\mathcal D_-(y,K)\le12.12\log y$ would suffice under the cutoff conditions in that appendix. This moment bound is open. Pages 5–8 treat a different refinement conditional on the marked prime comparison (H).
- [Conductor projection at distance two](../../reports/ConductorProjection.pdf) ([source](conductor-projection.tex)) uses a smooth partition to restrict the quotient of two characters to conductor greater than $q^{1-\delta}$. A second formula averages over prime moduli. The model with no selected pair still passes both reductions. This appendix uses the small-denominator estimate in the [earlier provisional Fourier appendix](../../reports/SparseCharacterArcs.pdf). Theorem 1 of Part III does not depend on these Fourier refinements.

## Reproduction

Run from this directory with Python 3.9 or later, GCC supporting signed 128-bit integers, and assertions enabled. The Python scripts use the standard library. The packing check and the full C++ quadrature may take several minutes. A full TeX Live installation with latexmk builds the four papers.

~~~sh
python3 -B check_branch.py | diff -u branch-checks.txt -
g++ -std=c++17 -O3 -Wall -Wextra check_adaptive.cpp -o /tmp/check_adaptive
/tmp/check_adaptive | diff -u adaptive-checks.txt -
python3 -B verify_adaptive.py | diff -u verification-checks.txt -
python3 -B check_cutoffs.py | diff -u cutoff-checks.txt -
python3 -B check_products.py | diff -u product-checks.txt -
python3 -B check_presieve.py | diff -u presieve-checks.txt -
python3 -B check_projection.py | diff -u projection-checks.txt -
latexmk -pdf -halt-on-error -outdir=/tmp/gemini-papers adaptive-sieve.tex product-tests.tex dilation-refinement.tex conductor-projection.tex
~~~

[Closed boxes and Buchstab expansion](branch-checks.txt) · [Adaptive gains](adaptive-checks.txt) · [Finer-grid cross-check](verification-checks.txt) · [Two cutoffs](cutoff-checks.txt) · [Product tests](product-checks.txt) · [Presieve identities](presieve-checks.txt) · [Fourier diagnostics](projection-checks.txt)

Four AI subagents contributed to the sieve, product, moment and Fourier arguments and reviewed each other's work. The calculations check specified inequalities, recurrences and finite identities. They do not verify the analytic proofs, the conjectural predictions or the existence of the required sequence. The drafts have not undergone independent peer review.
