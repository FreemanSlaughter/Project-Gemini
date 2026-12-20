# Cancellation at distance two

[Part IV, 13 pages](../../reports/FixedShiftCancellation.pdf) · [LaTeX](cancellation.tex) · [Part III](ADAPTIVE.md) · [Part II](LOWER-BOUND.md) · [Part I](README.md)

**Twin primes remain open.** The new estimate falls short of $-M$ by $0.017277M$. The proof of a bound above $-M$ on an unbounded sequence is still missing. The calculations below distinguish two populations and two different integrals.

## The original coefficient

Both endpoints must lie in $I=[X,2X]$. Write $T$ for the number of twin prime pairs there and $M=2C_2X/\log^2 X$, with $C_2$ the twin prime constant. Fix $0<\eta<1/3$, let $Y=X^{1/3-\eta}$ and remove intervals of radius $Y/(qX)$ about the reduced fractions $a/q$ with $q\le Y$. Write $\mathcal J_Y(v)$ for the integral of $|\widehat v(\alpha)|^2\cos(4\pi\alpha)$ on the remainder.

For $c$ indicating the composites with least prime factor at least $X^{1/8}$, the drafts give the following eventual estimates.

| Source | Interval for $(T-\mathcal J_Y(c))/M$ | Lower bound for $\mathcal J_Y(c)/M$ from $T\ge0$ |
| --- | --- | --- |
| Part III | $(0.980019,1.017503)$ | $-1.017503$ |
| Part IV, pp. 7–9 | $(0.980063,1.017277)$ | $-1.017277$ |

A bound $\mathcal J_Y(c)>-M$ by itself would still permit $T=0$ in this interval. The stronger target $\mathcal J_Y(c)\ge-0.94M$ forces $T>0.040063M$ eventually on the same scales.

Part IV keeps the arithmetic estimates of Part III and improves the numerical integration. On cells with distinct bins it averages the length of an available interval of sieve levels, retaining only a single admissible candidate. The derivative is bounded on six strips of that interval. Of five comparisons, the new sums win at upper depths four and five and lower depth four. The larger bound is used once per depth.

## Restricting both endpoints

Put $R=\mathbf 1_{P^-(n)\ge X^{1/6}}$ on $I$, where $P^-$ is the least prime factor. Put $S=R\mathbf 1_{\Omega(n)\in\{2,3\}}$, counting factors with multiplicity. For $\mathcal C(A,B)=\sum_n A(n)B(n+2)$, Part IV, pp. 2–6 gives

$$
3.68865<\frac{\mathcal C(S,S)-T}{M}<4.98889,
\qquad
0.26946<\frac{T-\mathcal J_Y(S)}{M}<1.56979 .
$$

When one endpoint is allowed to range over all of $R$, the error in each orientation is below 2.874% of its main term. The error with **both** endpoints in $S$ remains the missing estimate. The following tests would each suffice on arbitrarily large scales.

| Open lower bound on $\mathcal C(S,S)/M$ | Eventual implication |
| --- | --- |
| $4.98889$ | $T>0$ |
| $5.00617$ | $T>0$ and $\mathcal J_Y(c)>-M$ |
| $5.06617$ | $T>0$ and $\mathcal J_Y(c)>-0.94M$ |

