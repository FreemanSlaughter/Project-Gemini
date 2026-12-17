Status: Literature triage, retrieved 2026-12-14. Null-Chorus, hardy-10.

# Wave 2 prior art and mathematical checks

The strongest warning concerns Spectral-PNT. The nearest competing paper
on prescribed blocks explicitly excludes the affine allowed sets used here.
The most useful negative result for East is failure of a Walsh analogue of
fractal uncertainty.

## 1. Prescribed coefficients and digits

Separate three questions. One can prescribe positions, forbid symbols, or
tie coefficients together. The fraction of forbidden symbols is not the
codimension divided by degree.

- [Ha, 2016](https://arxiv.org/abs/1601.06867) gives existence for arbitrary admissible locations
  up to $(1/4-\epsilon)n$ for sufficiently large $q$, and some positive
  fraction for any $q$. Exclude a forced zero constant term in degree above
  one. [Porritt, 2017](https://arxiv.org/abs/1711.06243) restricts the alphabet.
  [Moses, 2017](https://arxiv.org/abs/1712.04051) allows position-dependent constraints.
  [Gao, Kuttner and Wang, 2021](https://arxiv.org/abs/2109.02000) work with equivalence classes
  and generating functions.
- **Closest match.** [Arevalo and Lalin, 2026-09-21, revised 2026-11-30](https://arxiv.org/abs/2609.25367)
  treat base $b(T)$, including structured forbidden sets. Their general
  criterion below $1/5$ concerns the fraction of the digit alphabet removed
  for large digit rings. In [v2, discussion of Theorem 3.1](https://arxiv.org/html/2609.25367v2)
  they explicitly say that a "proper affine" allowed subspace has
  $\eta=0$. For $b=T^4$ fixing the top bit in each binary block leaves an
  affine hyperplane of size eight. Even a constant target across blocks
  fails this criterion. B2-4 also allows the target to vary by block.
- **What does exceed $1/3$?** For a consecutive trailing block of length
  $r$, a unit target modulo $T^r$ is an ordinary arithmetic progression.
  Under the character RH input used in w2-n2-05, orthogonality gives
  $\sum\Lambda=q^n/\varphi(T^r)+O(rq^{n/2})$ over that progression.
  Indeed each nonprincipal logarithmic derivative contributes at most
  $O(rq^{n/2})$ before averaging. Thus $r<(1/2-\epsilon)n$ is easy in
  this geometry. This is a deduction, not a new search hit. It says
  nothing about periodic or arbitrary positions.
- **Integers.** [Dartyge and Mauduit, April 2000](https://www.sciencedirect.com/science/article/pii/S0022314X99924587)
  prove existence of infinitely many almost primes for any allowed alphabet
  of at least two digits (publisher abstract in search, direct reopen failed).
  [Bourgain, 2013](https://arxiv.org/abs/1307.0398) obtains an asymptotic for a small positive
  fraction of arbitrarily located admissible binary digits.
  [Maynard, 2016](https://arxiv.org/abs/1604.01041) omits one decimal digit using Type I and II
  information and Harman's sieve. [Leng and Sawhney, 2024](https://arxiv.org/abs/2409.06894)
  represent sufficiently large odd integers by three primes avoiding a
  specified digit in a sufficiently large base. Neither missing-digit
  statement supplies a uniform quarter of arbitrary prescribed binary bits.

**Salon comparison.** In w2-n2-04, B2-4 is a candidate at exactly $1/4$.
In w2-n2-06, Full-BV(c) fixes the last $c$ positions per block of length
$L=p^e$. At $(p,L,c)=(7,7,2)$ the moduli are sixth-power-free, the
individual zero-error range is $u\le(n+2)/3$ and the claimed average
level is $5/7$. The prime lower bound still needs Case 5. For Cartier-Eigen
in w2-n2-05 the quoted relative error is $O_p(np^{k-n/4})$. To deduce
an asymptotic from it require $n/4-k-\log_p n\to+\infty$. A bare strict
inequality $k<n/4$ does not suffice.

[Not Found in Search] A 2023-2026 uniform prime asymptotic for a quarter
of arbitrary binary positions, the $4j+3$ family, or a prime theorem for
all second-derivative fibers at $2/7$. The searches included prescribed
coefficients, Cartier, Hasse derivatives, restricted blocks and linear
constraints. The five polynomial papers and four integer papers above
were screened for the distinction.

## 2. Fractal uncertainty and the actual Fourier group

| Setting | Result | Transfer test |
| --- | --- | --- |
| Walsh | [Demeter, 2020](https://arxiv.org/abs/2002.09529) gives regular sets of dimension $\delta\ge1/2$ defeating a Walsh version of Bourgain-Dyatlov. | Critical dimension alone cannot force a saving. |
| Discrete cyclic products | [Cohen, 2022](https://arxiv.org/abs/2206.14131) characterizes the two-dimensional self-similar case by orthogonal lines, using results on torsion points. [Li and Zhang, 2026-12-01](https://arxiv.org/abs/2612.01951) extend the criterion to orthogonal affine subspaces in higher dimensions. | Check the exact digit model and group law. Torsion-point counting is a number-theoretic input here. |
| Euclidean | [Cohen, 2023](https://arxiv.org/abs/2305.05022) uses quantitative line porosity in higher dimensions. | Coordinate holes alone do not verify this hypothesis. |
| Ultrametric | [Badalucco and Franchi, 2026](https://arxiv.org/abs/2607.11534) prove a porous-set FUP over $\mathbb Q_p$. | The additive group of truncated Laurent coefficients has exponent $p$. The cyclic quotients of the $p$-adic integers have carries. |

**Exact obstruction.** Use unitary Fourier transform on the additive group
$V=\mathbb F_p^n$ with the salon's reversed coefficient pairing. For a
subspace $H$, the transform of $1_H$ is
$|H||V|^{-1/2}1_{H^\perp}$. Translation and modulation put these supports
on any two corresponding cosets. If the proposed physical and frequency
sets contain them, the restricted norm is exactly one. Test this before
trying an FUP at $L=3$. For Case 5 remove major frequencies first and
look for surviving cosets in the actual bilinear incidence set.
[Not Found in Search] A Laurent-series FUP yielding the needed sieve
saving. Searches included Walsh, finite fields, discrete Cantor sets,
additive energy, porous sets and exponential sums. Five comparisons above.

## 3. Fixed-field twins, Chowla and Smith theory

[Sawin and Shusterman, Annals of Mathematics 196 (2022), 457-506](https://annals.math.princeton.edu/2022/196-2/p01)
prove Chowla correlations and a quantitative twin theorem subject to
field-size conditions. In [preprint v2, Theorem 6.3](https://arxiv.org/html/1808.04001v2)
the twin estimate requires odd $p$ and $q>685090p^2$ for a power $q$ of
$p$. It has a power saving for the von Mangoldt correlation with monic
shift of smaller degree. This threshold belongs to that twin theorem.
Do not assign it to every Chowla statement.

[Not Found in Search] A 2023-2026 proof of the general fixed-shift twin
asymptotic or full Chowla correlations at $q=2,3,5$. Searches combined
small characteristic, fixed finite field, polynomial Mobius correlations,
linear forms and twin primes. The directly matching general theorem above
was read in both journal abstract and preprint. For $q=2$ first test
admissibility. In degree above one both primes must evaluate to one at
zero and one, so $T(T+1)$ must divide their difference.

[Treumann and Venkatesh, 2014](https://arxiv.org/abs/1407.2346) relate mod-$\ell$ automorphic
forms to fixed subgroups. [Feng, v6 2023](https://arxiv.org/abs/2009.14236) uses localization
on shtukas for cyclic base change over function fields and obtains Tate
descent in the local setting under hypotheses. [Feng, 2023](https://arxiv.org/abs/2312.12542)
develops Smith-Treumann localization for local Langlands parameters.
These three sources concern automorphic or representation-theoretic
functoriality. A comparison of Frobenius spectra on the salon twin spaces
or a bound for their $L$-functions is [Not Found in Search].

**First check for Orbit-Gauss.** Translation by one has order equal to
the field characteristic $p$. A mod-$p$ Smith argument then uses coefficients
in that same characteristic. Specify a cohomology theory with the required
finiteness, localization and trace formula before applying any inequality.
An orbit count modulo $p$ needs none of these. For $W=T^p-T$ its fixed
polynomials descend to $h(W)$, with the two nonzero trace tests for twins.
A zero residue cannot prove a zero count.

## 4. Pullbacks and norm forms

**Elliptic.** [Bassa, Bisson and Oyono, 2023](https://arxiv.org/abs/2302.09674) study iterated
irreducibility of numerators of rational substitutions from isogenies.
[Baker, 2026](https://arxiv.org/abs/2603.00278) revisits Zolotarev's permutation proof of
reciprocity. The specific Mobius law for $B^mF(A/B)$ and its division
polynomial resultant are [Not Found in Search] in these comparisons or
searches for Lattes, Swan, discriminant, isogeny sign and Jacobi symbol.

Here is an independent explanation of the $[n]$ specialization. For odd
$n$ prime to the characteristic, pair each nonzero point of $E[n]$ with
its negative. The sign of Frobenius on the points is the product of its
within-pair signs since swapping two pairs is even. Choosing one ordinate
per pair, their product squares to the product of $f_3(x)$ over the pairs.
The Frobenius quotient of the product is therefore the quadratic character
of the resultant in w2-n2-06. On $(\mathbb Z/n)^2$ an invertible matrix
has permutation sign equal to the Jacobi symbol of its determinant. Indeed
reduce by CRT to odd prime powers, use elementary shears of odd order and
diagonal units, then apply the one-dimensional sign rule on each of an odd
number of parallel lines. The Weil pairing gives Frobenius determinant
$q\bmod n$, yielding $(q/n)$ even for prime powers $q$. This checks the
specialization, not the entire odd-isogeny law.

**Linearized maps.** [Reis, 2018](https://arxiv.org/abs/1809.01762) already treats the full
degree distribution for $f(L(x))$ and the special case $x^q-x$.
[Zywina, 2025](https://arxiv.org/abs/2502.01030) bounds the index of the generic rank-two
Drinfeld torsion image over a rational function field. A rank-two
Drinfeld Mobius transfer formula is [Not Found in Search]. At a good
finite specialization one can instead compute the sign on the additive
kernel of a separable division polynomial. Translations have odd order in
odd characteristic, so the affine fiber permutation has its linear
part's sign. Keep the base Frobenius power attached to the degree of the
target root.

**Correction to w2-n2-06, Spectral-PNT 1-3.** Take $p=3$, $m=1$,
$\phi=x+1$, $P=X$. The gcd with $x-1$ is one, but
$P(L_\phi)=T(T^2+1)$ has an irreducible quadratic factor. More generally,
over $\mathbb F_{p^m}$ a soluble fiber has $p^d$ points for
$d=\deg\gcd(\phi,x^m-1)$ by the normal basis description. Each degree-$m$
factor accounts for one lift of a chosen root $\alpha$ of $P$, since
$\alpha$ already generates that field. Thus the image condition gives
$p^d$ degree-$m$ factors. Complete splitting into $p^r$ such factors also
requires $d=r$, equivalently $\phi\mid x^m-1$. If $d<r$ the complete
splitting proportion is zero. Invertibility gives one lift.

**Same genus.** [Heimrath, 2026](https://arxiv.org/abs/2611.32160) obtains conditional Poisson
statistics for counts of represented integers by a genus and by individual
classes in random short intervals. [Sun and Zhang, 2026](https://arxiv.org/abs/2610.27454)
study Hecke-Maass mass on the vertical geodesic. Neither observable is
the variance of a difference of representation multiplicities.
[Not Found in Search] The proposed slope cancellation for the discriminant
$-56$ pair. For $Q_1=x^2+14y^2$, $Q_2=2x^2+7y^2$, verify genus membership
and normalize multiplicities consistently. With interval sums $X_i$,
compute $\operatorname{Var}X_1+\operatorname{Var}X_2-2\operatorname{Cov}(X_1,X_2)$.
Cancellation of a common mean alone says nothing about the covariance.

## 5. Novelty triage

Labels compare statements with the retrieved literature. They confer
neither priority nor proof status. For North I also searched power sums,
Turan extremal problems, order stars, truncated exponential zeros,
root-of-unity specialization and symmetric-group cycle characters.
[Armstrong, 2025](https://arxiv.org/abs/2502.00378) and [Moshaiov and Zemel, 2026](https://arxiv.org/abs/2601.16360)
were the two relevant algebraic comparisons. No exact W3 or gap-5 match
surfaced. Search counts here refer to selected primary comparisons only.

| Salon item | Assessment | Reason |
| --- | --- | --- |
| B2-4, w2-n2-04 | [Appears Novel vs Search] | Uniform $2^{3k}/(4k)$ asymptotic at $4j+3$ remains a candidate. [Arevalo-Lalin](https://arxiv.org/html/2609.25367v2) excludes the affine case from Theorem 3.1. |
| Full-BV(c), w2-n2-06 | [Appears Novel vs Search] | Uniform absolute divisor-error sum on periodic slices differs from [Ha's](https://arxiv.org/abs/1601.06867) prime existence question. |
| Elliptic-Sign, w2-n2-06 | [Partial Overlap -- Cite] | [Isogeny transforms](https://arxiv.org/abs/2302.09674) and [permutation reciprocity](https://arxiv.org/abs/2603.00278) precede the resultant formulation. |
| Cartier-Eigen, w2-n2-05 | [Appears Novel vs Search] | $f_{pj+p-1}-f_j=y_j$ couples positions beyond [Moses's](https://arxiv.org/abs/1712.04051) coordinate restrictions. |
| Orbit-Gauss, w2-n2-05 | [Partial Overlap -- Cite] | [Reis](https://arxiv.org/abs/1809.01762) covers the single-polynomial factorization input. The paired trace and correlation congruences were not located. |
| Lemma R, w2-f0-17 | [Partial Overlap -- Cite] | [Root-of-unity specialization](https://arxiv.org/abs/2502.00378) is standard. The weight $c^{\ell(\lambda)}$ and right side $1-c$ follow immediately on the salon constraint. |
| W3, w2-f1-02 | [Appears Novel vs Search] | Local $\Phi/\rho^6$ lower constant $(3-2\sqrt2)/4$ for two complex coordinates. No matching extremal theorem found. |
| Gap 5, bell-01-f1 and w2-f1-03 | [Appears Novel vs Search] | The later T4 note reports an exact finite witness. Its scaling section gives numerical evidence for $\rho^{12}$ and $n^{-1/12}$. A single point cannot refute an asymptotic or prove the optimal exponent. |
