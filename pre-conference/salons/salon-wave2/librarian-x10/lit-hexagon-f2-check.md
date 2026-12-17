Status: Round 3, 2026-12-14. Source comparison, not proof certification.

# Paper A and the binary Type II sum

**Freeze decision.** Cite all three postings. The first already states
stronger full-space Chowla and covers the unconditioned derivative cutoff.
The second claims exponential full-space Chowla. The third claims full-space
twins, including the admissible binary square shifts. None of those
statements supplies the Chen count on the specified affine space. Avoid
priority claims for the sign, the cubic, Chowla, or derivative restriction.

I read the Hexagon v1 pages and linked PDF text on 2026-12-14. All Hexagon
results below are **unverified preprint claims**. The authors report Lean
work. I did not check the formal statements, builds or proofs. The web
screenshot request returned no usable page images. Page numbers follow
the printed PDF text, indexed from one. I checked delicate formulas against
the direct PDF text where available. In particular the indexed rendering
of the bin bound on p. 39 of [T] garbles the minus in $m-8H$.

## 1. Overlap

### [W] The sign and the absolute fibre mean

Haoyu Wang, Changlong Du and Xidan Song, [Chowla Correlations of the
Mobius and Liouville Functions in $\mathbb F_q[T]$ over Finite Fields of
Characteristic 2](https://hexagonmath.org/2612.01205v1), 11 Dec 2026.
[PDF](https://hexagonmath.org/pdf/2612.01205v1), Theorems 1.1-1.4,
3.1 and 6.1, pp. 2-5, 9-10 and 20-22.

Write $F=A^2+TB^2$, with $A,B$ their $F_0,F_1$. At $n=2m$, $A$ is
monic of degree $m$ and $\deg B<m$. At $2m+1$, $B$ is monic of degree
$m$ and $\deg A\le m$. For fixed $q=2^r$ and fixed distinct polynomial
shifts of any order, [W] claims
\[
 q^{-n}\sum_B\left|\sum_A\prod_j\mu(A^2+TB^2+h_j)\right|
 \ll_{q,\mathbf h}(\log n)^2/n^2 .
\]
This includes mixed shifts and both parities. For odd degree with $B$
irreducible the conditional bound is $O((\log m)/m)$. The irreducible
object is $B$, since $F'=B^2$. They also claim the full bound with a
Boolean phase of degree at most two, $U^2\ll(\log n)/n$, and binary
Liouville fibre cancellation $O_{\mathbf h}(1/n)$ by expanding square
divisors. Theorem 1.3(C) gives $O_{\mathbf h}((t+1)/n)$ on binary
squarefree progressions of degree $t$ with $3t\le\lfloor n/2\rfloor$.

**Exact dictionary for w2-x12-00 (1) and (3).** Split again,
$A=a^2+Tz^2$, $B=c_0^2+TD^2$. At $P\parallel B$ write $b=T\bmod P$,
$\sigma=b^{1/4}$ and evaluate all letters at $b$. Then
\[
 x=(a+\sigma^2z)^2,\qquad v=(z+\sigma D)^2,\qquad B'=D^2.
\]
The argument in [W] (3.4) satisfies
\[
 \left(\frac{(z+\sigma D)^3}{D^2(a+\sigma^2z)}\right)^2
 =\frac{v^3}{B'(b)^2 x}.
\]
Absolute trace is invariant under squaring. Both factors vanish at
$x=0$. This is the same local sign, including the coefficient. The
double pole is in the rational differential at a simple root of $B$.

The traced residues agree even at repeated primes. In Paper A notation
$g=A'/A$, $h_B=B'/B$, [W] (3.3) uses
$U+T^2g h_B^2+V$ instead of $U+Tg h_B+V$. Here is a direct check.
Since $g'=g^2$ and $h_B'=h_B^2$, the residue of
$(T^2g h_B)'$ vanishes and
$\operatorname{Res}T^2g h_B^2=\operatorname{Res}T^2g^2 h_B$.
At a root $b$ of multiplicity $e$, $g$ is regular on units and
$h_B$ has at most a simple pole with residue $e\bmod 2$. Thus the
last residue equals $(e b g(b))^2$, the square of the Paper A cross
residue. Taking trace proves equality. [W] (3.5) separates
$\deg F+\Phi^\infty$ from the finite factors. Over the binary field
this must equal $c+I$ modulo two wherever both formulas hold, by the
finite comparison and the two sign identities. [W] Theorem 3.1 assumes
$\deg B\ge1$. Paper A also treats $B=1$, gives the explicit infinity
coefficient and proves minimal local modulus on unrestricted jets.
Both require coprimality for a nonzero sign.

**Cancellation.** [W] Sections 3-5 hold the derivative coordinate
fixed. Increments with $P\mid\Delta a^2+T\Delta z^2$ preserve the
denominator and the zero set. With denominator fixed, the cube has
binary degree at most two. Three differences kill it. They group
primes, use Walsh bounds and reverse the Gram sum by multiplying or
dividing by $T$ according to the constant terms. This exchanges the
two coordinates. Exceptional rows and columns each cost
$O((\log m)/m)$ and their intersection costs the product.

Paper A Section 2 uses a different estimate. For $P\nmid H$ simple
in $B$, shear and scale the pair to
$\mathbf1_{x^2+x\ne0}\psi(cz^3/(x^2+x))$. Translation by one kills
half the Fourier coefficients. With $Q=2^{\deg P}$, Parseval gives
mean absolute unnormalized transform at most $Q/\sqrt2$ and the
cubic root count gives maximum $4Q$. Completion samples the mean
jointly at small factors. The resulting $n^{-(1-2^{-1/6})}$ is weaker
than [W] even after dropping their outer absolute value.

**Same family.** Put $s=\lfloor k/1000\rfloor$, $n=2k$.
Paper A Section 3 has $\deg B<k-s$, density $2^{-s}$ and $n-s$
free digits. [W] Theorem 1.4(i) allows $\deg B\le d=\lfloor\theta k\rfloor$
for fixed $1/2<\theta<1$, even products of distinct square shifts,
and subsets determined by $(B,A\bmod B)$, normalized by the entire
cutoff family. The exponent in $k$ is
$\min(\theta-1/2,(1-\theta)/2)$ up to polynomial factors.
Take $\theta=999/1000$ and impose the exact strict cutoff as a subset.
The normalization ratio is at most two. Section 6 writes $A=R+BL$,
cancels infinity and bounds quadratic sums in $L$ by polar rank.

A class $F\bmod M$ need not be determined by $(B,A\bmod B)$.
Paper A gives exponential pair cancellation in every squarefree class
of degree $t\le s-\epsilon k$. [W] 1.4 alone does not state this.
[W] 1.3(C) concerns full space. Do not infer novelty from that distinction.

### [E] Uniform Walsh estimates

Changlong Du, [Uniform Exponential Bounds for Chowla Correlations with
Varying Shifts over Every Finite Field of Characteristic Two](https://hexagonmath.org/2612.01386v1),
12 Dec 2026. [PDF](https://hexagonmath.org/pdf/2612.01386v1),
Theorems 1.1-1.2 and Corollary 7.2, pp. 2 and 18.

For every order $j$, all powers of two, $n\ge n_0(j)$, distinct shifts
of degree below $n$, any additive character and either $\nu=\mu$ or
$\lambda$, the claim is
\[
 \left|\mathbb E_{F\in\mathcal M_n}\chi(F)\prod_{i=1}^j\nu(F+h_i)\right|
 \le q^{-\delta_j n}.
\]
For Mobius the stated one- and two-point exponents may be any positive
values below $1/74$ and $1/4114$, with adjusted thresholds. Du
averages irreducible multipliers $\pi$, marks a large prime in each
half-derivative of $\pi(F+h_i)$, uses orthogonality of centered mark
counts, eliminates other factors by triples of differences and completes
one cubic. Moving shifts give exponential decay of fixed Gowers norms.
The displayed bound controls a global twist. [W] takes absolute values
inside the derivative average.

Corollary 7.2 costs $q^j$ for codimension $j$. For Paper A's pair
$s/n\to1/2000>1/4114$, so direct restriction already fails before
adding any progression. On full space it beats Paper A even in any
fixed progression by character expansion.

### [T] What the twin claim counts

Changlong Du, [Uniform Twin Primes and Goldbach's Conjecture over
$\mathbb F_q[T]$ in Characteristic Two](https://hexagonmath.org/2612.02006v1),
14 Dec 2026. [PDF](https://hexagonmath.org/pdf/2612.02006v1),
Theorems 1.1-1.4 and Corollary 1.5, pp. 1-4.

For fixed even $q$ put
$\mathfrak S_q(h)=\prod_P(1-\nu_P(h)/|P|)(1-1/|P|)^{-2}$,
where $\nu_P$ counts distinct residues $0,h$. For all admissible
$0\ne h$ of degree below $n$, uniformly, the claimed count of monic
degree-$n$ primes $P$ with $P+h$ prime is
$(1+o(1))\mathfrak S_q(h)q^n/n^2$. This also counts ordered
equal-degree Goldbach pairs. For admissible monic targets $L$ of degree
$n$ the claimed ordered count in degrees $(n,n-1)$ is
$(1+o(1))\mathfrak S_q(L)q^{n-1}/(n(n-1))$. At $q=2$ admissibility
requires divisibility by $T(T+1)$, equivalent for $H^2$ and $H$.
These are qualitative relative errors. The quantitative compact-box
error below is intermediate.

Paper A Section 4 uses Hayes characters, the linear sieve and switching
to count $\gg_H 2^{n-s}/n^2$ primes in the specified family with
$P+H^2$ squarefree, at most two prime factors, each of degree at least
$n/8$. Full-space twins imply full-space examples. A density $2^{-s}$
family can miss every such pair without contradicting [T]. The depth-one
condition in [T] Section 9 fixes one coefficient for unequal degrees.
It does not impose the $s$ pins. The pair correlation and Chen count
in Paper A concern different populations.

**Suggested citation text.**

> Recent preprints of Wang, Du and Song [W] and Du [E] claim stronger
> full-space Chowla bounds in characteristic two. The simple-prime phase
> in [W, (3.4)] agrees with ours after Frobenius, and [W, Theorem 1.4]
> also treats even correlations on derivative-restricted families.
> Du [T] further claims uniform twin-prime asymptotics on the full
> monic space. We give a direct Fourier proof for square shifts and
> obtain progression estimates and a shifted squarefree almost-prime
> result on the same coefficient-restricted family. We do not use
> these preprints in our proofs.

Use the last sentence only if it matches the final manuscript.
Title, author and topic searches found no matching arXiv record or
substantive MathOverflow or blog review for the three v1 texts.
[Mathfell on W](https://mathfell.com/claims/chowla-finite-fields-characteristic-two-2026-12-11),
[Mathfell on E](https://mathfell.com/claims/chowla-characteristic-two-uniform-exponential-2026-12-12)
and [Mathfell on T](https://mathfell.com/claims/characteristic-two-function-field-twin-primes-goldbach-2026-12-14)
catalogue claims. This search cannot establish absence or priority.

## 2. What reaches Type II

**Answer.** I found a direct one-third estimate and a stronger
off-center estimate for the precise shifted Mobius kernel, both
unverified. I found no published transfer to the balanced binary sum
with the pins and the shifted squarefree $P_2$ restriction. [T] claims
to bypass the balanced sum. The distinction matters even for a fixed
positive saving.

### [B] Direct Type II and shifted primes

Changlong Du, [Bilinear Sums up to the One-Third Range and Fixed Shifts
of Primes in Characteristic Two](https://hexagonmath.org/pdf/2612.01583v1#page=1),
2026, unverified preprint, Theorems 1.1, 1.3-1.5 and Remark 1.3.
For $a,b$ independently uniform monic of degrees $A,B$, complex
one-bounded weights, $N=A+B$, $B\ge1$, $g=N-3B\ge\lfloor\sqrt N\rfloor$,
fixed even $q$, $f=\mu$ or $\lambda$, the claim is
\[
 |\mathbb E_{a,b}\alpha(a)\beta(b)f(ab+h)|
 \le q^{-B/2}+q^{-c(q)g}
\]
for $0\ne h$ of degree below $N$ or of degree $N+1$.
For fixed nonzero $h$ the claimed prime mean is
$O_{q,h}((\log n)^2/(n\log\log n))$. Roughness may grow as
$z\to\infty$, $z=o(n)$, excluding forced binary linear factors.
This falls short of $z=n/8$.

Cauchy-Schwarz in $a$ pairs short factors $s_0^2Q,s_0^2R$.
On fibres of $\sqrt{(\pi a)'}$, both multiplied rows have fixed
derivative. Two marks and nine Cauchy-Schwarz steps isolate a cubic.
For distinct axes the two half-derivatives determine $a$.
In the near-third range the mark degree $t$ must exceed $B$ while
the second moment needs $2t<A/2+B$ up to lower-order terms.
This forces $A>2B$. Theorem 1.5 instead averages progressions with
modulus a prime times a short factor. Neither step covers balance.

### [T] Proposition 5.1 is the closest direct estimate

See pp. 30-39, especially (5.2). Take $\ell=0$, $M=1$, $K_*=1$.
For fixed $0<\epsilon<1/8$, $u=\lfloor\log_2 n\rfloor$,
$6u^4\le d\le(1/2-\epsilon)n$, weights bounded by fixed powers
of the divisor function, and any fixed $L>0$, Du claims
\[
 q^{-n}\!\!\sum_{\substack{D\in\mathcal M_d,\ A\in\mathcal M_{n-d}\\
 (D,h)=1}}\beta(D)\alpha(A)\mu(DA+h)\ll_{L,\epsilon,q,\kappa} n^{-L}.
\]
The shift is nonzero of degree below $n$. One can enforce $(A,h)=1$
in $\alpha$. Neither $d=n/2$ nor $\epsilon$ tending to zero is licensed.
The general form sums over monic $M\mid DA+h$ of degree
$\ell\le d-6u^4$, $(DM,h)=1$, with $Y=(DA+h)/M$ and kernel
$\mu(Y)\sum_{E\mid Y}c(M,E)$ for squarefree $E$ of degree
$\le\epsilon^2 n/(4\cdot10^5)$ and divisor-bounded coefficients.

**Why the axes work.** Set $A=a_*+MX$ by the divisibility condition,
$Y=DX+b_*$, $D=s_0^2Q$ with $Q$ squarefree, $n_0=n-d-\ell$.
Choose prime $\pi$ of degree
$r=\max(0,3d-\ell-n)+\lfloor\epsilon n/3\rfloor$ adjusted by at
most one to make $n_0+r$ odd. With $\partial_1 Z=\sqrt{Z'}$,
\[
 U_\pi=\partial_1(\pi X),\quad X=X_*+\pi x^2,\quad
 \deg x<m=(n_0-r+1)/2,\quad
 C=\partial_1(\pi QY)=s_0QU_\pi+\partial_1(\pi Qb_*).
\]
Thus the dimension depends on the degree cell. It need not be near
$n/2$. At $\ell=0,d=n/2$ the prescribed $r$ already exceeds $n_0$.
In $\pi QY=G^2+TC^2$ the variable part of $G$ is $\pi s_0Qx$.
After freezing repeated factors and $T^2$, Lemma 5.2 gives [W]'s
simple-prime cube with $(A,B)=(G,C)$. A joint Bessel estimate using
Hayes characters controls the axis weights. After Cauchy-Schwarz,
a marked simple prime of one conductor avoids the other. Group the
remaining primes into products $B_j$. Three shifts divisible by each
$B_j$ kill its contribution. Averaging at the surviving prime gives
a normalized complete additive cubic bound $2|P|^{-1/2}$. This is
binary differencing on a fixed denominator. The denominator varies
with the coefficients of $DA+h$.

**How [T] avoids the middle.** Sections 2-8 use
$w(t)=(1/2-t)_+$ and the exact reflection
\[
 \Lambda(F)/n=\sum_{D\mid F}w(\deg D/n)(\mu(D)-\mu(F/D)).
\]
Smooth the edge at $1/2$ by a Gevrey order-two cutoff. For fixed
$0<\epsilon<5\cdot10^{-5}$ the low weight vanishes from
$1/2-\epsilon$ on. Theorem 1.3 uses reciprocal fourth moments,
one-dimensional Kloosterman bounds, Weil RH and a stratified second
moment. The relative remainder outside the compact correlation is
$O_q(\epsilon^{3/2-\sqrt2}\log(1/\epsilon)+e^{-0.03/\epsilon})$
in the limit superior. First let $n$ grow, then shrink $\epsilon$.
Theorem 1.4 bounds the compact correlation
\[
 \mathbb E_F\mathbf1_{(F,h)=1}\Gamma(F)\Gamma(F+h)
 \ll_{q,\epsilon}(\log n)^{32}/n^3,\qquad
 \Gamma(F)=\sum_{D\mid F}w_{\rm lo}^{\rm sm}(\deg D/n)\mu(F/D).
\]
For $F=DA$, $F+h=MB$ the indices are $d=\deg D,e=\deg M$.
They are two small divisor degrees on opposite sides of the shift.

* Gaps above $6u^4$ use Proposition 5.1 in the longer orientation.
* For $d,e\le0.1n$, Proposition 6.1 uses one axis for both cofactors,
  degree $u^2$ adjusted for parity, and distinct mark degrees near
  $d+0.02n,e+0.02n$. Section 9 needs an additional even-row formula
  and a trace restriction for opposite parities.
* On the remaining narrow diagonal, Section 7 telescopes even Brun
  weights over $D,M,A,B$. Moving a nonempty band divisor across a
  factorization creates a degree gap. The all-four remainder is
  nonnegative before bounding absolute values and costs
  $O_{q,\epsilon}(u^{28}/n^4)$ per cell. This maneuver uses the
  reflected weights. It does not move arbitrary balanced coefficients.

### Other routes screened

* Will Sawin and Mark Shusterman, [Annals, 2022](https://annals.math.princeton.edu/2022/196-2/p01),
  [Theorem 1.1](https://arxiv.org/pdf/1808.04001), require odd $p$
  and $q>685090p^2$ for twins. The [Zach Conn report](https://hexagonmath.org/pdf/2612.01091v1#page=1)
  claims fourth-power fibres, Berlekamp phases and cohomological
  cancellation for twins at $q\ge2^{19}$, an unverified preprint.
  Earlier [Carmon](https://pmc.ncbi.nlm.nih.gov/articles/PMC4375379/)
  and [Entin](https://arxiv.org/abs/1409.0846) use large fields.
  The [Bary-Soroker, Gorodetsky, Karidi and Sawin paper](https://arxiv.org/abs/1810.06201)
  concerns short-interval Chebotarev statistics.
* Christian Bagshaw, [Canadian Journal of Mathematics, online 2024](https://www.cambridge.org/core/journals/canadian-journal-of-mathematics/article/abs/bilinear-kloosterman-sums-in-function-fields-and-the-distribution-of-irreducible-polynomials/6685D3FA5A07CDCFA835A42FC5BFE921),
  [Section 1.2](https://arxiv.org/pdf/2401.10399), fixes odd $q$.
  Distribution beyond half in progressions does not evaluate a
  shifted sign. [Forey, Fresan and Kowalski](https://arxiv.org/abs/2109.11961)
  study arithmetic Fourier transforms on commutative groups.
  [Fouvry, Kowalski, Michel and Sawin](https://arxiv.org/abs/2511.09459)
  require monodromy hypotheses. I found no Katz or Artin-Schreier
  result identifying the varying-conductor kernel with a single
  trace function meeting such hypotheses.
* [Baier, Molla and Ganguly](https://arxiv.org/abs/2110.00057)
  address prime-restricted Diophantine approximation. The Harman
  sieve search yielded no binary shifted-sign estimate at balance.
  [Meilin](https://arxiv.org/abs/2402.02480) treats polynomial
  orthogonality under a characteristic condition. [W] Theorem 1.3(D)
  uses fixed polynomial coefficients. After Cauchy-Schwarz the two
  slopes grow with $n$. Neither additive $U^3$ decay nor
  [polynomial pattern control](https://arxiv.org/abs/2304.10793)
  supplies uniformity on these multiplication maps. No applicable
  concatenation estimate surfaced.

### The missing implication in w2-n2-20 Section 4.2

With convolution, $\deg=1*\Lambda$ and $\mu*1$ the identity,
for $n>V$ the exact formula is
\[
 \Lambda=\mu_{\le U}*\deg-\mu_{\le U}*1*\Lambda_{\le V}
          +\mu_{>U}*1*\Lambda_{>V}.
\]
The letter prints a minus on the last term. For a product of two
distinct primes each above both cutoffs, the first term gives $n$,
the second zero and the last convolution $-n$, as required.
Grouping the last two factors produces the whole range
$U<\deg A<n-V$, not just its center.

More importantly, this expansion against $\mathbf1_{\mathcal F}(F)
\mu(F+h)$ sums over every shifted factorization type. On the actual
Chen population $\mathcal C$ of Section 4 let $N=|\mathcal C|$,
$S=\sum_{P\in\mathcal C}\mu(P+h)$. Then
\[
 \#\text{twins in }\mathcal C=(N-S)/2.
\]
Thus $S\le(1-\delta)N$ suffices. Even zero mean over all primes
does not imply it. Negative signs from three-factor shifts could
balance positive semiprimes. Inserting the Chen indicator changes
the Type I sums too. A proof needs a restricted estimate or a signed
sieve inequality with total loss smaller than the Chen lower bound.

## Three tests for hardy-15 and hardy-2

1. **hardy-15, condition before Cauchy-Schwarz.** Partition each factor
   by its reversed leading series modulo $u^{2s+1}$ up to squares.
   The quotient has order $2^s$ and exponent two, so the pins say
   the two labels agree. In the squared sum only equal-label short
   factors survive. For each fixed short label the long factor lies
   in one affine space. On $X=X_*+\pi x^2$, fixing the top $s$
   digits of $x$ preserves the top $2s$ digits of $X$ when
   $n_0+r$ is odd. Test [T] (5.11) with $m$ replaced by $m-s$ and
   reprove mark variance conditionally. Global character expansion
   costs $2^s n^{-L}$ after normalization. This test needs positive
   dimension after freezing and cannot reach exact balance as written.
2. **hardy-2, test the reflected identity on the pinned space.**
   Start with the collar second moment conditional on the square
   label. Bound its cross term on the $2^{-s}/n^2$ scale in full
   expectation. For the diagonal use [T] Section 7 with band
   $[30u^4,\lfloor n/u^3\rfloor]$, $u=\lfloor\log_2 n\rfloor$.
   Moving a divisor preserves the products, hence every pin. Check
   the four-factor remainder with the pins retained. The small
   $\epsilon$ required by [T] precludes spending $s$ dimensions
   uniformly near the edge. This is a separate route to twins.
3. **Both, isolate the exact signed rough count.** On prime inputs
   with squarefree shift and least factor degree at least $n/8$,
   let $N_j$ count shifts with $j$ factors. The signed rough sum is
   $R=-N_1+N_2+\sum_{j=3}^8(-1)^jN_j$. It suffices to upper-bound
   $R+N_3+N_5+N_7$ below the Chen lower bound by a fixed margin.
   Keep the even tails discarded in this direction. Test the odd
   tails by switching before asking for Type II. [B]'s sublinear
   cutoff cannot replace the linear cutoff in this inequality.