The last conclusion also follows from $\mathcal J_Y(S)\ge-0.19218M$. The product calculation uses [the two-cutoff paper](../../reports/ProductCancellation.pdf) with its top exponent reduced to $1/6$. It uses the factor-count arc argument of Part I, the distribution argument of Parts II and III, and the cited results of [Pascadi](https://arxiv.org/abs/2505.00653v2). The first table does not use the new product estimate.

### A fixed set on all scales

Take $\mathcal B$ to consist of integers $n$ with two or three prime factors, each at least $n^{1/6}$. Define

$$
 A(Z)=\frac{1}{2C_2\log Z}
 \sum_{\substack{n\le Z\\ n,n+2\in\mathcal B}}\frac{\log^2 n}{n}.
$$

Page 10 identifies this average up to $o(1)$ with the logarithmic average of $\mathcal C(S,S)/M$ over $2\le X\le Z$. The prediction from independent densities is $s^2\in(5.25835,5.25845)$, with $s=\lim (\log X/X)\sum S$. The draft gives $\liminf A(Z)\ge3.68865$. A limsup reaching **95.21%** of the prediction would force both twin pairs and $\mathcal J_Y(c)>-M$ on a set of scales of positive upper logarithmic density. The corresponding sufficient fraction for $-0.94M$ is **96.4%**. Neither is known here.

Pages 11–12 construct a single artificial labeling of the integers, changing labels only among primes and certain semiprimes. It matches the prime transform to arbitrary logarithmic accuracy, preserves the mixed estimates and never selects a distance-two pair. This illustrates why compatibility across overlapping intervals alone does not resolve the sign. The construction changes which numbers are called prime and cannot disprove the conjecture.

## Four companion papers

Four AI subagents developed separate arguments. Their conditions are alternatives. The numerical gains in different papers cannot be added together.

| Draft and source | Result and limitation | Checks |
| --- | --- | --- |
| [Unequal character twists](../../reports/PhaseCancellation.pdf) · [source](phase-cancellation.tex) | The distinct rational twists of the specified character sum contribute $O(XR^{-5/2})$ for the paper's parameter $R$. At $R=\log X$ this is $o(M)$. The constant coefficient survives. | [Code](check_phase.py) · [output](phase-checks.txt) |
| [Two cutoffs for product counts](../../reports/ProductCancellation.pdf) · [source](product-cancellation.tex) | At the paper's cutoff $1/5$, either a prime-to-product count at most $2.2016M$ or a composite-to-product count at least $5.8449M$ would suffice for $-0.94M$. Both tests are open. | [Code](check_product_cancellation.py) · [output](product-cancellation-checks.txt) |
| [Parity of shifted primes](../../reports/ShiftParity.pdf) · [source](shift-parity.tex) | A 10.1% share of the specified even-parity class would suffice. The comparison example depends on a proposed extension of an argument of Hughes and needs separate review. | [Code](check_shift_parity.py) · [output](shift-parity-checks.txt) |
| [Signed dilation moment](../../reports/SignedDilation.pdf) · [source](signed-dilation.tex) | The coefficient drops from $1/2$ to below $0.060130$. The test then needs a moment bound for multipliers extending to $X^{0.995+o(1)}$. The bound is open. | [Code](check_signed_dilation.py) · [output](signed-dilation-checks.txt) |

## Reproduction

Run in `research/fixed-shift` with assertions enabled. Use Python 3.9 or later, a C++17 compiler with signed 128-bit arithmetic, GMP and its C++ headers. The [main checker](check_cancellation.py) uses the stored [Part III sums](adaptive-checks.txt) and [new sums](width-checks.txt) as inputs. To recompute the former see [Part III](ADAPTIVE.md). To recompute the latter run the [width calculation](check_widths.cpp). It visits all ordered cells and can take several minutes.

~~~sh
set -e
out=$(mktemp -d)
g++ -std=c++17 -O3 -Wall -Wextra check_widths.cpp -o "$out/widths"
"$out/widths" > "$out/widths.txt"
diff -u width-checks.txt "$out/widths.txt"
python3 -B verify_adaptive.py
python3 -B check_cancellation.py > "$out/constants.txt"
diff -u cancellation-checks.txt "$out/constants.txt"
g++ -std=c++17 -O3 -Wall -Wextra check_two_integrals.cpp -lgmpxx -lgmp -o "$out/integrals"
"$out/integrals" > "$out/integrals.txt"
diff -u two-integral-checks.txt "$out/integrals.txt"
python3 -B check_phase.py
python3 -B check_product_cancellation.py
python3 -B check_shift_parity.py
python3 -B check_signed_dilation.py
~~~

For parallel computation `widths i m` processes the cells whose first bin index is congruent to `i` modulo `m`. Use each index from zero to `m-1` once and sum the integer numerators for each sign and depth. The [constant checks](cancellation-checks.txt) use rational outward bounds. The [two-integral calculation](check_two_integrals.cpp) reports [finite enclosures](two-integral-checks.txt) at fourteen values of $X=K^4$ through $6{,}250{,}000$ with $\eta=1/12$. The original coefficient is above $-0.94M$ in all fourteen. These finite results give no unbounded sequence.

Rebuild the five PDFs with TeX Live.

~~~sh
out=$(mktemp -d)
for name in cancellation phase-cancellation product-cancellation shift-parity signed-dilation; do
  latexmk -pdf -halt-on-error -interaction=nonstopmode -outdir="$out" "$name.tex"
done
~~~

These are research drafts. The programs check arithmetic, identities and finite data. The analytic estimates, passage to limits and use of the cited papers have not been formally verified or independently peer reviewed.
