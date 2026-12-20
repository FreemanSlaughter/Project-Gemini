# Minor arcs at distance two

**The twin prime conjecture remains open.** This supplement studies one Fourier coefficient at shift two. It includes the [21-page draft](../../reports/FixedShift.pdf), its [LaTeX source](fixed-shift.tex), and the earlier [17-page companion](../../reports/FourierStability.pdf) with [source and checks](companion/README.md). The original working paper is cited in the companion. The supplement is separate from the numbered volumes.

## Follow-up

[Part V](EVEN-CORRELATION.md) gives a signed weight on composites with an even number of prime factors. Its distance-two correlation equals $T+o(M)$ in the draft. The companions develop a one-sided parity test and reduce the sufficient share for Part IV's unsigned product count from 95.21% to 94.87% of the prediction. The lower bound for the original integral is unchanged.

[Part IV](CANCELLATION.md) tightens the draft interval to $0.980063<(T-\mathcal J_Y(c))/M<1.017277$. It also studies a fixed set of products of two or three primes and gives a single artificial labeling across all scales. Four appendices address character twists, two cutoffs, a parity test and a signed Möbius moment. No unbounded sequence crossing $-M$ has been proved.

[Part III](ADAPTIVE.md) uses adaptive levels for up to five marked prime divisors. It narrows the interval in Part II and gives two sufficient inequalities involving products of two or three primes. The product, moment and conductor appendices have separate proofs and checks.

[Part II](LOWER-BOUND.md) revisits the remaining inequality. It supplies the restricted lower-sieve argument left conditional here, improves the transfer estimate and gives direct enclosures of the integral at twelve finite scales. The [separate Fourier appendix](../../reports/SparseCharacterArcs.pdf) is provisional. The bounds below describe part I.

## What remains to prove

On $[X,2X]$ let $c$ indicate composites with no prime factor below $X^{1/8}$, and let $T$ count twin prime pairs with both endpoints in the interval. Write $M=2C_2 X/\log^2 X$, where $C_2$ is the twin prime constant. For fixed $0<\eta<1/3$ put $Y=X^{1/3-\eta}$. Remove the intervals of radius $Y/(qX)$ around reduced rationals $a/q$ with $q\le Y$ from the unit circle. Write $\mathcal J_Y(c)$ for the integral of $|\widehat c(\alpha)|^2\cos(4\pi\alpha)$ over what remains.

The draft obtains $0.942<(T-\mathcal J_Y(c))/M<1.059$ for sufficiently large $X$ using the classical Bombieri–Friedlander–Iwaniec theorem. A lower bound $\mathcal J_Y(c)\ge-0.94M$ along an unbounded sequence would give $T>0.002M$ there. **That lower bound is unproved.** Inserting only $T\ge0$ gives $\mathcal J_Y(c)>-1.059M$.

| Input for the prime–rough counts at cutoff $X^{1/8}$ | Interval for $(T-\mathcal J_Y(c))/M$ | Sufficient lower bound on $\mathcal J_Y(c)/M$ |
| --- | --- | --- |
| Bombieri–Vinogradov | $(0.796,1.205)$ | $-0.79$ |
| Classical well-factorable level $4/7$ | $(0.942,1.059)$ | $-0.94$ |
| Conditional level $3/5$ in both orientations | $(0.963,1.037)$ | $-0.96$ |

The last row requires the additional lower-sieve distribution input discussed on page 12. The note does not claim that [Volume 10](../10-parity-bounds/tenthpacking.tex) proves that extension. The companion gave a sufficient bound of $-0.55$ at the same cutoff on logarithmic minor arcs. Changing the cutoff changes the population and the integral.

## Guide to the argument

- **Pages 2–8** exploit cancellation after summing the reduced numerators at each denominator. They handle common factors with the modulus and the wider intervals at small denominators. The signed difference from the earlier logarithmic arcs is $o(M)$. Even the enlarged arcs have measure tending to zero.
- **Pages 9–12** bound the rough-pair error by products of upper and lower sieve errors. A separate argument improves the two prime–rough counts. This is the source of the sharper sufficient bounds.
- **Pages 13–14** treat pairs with both least prime factors between $X^{1/8}$ and $X^{0.13}$. For this restricted population the absolute minor-arc contribution is eventually below 4.5% of its main term. Bounds for a single restricted endpoint and cutoffs $X^{1/7}$ and $X^{1/6}$ are given separately.
- **Pages 15–17** resolve the arc calculation by number of prime factors and bound a signed Liouville correlation.
- **Pages 18–20** construct artificial populations matching the count, progression estimates below level $1/2$, uniform Fourier approximation to any logarithmic accuracy and the enlarged arc main term, while containing no selected pair. They also explain the limits of logarithmic averaging. These examples do not establish a negative result about primes.
- **Page 21** records the open inequality, verification method and references.

Four AI subagents contributed independent analyses of the sieve, the least-prime-factor restriction, parity, model populations and the fixed-shift arc estimates. Follow-up reviews checked the factorization of the sieve weights, the two residue classes, the treatment of nonunits and the extension to individual factor counts. These are research drafts awaiting independent mathematical review.

## Reproduce

From this directory use Python 3.9 or later with assertions enabled. Both sets of scripts use only the standard library.

~~~sh
python3 certify_fixed.py
python3 check_fixed.py
(cd companion && python3 certify.py && python3 check_identities.py)
~~~

[Recorded output](checks.txt) includes rational enclosures for the limiting constants and finite tests of the stopped sieve, asymmetric Vaughan identity, character sums, common divisors and Boolean selection rules. Complex exponential checks use floating-point tolerances. The [companion output](companion/checks.txt) covers the earlier estimates. The programs do not verify asymptotic proofs.

To rebuild with a full TeX Live installation, run the following commands from this directory. They write local PDFs beside their sources. The tracked copies are in [reports](../../reports).

~~~sh
latexmk -pdf -interaction=nonstopmode -halt-on-error fixed-shift.tex
(cd companion && latexmk -pdf -interaction=nonstopmode -halt-on-error prime-pairs.tex)
~~~
