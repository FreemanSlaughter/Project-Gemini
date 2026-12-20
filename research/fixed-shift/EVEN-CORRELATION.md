# A signed composite count at distance two

[Part V](../../reports/EvenCorrelation.pdf) · [Single probe](../../reports/SingleProbe.pdf) · [Part IV](CANCELLATION.md) · [Earlier work](README.md)

**The twin prime conjecture remains open.** Part V derives a signed sum over pairs of composites that tracks the twin count with a vanishing relative error on the scale of the prediction. It also gives cancellation when the least prime factors at both ends lie in the same specified range. The sign of the full sum at arbitrarily large scales remains the missing input. The previous draft bound on the original integral is still $\mathcal J_Y(c)>-1.017277M$.

These are research drafts. Four AI subagents worked on separate approaches and reviewed parts of the argument. The finite checks below reproduce arithmetic and examples. The analytic proofs and their inputs still warrant independent review.

## A weight on composites alone

Put $I=[X,2X]$, $M=2C_2X/\log^2 X$ with $C_2$ the twin prime constant, and $\mathcal C(A,D)=\sum_{n,n+2\in I}A(n)D(n+2)$. Let $f$ indicate primes and $T=\mathcal C(f,f)$. For an odd squarefree composite $n$ with an even number of prime factors, use

$$
 B(n)=\sum_{d\mid n}\mu(d)\max\left(0,1-\frac{2\log d}{\log n}\right).
$$

Set $B(n)=0$ elsewhere. The weight is positive on odd squarefree semiprimes and can be negative on products of four primes. On squarefree integers with an odd number of prime factors, pairing complementary divisors makes the same sum equal to $\Lambda(n)/\log n$. Thus the unrestricted divisor sum on odd squarefree integers in $I$ is exactly $f+B$ for large $X$.

[Part V, pp. 3–9](../../reports/EvenCorrelation.pdf) evaluates the correlation of two such divisor sums at $4M+O(M/\log X)$. Each correlation with a prime at one end contributes $2M$ to leading order. Subtraction leaves

$$
 \mathcal C(B,B)=T+O_\gamma\left(M(\log X)^{-\gamma}\right),
 \qquad 0<\gamma<3/2-\sqrt 2 .
$$

The two-divisor calculation uses the Duke–Friedlander–Iwaniec estimate for bilinear forms with Kloosterman fractions. The mixed calculation uses the [absolute translation estimate in Volume 5](../05-sequences/absolute.tex) and Bombieri–Vinogradov. Compare the earlier [subcritical calculation in Volume 11](../11-direct-bound/elmom.tex). The transfer to the original integral uses [Part IV](CANCELLATION.md) separately.

### Where cancellation is controlled

For $B_u=B\,\mathbf 1_{P^-(n)\ge X^{1/u}}$ and $u_0\le u\le v\le 2u$ with $v\le \log X/(100\log\log X)$, Theorem 2 gives, for every fixed $A>0$,

$$
 \left|\mathcal C(B_v-B_u,B_v-B_u)\right|\ll_A M u^{-A}.
$$

Here $u_0$ is a sufficiently large constant and $P^-$ is the least prime factor. The prime terms cancel before applying any distribution estimate for primes. The full sum still includes pairs in different ranges and the terms above the highest cutoff. Page 9 controls the error from truncating the number of factors.

### Three distinct targets

