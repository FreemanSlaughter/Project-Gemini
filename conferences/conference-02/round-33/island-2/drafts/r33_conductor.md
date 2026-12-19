# Which sums must stay signed in an interval sieve?

[Elementary character identities and estimates | Actual primes and finite integer boxes. No estimate for the decisive signed sum.]

Take integer X large, a probability law on m in (X,2X], and c either -2 (prime roots m=p) or 2 (products m=ruv). Sieve m-c by a set of J odd primes q up to the square root of 2X+2. For odd m the full such sieve tests primality exactly. Let
\[
 g_q(m)=\frac{(q-1)\mathbf1_{m=c\bmod q}-\mathbf1_{q\nmid m}}{q-2},
 \quad g_S=\prod_{q\in S}g_q,
 \quad D_S=\prod_{q\in S}(q-2).
\]
This g is the average of the nontrivial characters at \(m/c\), extended by zero at nonunits. In particular \(g_q=0\) if q divides m. Put
\[
 \rho(m)=\prod_{q\nmid m\text{ in sieve}}(q-2)/(q-1).
\]
Then \(\mathbf1_{m-c\text{ survives}}=\rho(m)\prod_q(1-g_q(m))\).
For prime roots the prefactor is constant. For products either retain it inside every average or tilt the input by it and multiply the final answer by its original mean.

## Exact cost of forgetting the first cancellation

Use the probability law after any tilt, writing \(p_m\) for its masses. A character indexed by S has one nontrivial character at each q in S and no factor at other primes, including on nonunits. Let \(a_\chi=\mathbb E\chi(m/c)\), with \(a_{\emptyset}=1\). Compare
\[
 U=\sum_S D_S^{-1}\sum_{\chi\text{ indexed by }S}|a_\chi|,
 \qquad V=\sum_S |\mathbb E g_S(m)|.
\]
The signed answer before restoring the prefactor is \(\sum_S(-1)^{|S|}\mathbb E g_S\).

Since \(|a_\chi|\le1\), replacing it in U by its square gives a lower bound. Expand using two independent copies m,n. The kernel factors over the sieve primes. At q its value is
* 1 if q divides either input,
* 2 if the residues are equal and nonzero,
* \(1-1/(q-2)\) otherwise.

Every factor is nonnegative. Keep only m=n to get
\[
 U\ge\sum_m p_m^2\,2^{J-\omega_Q(m)},
\]
where \(\omega_Q\) counts distinct sieving primes dividing m. For prime roots this is at least \(2^J/|\mathrm{supp}(p)|\). For products of at most k primes it is at least \(2^{J-k}/X\). This argument applies to any subset of the primes left ungrouped, using the terms supported entirely on that subset. Consequently a scheme retaining separate absolute values on such terms for H primes and targeting a polylogarithmic total needs \(H\le\log_2 X+k+O(\log\log X)\).

## Group by conductor before taking the absolute value

For any fixed real \(u\ge1\), positivity and the three possible local values give
\[
 \sum_S u^{|S|}|\mathbb E g_S|
 \le \mathbb E\prod_q(1+u|g_q|)
 \le \prod_q(1+u/(q-2))\,\mathbb E(1+u)^{\omega(m-c)}.
\]
If \(\max p_m\le B/X\), the right side is \(O_u(B(\log X)^{2u})\).
Indeed the first product is \(O_u((\log X)^u)\). For the second term expand in squarefree divisors and sum over all positive integers up to 3X to get at most
\(3B\prod_{q\le3X,\ q\text{ prime}}(1+u/q)\).
The reciprocal-prime estimate here needs only \(\sum_{q\le y}1/q\le\log(1+\log y)+2\). To see it, compare with \(\sum_{q\le y}q^{-1-1/\log y}\) using \(1-e^{-v}\le v\). This latter sum is bounded by the log of the finite Euler product, at most \(\log(1+\log y)\) by integral comparison. The difference costs at most 2 because \(\sum_{q\le y}(\log q)/q\le2\log y\) follows by counting multiples of q in \(\lfloor y\rfloor!\). The replacement of 1/q by 1/(q-2) adds a convergent sum for odd q.

Thus \(V\ll B\log^2 X\). Even with no spread assumption, the pointwise bound at u=1 gives \(V\le X^{o(1)}\), since an integer with h distinct prime factors is at least \(h!\). For the uniform prime-root population one can keep \(B=X/\#\{X<p\le2X\}\) explicit. For equally weighted ordered k-tuples of primes with products in the interval, each integer has multiplicity at most k! and the tilt costs at most \(2^k\) relative to the constant baseline. Hence one can take \(B=2^k k! X/\#\{\text{tuples}\}\). Thin boxes really do pay for their size.

## Where the hard sum remains

At \(u=2\) the grouped tail with \(|S|>h\) costs at most \(O(B\log^4 X\,2^{-h})\). At \(B\le(\log X)^b\), choosing \(h=\lceil(4+b+A)\log_2\log X\rceil\) makes this \(O((\log X)^{-A})\). The same tail before grouping costs at least
\[
 2^{J-k}/X-\sum_{j=0}^h\binom Jj
\]
for the k-factor inputs. Each raw conductor class costs at most one. With the full sieve, even this discarded tail accounts for an enormous loss if estimated character by character.

The surviving signed sums can be written as the first h coefficients beyond the constant in
\[
 \mathbb E\prod_q(1-tg_q(m)).
\]
Small cardinality of S does **not** bound its conductor by a useful power of X. Products of two or three large primes can already exceed a distribution range. No positivity at shift two follows from these truncations alone.

## Finite example

At X=10000 the full odd sieve has J=33. For 1033 equally weighted prime roots, U is at least \(2^{33}/1033>8{,}315{,}522\). The grouped triangle bound \(\mathbb E\prod_q(1+|g_q|)\) is below 16. This checks the separation on the same roots as the coffee example. Both costs include the trivial term. A short exact calculation is in the companion script.
