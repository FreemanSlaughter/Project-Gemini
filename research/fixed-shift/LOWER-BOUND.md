# A lower bound for the distance-two minor arcs

[Main paper, 23 pages](../../reports/MinorArcLowerBound.pdf) · [Source](lower-bound.tex) · [Separate Fourier appendix, 10 pages](../../reports/SparseCharacterArcs.pdf) · [Appendix source](arc-extension.tex)

**The target remains open.** For fixed $0<\eta<1/3$ and $Y=X^{1/3-\eta}$, the problem is to show that $\mathcal J_Y(c)\ge-0.94M$ along an unbounded sequence of $X$. Here $c$ indicates composites on $[X,2X]$ with no prime factor below $X^{1/8}$. The normalization $M=2C_2X/\log^2 X$ is the predicted main term for the number $T$ of twin pairs with both ends in this interval. We use the same arcs and sign as [part I](../../reports/FixedShift.pdf).

[Part III](ADAPTIVE.md) improves the bounds below and develops additional sufficient conditions. This page records Part II and its independent checkers.

## What changed

The strongest transfer in Part II is Theorem 5 on page 12. It gives, for sufficiently large $X$,

$$
0.97421 < \frac{T-\mathcal J_Y(c)}{M} < 1.02336 .
$$

Since $T\ge0$, the lower bound on the integral is now $-1.02336M$. This leaves a gap of $0.08336M$. An estimate $T\ge0.08336M$ would suffice for the target. Conversely, the target would imply $T>0.03421M$. This quantifies why a proof of infinitely many twin primes by some other route would not automatically settle this particular inequality.

| Inputs | Lower bound for $(T-\mathcal J_Y(c))/M$ | Upper bound |
| --- | ---: | ---: |
| Part I, classical $4/7$ distribution | 0.942 | 1.059 |
| Level $3/5$ with the lower grouping supplied here | 0.9638 | 1.0362 |
| A marked least prime of the shifted prime | 0.9648 | 1.0328 |
| Two further marked factors for the rough-pair estimate | 0.97421 | 1.02336 |

The main argument uses the arc main term of part I and [Pascadi, Proposition 4.4](https://arxiv.org/abs/2505.00653v2). Pages 3–11 verify the grouping, the prime decomposition, and both fixed residues. The $3/5$ line in part I was explicitly conditional on an additional sieve argument. Here it follows from a restricted grouping of the moduli, building on [Volume 10](../10-parity-bounds/tenthpacking.tex). Pages 12–16 treat the two rough endpoints using another grouping. Even exact predicted values for all three background counts would still leave $\mathcal J_Y(c)=T-M+o(M)$.

These are AI-assisted research arguments. Four subagents worked on the rough-pair error, composite correlations, dilation averages and Fourier analysis. Subsequent checks included an independent grouping calculation, two evaluations of the marked integrals and a review of the sieve errors. The results await independent mathematical review.

## Three routes still requiring additional information

- **Pages 17–18** give an imbalance of two classes of composite pairs. The weight discards every successor with exactly one prime divisor in the marked range. The signed lower estimate is open. One stronger numerical version also uses the distribution argument in [Volume 10's marked-prime paper](../10-parity-bounds/tenthweights.tex).
- **Pages 19–20** isolate a mean square of Möbius sums involving primes whose successors are composite. A logarithmic window average at most 12 in the limit inferior would suffice for the target on more than 10% of some arbitrarily large windows. The off-diagonal estimate is open.
- **Page 21** deduces the target on expanding intervals under a strong exceptional-zero hypothesis using [Matomäki and Merikoski, Theorem 1.3](https://doi.org/10.1093/imrn/rnad069). The requisite sequence of characters is unknown.

The **provisional Fourier appendix** proposes a denominator range $X^{5/14-\sigma}$ for $0<\sigma<1/42$ and locates the remaining contributions in pairs of characters whose quotient has large conductor. The main paper is independent of both claims. The enlarged arcs still have measure tending to zero.

## Reproduction

From this directory run Python 3.9 or later with assertions enabled. The Python checks use only the standard library. The C++17 program needs GMP, its C++ headers and a compiler supporting signed 128-bit integers. A full TeX Live installation builds both PDFs.

~~~sh
python3 -B certify_transfer.py
python3 -B certify_rough.py
python3 -B certify_marks.py
python3 -B check_dilation.py
python3 -B check_arc.py
g++ -std=c++17 -O3 -Wall -Wextra check_integral.cpp -lgmpxx -lgmp -o /tmp/check_integral
/tmp/check_integral
latexmk -pdf -interaction=nonstopmode -halt-on-error lower-bound.tex
latexmk -pdf -interaction=nonstopmode -halt-on-error arc-extension.tex
~~~

| Recorded output | What it checks |
| --- | --- |
| [Transfer](transfer-checks.txt) | Coverage of continuous boxes, sieve constants and directed integral bounds using [part I's recurrence](certify_fixed.py) |
| [Rough pairs](rough-checks.txt) | Independent trapezoidal recurrence, exact endpoint formulas, a tail estimate and the final inequalities |
| [Composite marks](mark-checks.txt) | Upper costs and signed thresholds by rational interval summation |
| [Dilations](dilation-checks.txt) | The exact convolution split at eight scales using formal coefficients of logarithms of primes |
| [Fourier appendix](arc-checks.txt) | Exponent arithmetic and finite character and Farey identities, with tolerances for complex sums |
| [Integral](integral-checks.txt) | Exact pair counts and rigorous enclosures for the actual Fourier integrals at twelve scales |

At $\eta=1/12$, the integral passes the target at all twelve listed values $X=K^4$ through $1{,}048{,}576$. The program uses exact integer convolution and bounds all kernel and normalization errors. The samples lie outside the eventual transfer interval of Theorem 5. They cannot certify an effective starting point or an unbounded sequence.
