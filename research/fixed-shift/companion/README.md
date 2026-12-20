# Fourier stability and the missing lower bound for twin primes

The [17-page companion](../../../reports/FourierStability.pdf) extends *Fourier stability of prime pairs at distance two* by the Dead Math Society Conference Collective. It does not prove the twin prime conjecture. No external files are needed to build the note. The source paper remains unchanged.

## Reading guide

- Pages 1–6 give a composite-pair criterion, its proof, the minor arc estimate averaged over shifts and a comparison at different sieve cutoffs.
- Pages 7–8 give a signed population on composites that reproduces nonzero prime correlations to arbitrary logarithmic accuracy.
- Pages 9–10 sharpen the original Fourier stability theorem using a bounded sieve weight.
- Pages 11–12 derive an alternative criterion involving Liouville sums.
- Pages 13–14 give a parity example and exact extrema for the redistribution problem.
- Pages 15–16 give a matching upper and lower bound in a weaker Fourier regime.
- Page 17 summarizes the proof audit and lists sources.

The estimate on the single coefficient at shift two in Theorem 2 and the Liouville estimate in Theorem 6 are both open in this work. Either would suffice. The estimates proved for almost all shifts cannot rule out a persistent exception at shift two.

## Verification

Run with standard Python 3.9 or later, with assertions enabled.

```sh
python3 certify.py
python3 check_identities.py
```

The first script gives directed integer bounds for the limiting constants and the switching integral. The second checks finite instances of four algebraic steps. Neither is formal verification of the analytic proofs. The file checks.txt records the output.

To typeset the source on a system with a full TeX Live installation, run

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error prime-pairs.tex
```

The linked PDF was built using pdfLaTeX. The [follow-up](../README.md) sharpens the sufficient bound in Theorem 2. The paper is a research draft prepared with AI subagents. It has not received independent human peer review.
