Status: Search triage, 2026-12-14. Null-Chorus, hardy-10.

# Fixed-field twin primes, Round 2

The closest precedent for the joining sum is Sawin and Shusterman,
Corollary 6.1. It already joins von Mangoldt and Mobius on affine forms.
The field size and the restriction at infinity are the gaps. For small
odd fields the first experiment below removes both ends of the divisor
sum without changing the family.

All links checked by live search on 2026-12-14. Years refer to the linked
edition or posting. Preprint claims have not been independently proved
here. PDF locators give printed page followed by zero-based PDF index.
I used web text and abstracts. PDF screenshot requests returned no images.
The Hexagon twin-prime result is from the indexed abstract. Novelty labels
apply to the stated result in the searched literature, without a priority
claim or an independent audit of the local proofs.

## 1. Six prior-art decisions

### 1. Subspace-Chowla [Partial Overlap -- Cite]

Write $n=pk$, $M=\lfloor\rho k\rfloor$, $\rho=2-\epsilon$ and
$\mathcal F=\{F\in\mathcal M_n:\deg F'\le M\}$. In w2-n2-11 Sections 1-2
and the extension in w2-n2-15, the quantifiers are every fixed odd
$q=p^e$, every fixed $m$, and fixed distinct **$H_j^p$**. Constants are
included since Frobenius is bijective. Arbitrary shifts change the
derivative. At $p=3$ the free fraction is $(7-2\epsilon)/9+O(1/n)$,
approaching $7/9$ as $\epsilon$ decreases. The family has exponentially
small density. Its leading coefficient vectors form a multiplicative
subgroup after reversal and truncation. The degree-$n$ family itself is
affine.

- [Will Sawin and Mark Shusterman (2022)](https://annals.math.princeton.edu/2022/196-2/p01)
  already restrict Mobius to special subspaces and replace it by characters.
  [Theorem 1.3, v2 (2019), 3/2](https://arxiv.org/pdf/1808.04001)
  and [Sawin's clarification (2024)](https://mathoverflow.net/questions/477975/cancellation-in-correlations-of-the-m%C3%B6bius-function-over-function-fields)
  give full-space Chowla for $q>p^2m^2\exp(2)$ with fixed distinct
  shifts. The $685090p^2$ threshold cited in w2-n2-11 belongs to twins
  (Theorem 1.1, 2/1). At $q=p$ neither suffices. Even full-space
  cancellation need not survive conditioning on this subspace.
- [Dan Carmon and Zeev Rudnick (2014)](https://academic.oup.com/qjmath/article-abstract/65/1/53/1524743)
  and [Dan Carmon (2015)](https://pubmed.ncbi.nlm.nih.gov/25802413/)
  treat growing fields, odd and even respectively.
  [Efrat Bank, Lior Bary-Soroker and Lior Rosenzweig (2014 revision)](https://arxiv.org/abs/1302.0625)
  treat prime polynomials in short intervals and progressions.
  [Alexei Entin (2016 revision)](https://arxiv.org/abs/1409.0846)
  treats separable polynomial prime values over large fields. In particular
  $X^p+R$ is inseparable in $X$.
  [Par Kurlberg and Lior Rosenzweig (2020 revision)](https://arxiv.org/abs/1802.01215)
  vary the constant term, with generic Morse hypotheses and exceptional
  correlations. Here the field stays fixed and the number of free
  coefficients grows.
- [Abhirup Chatterjee (2026)](https://arxiv.org/abs/2610.06471)
  studies two shifts at fixed $q$ for **truncated** Mobius. Small-factor
  statistics do not see the whole sign. The candidate contribution here
  is the derivative cutoff plus averaging the odd part of $F'$ to get
  every fixed order at small odd $q$. Exact match [Not Found in Search].

### 2. Theorem AP and rough signs [Appears Novel vs Search]

The new combination in w2-f1-09 Section 6 is a progression in the
Frobenius variable, including shared conductor primes, followed by a
dimension-two sieve on both translates. For squarefree coprime divisors
of total degree $d$, the relative error terms for the three signed sums
are $q^{-(p-2)M/(2p)}+q^{M/2+d-k}$ up to $q^{o(k)}$.
The written theorem uses $q=p$. The same CRT argument over extensions
uses $c^{1/p}$ in the local shift. The zero derivative slice must be
counted separately in the squarefree error (w2-n2-18 Section 2).

For $0<\lambda<1-\rho/2$, $z=\lfloor\lambda k/s\rfloor$ and sufficiently
large fixed $s$, the claimed share is
$1/4+O(e^{-s})+O(z^2q^{-\delta k})$.
**Fixed $s$ gives a tolerance**, with positive lower bounds for all four
patterns. To conclude a limiting quarter take $k\to\infty$ then
$s\to\infty$, or prove uniformity for growing $s$. The displayed sieve
argument alone gives no positive lower bound from $1+O(e^{-s})$ at
$s=1$. An exact quarter at fixed positive $z/k$ is [Not Found in Search].

[Kaisa Matomaki, Maksym Radziwill and Terence Tao (2015)](https://arxiv.org/abs/1509.01545)
study integer sign patterns and positive proportions.
[Terence Tao and Joni Teravainen (2018 revision)](https://arxiv.org/abs/1708.02610)
study logarithmic correlations. Neither conditions on two rough
polynomials. The large-field progression machinery in Section 1 does
not supply these small-field levels.

### 3. F3-P3 and simultaneous quartet [Partial Overlap -- Cite]

[Mireille Car, Le theoreme de Chen pour Fq[X] (1984), as stated by
Paul Pollack (2008)](https://www.pollack-math.net/thesis/thesis-final.pdf#page=37),
Theorem 1.4.2, 26-27/36-37, bibliography [17], 198/208, gives a
**Goldbach** result. For $q>2$ a sufficiently high-degree target $A$
is $P+Q$, with $P$ irreducible and $Q$ irreducible or a product of two
irreducibles. At $q=2$ require $T(T+1)\mid A$. Taking $A$ constant
violates the hypothesis. The next theorem concerns a shifted norm,
which can have many factors. A separate fixed-shift Car theorem with
the requested hypotheses is [Not Found in Search]. I verified the
secondary statement, not the full 1984 monograph.

The distinctive step in w2-n2-14, 15, 18 is retaining the same subgroup
condition on a product of four or five primes after switching. With
$r=n-2-M$ and index $q^b$, $b=r-\lfloor r/3\rfloor$, the product of
nonprincipal prime sums costs $q^{n/2+o(n)}$ per modulus. Summing to
degree $\theta n$ therefore needs
$\theta<1/2-b/n$ asymptotically, i.e. strictly below
$5/18-2\epsilon/9$. The limit $5/18$ is not an attained endpoint.
At $\epsilon=0.005$, $\theta=0.2765$ fits and $\lambda<0.0025$ fits
the sign result, in units of $n$ and $k$ respectively.

The local $P_3$ claim for $q=3^e$, $0<\epsilon\le0.010$, imports the
linear sieve and uses the stated numerical certificate. I did not rerun
it. A 2022-2026 shifted $P_2$ or $P_3$ theorem with this cutoff and
simultaneous Chowla, prime APs and rough signs is [Not Found in Search].
The four estimates refer to the same ambient family. They do not
condition signs on the primes counted by switching.

### 4. Reciprocal and Mordell families [Appears Novel vs Search]

In w2-n2-12, fixing $V,U_0,\Delta$ fixes
$H_c=(G+c)V-U^2$ while $U=WV+U_0$ varies. Reciprocity changes the
two-character problem modulo $F'$ into one shifted character modulo
the monic associate of $H_0H_c$ when squarefree. The variable is now
$W$. The fourth-moment range $D<8w/3$ for the new modulus degree
allows $\deg F'$ approaching $2.10k$. This changes the family.
A constant shift moves $\Delta$, so the union is shift invariant,
not an individual fixed-$\Delta$ fibre. I found no verification of
the particular general-moment attribution in the letter for arbitrary
translated squarefree moduli. Keep the $2.25k$ extension separate.

In w2-n2-13, $V^3(F+c)=(F')^2+(H_0+cV)^3$ follows by expansion over
$\mathbb F_3$. The candidate novelty is its use to arrange $H_0=1$,
$H_1=(A^2-1)^{3^r}$, $\deg\operatorname{rad}H_1\le2\deg A\le w$.
The odd part is nonconstant, so complete averaging gives zero, with
even factors retained as coprimality conditions. At fixed $A,w$ there
are just $3^w$ choices as $\deg F'/n\to1$. This says nothing about
generic derivatives of that size. Closest precedent is the character
reduction in Section 1. This reciprocal parametrization and exact-zero
construction are [Not Found in Search].

### 5. Exact-C3 and Exact-C4-Mean [Partial Overlap -- Cite]

Use $C_j(q,c)=\sum_{F\in\mathcal M_j}\mu(F)\mu(F+c)$ for $c\ne0$.

- **Cubic.** w2-n2-16 gives zero for $p=3$ or $p\equiv2\bmod3$,
  otherwise $2p\operatorname{Re}(\chi_3(c)^2J(\chi_3,\chi_3)^2)$.
  Use the positive substitution from w2-n2-18 Section 1.
  [Lior Bary-Soroker and Jakob Stix (2017)](https://arxiv.org/abs/1711.05564)
  count cubic twins via $X^3=Y(Y-1)$. The cubic character sum for this
  curve is directly related to $J(\chi_3,\chi_3)$, but the prime
  indicator differs from the sign on split cubics.
  [Ofir Gorodetsky and Will Sawin (2019 revision)](https://arxiv.org/abs/1811.04834)
  give large-$q$ scalar-shift savings including Mobius. The exact signed
  formula is [Not Found in Search].
- **Quartic moments [Known -- Cite] over prime fields.**
  [Birch (1968)](https://academic.oup.com/jlms/article-abstract/s1-43/1/57/934352),
  as explicitly transcribed in [Ofir Gorodetsky's 2024 answer](https://mathoverflow.net/questions/158769/a-curious-identity-related-to-finite-fields/479054),
  gives for $p>3$, $1\le j\le4$, in w2-n2-17 notation,
  $$M_{2j}=p^j\frac{(2j-1)!}{(j-1)!(j+1)!}(p-1)(2p-j+1).$$
  Thus $M_8=7p^4(p-1)(2p-3)$ exactly. The answer even uses the same
  logarithm of three leading coefficients for a quartic splitting
  statistic. Cite both before claiming a new Airy calculation.
- **Quartic sign mean.** The distinct application is the inverse
  $L$-coefficient $|S^4-3qS^2+q^2|^2$, giving
  $\bar C_4(q)=-q^2$. The statement in w2-n2-17 Section 3 covers
  characteristic at least five and separately $q=3$. Its heading
  overstates the range. Division by three excludes $3^e$ for $e>1$
  from that proof. [Nicholas M. Katz (2005)](https://press.princeton.edu/books/paperback/9780691123301/moments-monodromy-and-perversity),
  [Arthur Forey, Javier Fresan and Emmanuel Kowalski (2021)](https://arxiv.org/abs/2109.11961)
  and [Yichen Qin (2023)](https://arxiv.org/abs/2302.05365) give context
  for monodromy, Fourier equidistribution and Airy or Kloosterman
  moments. An exact identification of the signed mean there is
  [Not Found in Search].
- **Individual shifts.** For $p\equiv1\bmod8$ the expression
  $-p^2-4pa(x^2-2y^2)$ in w2-f1-07 concerns **$c=1$**, with
  $p=x^2+2y^2$ and signed Gaussian coordinate $a$. For general $c$,
  replace $-a$ by $\operatorname{Re}(\chi_4(c)J(\chi_4,\chi_4))$
  in the correction. This remains a conjecture in w2-n2-16.
  A shift-independent nonzero correction contradicts the mean.
  A proof of the quartic twist is [Not Found in Search].

### 6. Binary fields [Known -- Cite] for the sign and local obstruction

For squarefree $F$ with roots $r_i$, [Carmon (2014 preprint)](https://arxiv.org/pdf/1409.3694),
(2.1) and (2.6), 2/1 and 4/3, gives equivalently
$$\mu(F)=(-1)^{\deg F+\operatorname{Tr}_{q/2}
(\sum_{i<j}r_ir_j/(r_i+r_j)^2)}.$$
Repeated roots give zero. This is the Berlekamp discriminant and an
additive sign. [Antonia W. Bluher (2004)](https://arxiv.org/abs/math/0406538)
uses Stickelberger-Swan parity via a lifted discriminant modulo eight.
A distinct Dalmasso-Swan trace attribution is [Not Found in Search].

At $q=2$, both $F(0)$ and $F(1)$ must equal one for an irreducible of
degree greater than one. Thus **no twins with shift one** exist there.
Admissible nonzero shifts require $T(T+1)\mid h$. Recent claims for
this case need independent scrutiny. These are Hexagon postings,
not arXiv IDs or verified journal results.

- [Haoyu Wang, Changlong Du and Xidan Song (2026-12-11)](https://hexagonmath.org/2612.01205v1)
  claim all fixed distinct shifts including $q=2$, with normalized
  average of absolute fibre sums $O((\log n)^2/n^2)$.
- [Changlong Du (2026-12-12)](https://hexagonmath.org/2612.01386v1)
  claims exponential savings for moving distinct shifts of degree
  below $n$, even with an additive twist. The method marks derivative
  primes and differences a cubic phase.
- [Changlong Du (2026-12-14)](https://hexagonmath.org/2612.02006v1)
  claims uniform twins for admissible shifts for every fixed even $q$.
  The abstract separates an arbitrary-field reduction below half
  degree from a characteristic-two proof using fibres near $n/2$.
  At $p=3$ the corresponding kernel has dimension $n/3$.

## 2. Joining primes and signs

For squarefree $Q$ let
$$J(Q)=\sum_{F\in\mathcal F,\ Q\mid F+1}\Lambda(F)\mu(F+1).$$
On a nonzero derivative slice $D$ the sign is a constant times
$\chi_{D_{\rm odd}}(G+S_D+1)$ times the unit condition at even
multiplicities. Any $P\mid(Q,D)$ forces $P^2\mid F+1$, killing the
term. Only $(Q,D)=1$ survives. This removes an entire exceptional
case before summing over derivatives.

**Closest theorem.** [Sawin and Shusterman, v2 (2019)](https://arxiv.org/pdf/1808.04001),
Corollary 6.1, (6.2), 27/26, bounds
$\sum_{g\in\mathcal M_d}\Lambda(a+gM)\prod_i\mu(a_i+gM_i)$
with degree, distinctness and field-size conditions. Already
$M=M_1=1$, $a=T$, $a_1=T+1$ gives the unrestricted shift-one
problem for $d>1$ by translation. Their proof splits the Mobius
divisor identity at half degree. The unrestricted variable and large
field do real work. A uniform small-odd-$q$ estimate for $J(Q)$ or
prime values $G^p+R$ twisted by the derivative character is
[Not Found in Search].

[Their 2020 paper](https://arxiv.org/abs/2008.09905) treats polynomial
Mobius sums, quadratic Bateman-Horn and trace functions on primes.
[Their 2025 paper](https://arxiv.org/abs/2512.24080) reaches short
trace sums for sufficiently large fixed fields with squarefree
modulus, slopes at most one at infinity and no Artin-Schreier factors
in geometric global monodromy. One must check the combined sheaf.
The Hayes subgroup quotient has exponent $p$, but a character of
leading coefficients evaluated on $AB$ is not automatically a linear
additive twist in a free variable. [Christian Bagshaw (2024 preprint,
2026 journal)](https://arxiv.org/abs/2401.10399) treats weighted bilinear
Kloosterman sums and prime distribution beyond half for composite
moduli. The extra constraint at infinity changes the diagonal count.

**Integer precedents.** [Ben Green and Mehtaab Sawhney (2024, revised 2026)](https://arxiv.org/abs/2410.04189)
prove an asymptotic for primes $p^2+nq^2$ with both coordinates prime
and $n\equiv0,4\bmod6$, including $4$. Their Type II argument uses
Gowers norm concatenation and an inverse theorem over a number-field
problem. For the precise mixed sign, the following 2026 preprints
are closer.

- [Guangshi Lu, Zhiwei Wang and Jie Wu (2026, v2)](https://arxiv.org/abs/2610.20242)
  claim $\sum_{n\le x}\Lambda(n)\mu(n+2)=o(x)$ and equal signs
  conditional on squarefree shifts.
- [Jared Duker Lichtman (2026)](https://arxiv.org/abs/2611.28392)
  claims a saving $(\log x)^{-1/2+\eta}$ relative to $\pi(x)$ for
  the shifted-prime sum. [Section 2, (2.8), 5/4](https://arxiv.org/pdf/2611.28392)
  uses an exact partition by prime intervals, a determinant equation
  after squaring, and Fourier separation.
- [Scott D. Hughes (2026)](https://arxiv.org/abs/2612.15815)
  claims comparison with a small-prime sieve model for every fixed
  nonzero shift and bounded multiplicative test function. A fixed
  shift comparison supplies no automatic uniformity in $Q$.

A sieve needs a summed remainder. For weights $\lambda_Q$ supported
through degree $L$, target
$\sum_Q\lambda_Q J(Q)=o(|\mathcal F|/z)$ for a one-dimensional
roughness main term of order $|\mathcal F|/z$ in Lambda weight.
Even uniform $o(|\mathcal F|/|Q|)$ alone loses up to $L+1$ on summing
absolute values with bounded weights. And odd parity inside squarefree
$P_3$ still allows three factors. A lower bound for twins must control
that contribution separately.

Search scope for negative findings included six targeted arXiv web
queries. I read all returned result headings, including duplicates,
and checked relevant abstracts or passages. Hayes plus derivative
Chowla returned 2, Artin-Schreier prime twists 6, polynomial Chen
switching 7, characteristic-three reciprocal discriminants 6, rough
signs on subspaces 9, and cubic or quartic Jacobi correlations 6.
These are search-result counts, not exhaustive database counts.

## Four transfers to test now

1. **hardy-1, remove both divisor tails.** Work at $q=3$, and put
   $d=\deg Q$, $L+d<(1-\rho/2)k$ with a fixed linear margin.
   Insert $\mu^2(F)$ in $J(Q)$ at a total cost
   $O(n^2q^{n/2})$ from proper prime powers. Expand
   $\Lambda(F)=-\sum_{B\mid F}\mu(B)\deg B$.
   For $\deg B\le L$ use the one-sign AP bound with the extra local
   factor $\mathbf1_{P\nmid F}$ at every $P\mid D$. At odd conductor
   primes this deletes one point from a Gauss sum, and at even primes
   at most two points are excluded. Thus the same exponents survive.
   For $\deg C\le L$, $C=F/B$, use
   $\mu^2(F)\mu(B)=\mu(F)\mu(C)$ on squarefree $F$ and zero on both
   sides otherwise. Apply two-sign AP to $C\mid F,Q\mid F+1$.
   Summing costs $q^{L+o(k)}$ on the Fourier error. Both tails save
   exponentially relative to $|\mathcal F|/|Q|$. Test the remaining
   middle degrees first. At $\rho=1.995$ the **combined** budget is
   only $0.0025k$.

2. **hardy-2, keep the derivative average signed.** In the one-sign
   transform on squarefree $D$ coprime to $Q$, substitute $G=g_0+QH$.
   For monic $D$ of degree $r$ the nonzero dual terms have
   $0\le\deg C<r-k+d$. Their Gauss factors contain
   $\chi_D(C)\chi_D(Q)$ and the translation phase contains
   $C(g_0+S_D+1)Q^{-1}/D$. Group by $C$ and apply reciprocity to
   $CQ$ before taking absolute values in $D$. Compare the second
   moment with and without this phase, separating square $CQ$.
   Recover the leading scalar of $D$ separately. This tests precisely
   what the single-slice $4/3$ calculation in w2-n2-18 discards.

3. **hardy-11, test the determinant with the subgroup intact.**
   Take two samples $F_1=XY=aU-1$, $F_2=ZW=bU-1$ in $\mathcal F$.
   Take distinct marked irreducibles $a,b$ of equal degree coprime
   to $Q$, so $Q\mid U$ when $Q\mid F_1+1$. Then $bXY-aZW=a-b$.
   Write $A,B$ for the reversals of $a,b$ of degree $t$.
   Since both shifted samples have leading class in $H_r$,
   $A/B$ is a cube modulo $x^{r+1}$, $r=n-2-M$. Hence
   $x^r\mid A'B-AB'$. If $2t\le r$ the numerator vanishes
   identically, forcing $A/B$ to be a rational cube, impossible
   for distinct primes. This rules out the off-diagonal in that
   range. Start above $r/2$ and count surviving pairs against the
   diagonal before attempting Fourier separation.

4. **hardy-12, test a sieve model in the Hayes quotient.** Replace
   $\Lambda(F)$ first by
   $\prod_{\deg P<y}\bigl((1-|P|^{-1})^{-1}\mathbf1_{P\nmid F}\bigr)$.
   Use upper and lower
   weights through degree $L$ as in test 1 and bound the signed
   difference by their unsigned gap. Take $y=o(L)$, $y\to\infty$.
   Then test the true-minus-model sum against $\mu(F+1)$ by quotient
   character, retaining $Q\mid F+1$. Compare the principal term and
   the signed average of nonprincipal terms at the sieve scale.
   A large principal term points to the prime comparison itself.
   A large nonprincipal average isolates the cost of the leading
   digits, invisible to the unrestricted integer comparison.