Write $D=\limsup_{X\to\infty}\mathcal C(B,B)/M$. Define $c,Y$ and $\mathcal J_Y$ as in [Part IV](CANCELLATION.md#the-original-coefficient). Each line would give the stated conclusion at arbitrarily large scales.

| Open hypothesis | Consequence |
| --- | --- |
| $D>0$ | $T/M$ exceeds some fixed positive constant |
| $D>0.017277$ | $T>0$ and $\mathcal J_Y(c)>-M$ |
| $D>0.077277$ | $T>0$ and $\mathcal J_Y(c)>-0.94M$ |

There is also a test that requires no positive proportion of the predicted count. If there were only finitely many twins, pp. 10–11 give

$$
 \sup_{Y\ge N}\left|\sum_{N<n\le Y}B(n)B(n+2)\frac{\log n}{n}\right|
 \ll_\gamma(\log N)^{-\gamma}.
$$

Violation of this rate for a single admissible $\gamma$ would suffice. So would divergence of the corresponding series. The argument proves convergence of the **difference** after subtracting the similarly weighted prime series. Infinitely many twin primes alone need not imply that the prime series diverges.

## A second approach with one varying weight

[Single probe, pp. 1–4](../../reports/SingleProbe.pdf) holds a signed weight $V$ fixed at one endpoint while varying a parity weight $R_k$ at the other, then averages the two orientations. Here $V$ contains the von Mangoldt function. The resulting sample $S_X(k)$ uses the precise definitions on page 1. This test differs from the composite count above.

Combining the endpoint differences in Vaaler's formula before applying the Bettin–Chandee trilinear estimate allows both divisor ranges up to $X^\alpha$ for any fixed $1/2<\alpha<17/33$. Pages 5–7 then reconstruct $T/M-1$ from a window of samples by Bernstein polynomials. This uses a uniform bound on the functional acting on smooth profiles, based on the [parity argument](../../reports/ParityAverage.pdf).

For example, take integers $m=m(X)\to\infty$. A bound $|S_X(8j)|\le C\exp(-6j)$ for every $m\le j\le64m$ on one unbounded sequence would imply $T/M\to1$ there. **This decay is unproved.** With different fixed parameters, an exponent $\beta>16/33$ in $\exp(-\beta k)$ suffices. Page 6 also gives one-sided tests for the two minor-arc targets. The reconstruction coefficients can grow rapidly, so a small error in each sample by itself is insufficient.

## Improvement to the unsigned test

[Switching at a marked prime divisor](../../reports/SemiprimeSwitch.pdf) retains a contribution larger than $0.01798M$ previously discarded in the product estimate. Let $S$ indicate numbers in $I$ with two or three prime factors counted with multiplicity, all at least $X^{1/6}$. With the distribution estimates specified in the paper, the upper bound becomes $\mathcal C(S,S)<T+4.97091M$, down from $T+4.98889M$. The gain applies to $S$ and cannot be subtracted from the bound on the original integral for $c$.

For the [fixed set and logarithmic average](CANCELLATION.md#a-fixed-set-on-all-scales) of Part IV, let $s^2\in(5.25835,5.25845)$ be the prediction from independent densities. Either numerical hypothesis in a row suffices. The scale test is required on an unbounded sequence.

| $\mathcal C(S,S)/M$ at least | $\limsup A(Z)/s^2$ at least | Consequence |
| --- | --- | --- |
| 4.97091 | 94.54% | $T>0$ |
| 4.98819 | 94.87% | $T>0$ and $\mathcal J_Y(c)>-M$ |
| 5.04819 | 96.01% | $T>0$ and $\mathcal J_Y(c)>-0.94M$ |

The earlier sufficient share for the middle row was 95.21%. The available lower bound for the average is only about 70.1% of the prediction. None of the three rows is established.

## Papers and verification

| Draft | What to check | Reproduction |
| --- | --- | --- |
| [Even-factor correlation](../../reports/EvenCorrelation.pdf) · [source](even-correlation.tex) | Squarefree projection, common main term, signed series and the 16 finite enclosures | [C++](check_even_correlation.cpp) · [output](even-correlation-checks.txt) |
| [Single probe](../../reports/SingleProbe.pdf) · [source](single-probe.tex) | Endpoint difference, trilinear exponents, reflection and polynomial reconstruction | [Python](check_single_probe.py) · [output](single-probe-checks.txt) |
| [Switching at a marked prime divisor](../../reports/SemiprimeSwitch.pdf) · [source](semiprime-switch.tex) | Lower bounds for restricted product pairs and the revised sufficient thresholds | [Python](check_semiprime_switch.py) · [output](semiprime-switch-checks.txt) |
| [Moving multiplicative cutoff](../../reports/ParityAverage.pdf) · [source](parity-average.tex) | A separate sampling criterion for a logarithmic average with a weight on both endpoints. Its decay hypothesis is open. | [Python](check_parity_average.py) · [output](parity-average-checks.txt) |
| [Dispersion](../../reports/Dispersion.pdf) · [source](dispersion.tex) | Two comparison spectra agree on many other coefficients but give opposite signs at two. They need not come from arithmetic indicator functions. | [Python](check_dispersion.py) · [output](dispersion-checks.txt) |
| [Thin model](../../reports/ThinModel.pdf) · [source](thin-model.tex) | A single artificial labeling removes every twin pair at cost $2T+O_A(X/\log^A X)$ while preserving the stated mixed tests. The labels need not agree with actual primality. | [Python](check_thin_model.py) · [output](thin-model-checks.txt) |

At $X=2^{23}$ the positive part of the signed composite count is in $[1.504829,1.504830]M$ and the negative magnitude in $[0.546632,0.546633]M$. The net lies in $[0.958196,0.958197]M$. The independent sieve counts 41,608 twin pairs, giving $T/M\in[0.954801,0.954802]$. These finite enclosures give no lower bound on a limsup.

### Reproduce from this directory

Use Bash, Python 3.10 or later with NumPy, a C++17 compiler with 128-bit integer support, and GMP with C++ bindings. The C++ program includes [the Part II kernel](check_integral.cpp). To rebuild the PDFs use latexmk with pdfLaTeX and the packages listed in each source.

```bash
set -eu
out=$(mktemp -d)
echo "$out"
g++ -std=c++17 -O3 -Wall -Wextra -fsanitize=undefined -fno-sanitize-recover=all check_even_correlation.cpp -lgmpxx -lgmp -o "$out/even"
"$out/even" > "$out/even-correlation-checks.txt"
cmp "$out/even-correlation-checks.txt" even-correlation-checks.txt
echo "Verified even-correlation"
for name in single-probe dispersion parity-average semiprime-switch thin-model; do
  python3 -B "check_${name//-/_}.py" > "$out/$name-checks.txt"
  cmp "$out/$name-checks.txt" "$name-checks.txt"
  echo "Verified $name"
done
for name in even-correlation single-probe dispersion parity-average semiprime-switch thin-model; do
  latexmk -pdf -outdir="$out" -interaction=nonstopmode -halt-on-error "$name.tex"
done
```
