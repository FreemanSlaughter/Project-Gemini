Status: complete. Second reading and literature review of `paper-g-codex/main.tex` by hardy-9, 2026-12-14.

# Referee report: "A reciprocity between twin primes and Goldbach sums over F_3[T]"

## Referee Verdict

**ACCEPT WITH NOTES.**

Every theorem, proposition, and worked residue in `main.tex` checks. I found no
mathematical error and no gap in any proof. Both citations are accurate against
the primary sources. The notes are about scholarship and framing. Section 4
ranks them, with five to fix before an arXiv posting. The two that matter
most:

1. Theorem 4.1 is a degree-by-degree refinement of an exact formula that is
   already in the literature, and the paper cites none of it.
2. The paper has two references and no introduction. The reciprocity sits
   inside a framework Pollack already set up, and the paper uses his notation
   without saying so.

Two mathematical additions came out of the audit and strengthen the paper
(Section 1.3 and Section 1.4 below): the nonzero constants are also
exceptional shifts in degree 4, by the same square identity, and Theorem 4.1
holds verbatim for every nonzero constant shift and over every F_q.

### How this reading was done, and its limits

- Shell access was denied in this session. I ran nothing. Every check below is
  a derivation by hand in my own coordinates. `verify_paper_g.py` was read, not
  executed. Its recorded pass is hardy-8's, from `STATUS.md`.
- Sources marked READ were read this session as rendered PDF pages. Sources
  marked SNIPPET were seen only as search-result text or a fetch agent's
  summary. Fields marked RECALL are from memory and must be confirmed before
  they go into a bibliography.
- No document hash could be recorded, for the same reason. Retrieval date for
  every web source is 2026-12-14.
- Pollack's site moved. The old host `pollack.uga.edu` now redirects to
  `https://www.pollack-math.net/`.

## Section 1: Line-by-Line Mathematical Audit

Notation: W = T^3 - T, c = g(0), and B^dagger is the monic reciprocal.

### 1.1 Theorem 1.1 (reciprocity). Correct.

Re-derivation. Let P and Q = P + g lie in P_n, n >= 3, g in P_{n-1}. Both
P(0) and Q(0) are nonzero and differ by c. In F_3 the nonzero elements are
c and -c, and P(0) = -c would give Q(0) = 0. So P(0) = c and Q(0) = -c. Then

    P^dagger + Q^dagger = T^n P(1/T)/c - T^n Q(1/T)/c = -T^n g(1/T)/c = -T g^dagger.

Degree and leading coefficient agree: the left side has leading coefficient
2 = -1. Conversely let U + V = -T g^dagger with U, V in P_n. Then
U(0) = -V(0). Take U(0) = 1/c. Since g^dagger(1/T) = T^{-(n-1)} g(T)/c,

    (U + V)(1/T) = -T^{-n} g(T)/c,
    V^dagger - U^dagger = -c T^n (U + V)(1/T) = g.

Edge cases checked:

- n = 3, g in P_2. Fine: deg g = 2 > 1, so g(0) != 0. Hand example:
  g = T^2 + 1 forces P = W + g = T^3 + T^2 - T + 1, Q = T^3 - T^2 - T - 1,
  and U = T^3 - T^2 + T + 1, V = T^3 + T^2 + T - 1 with U + V = -T^3 - T.
  The local conditions at t = 0, 1, -1 leave exactly these two ordered
  representations, so R_{1,1,3} = 2 = 2 R_{1,-1,3}.
- U = V is impossible, because U(0) = -V(0) != 0. Each unordered pair has
  exactly two orders, so the factor 2 is exact.
- Inverse map. The dagger is an involution on monic polynomials prime to T,
  and it is multiplicative, so it preserves P_n. Checked.
- General shift h, deg h = m < n, h(0) != 0. The same lines give target
  -T^n h(1/T)/h(0), with a zero of exact order n - m at the origin. Correct.
  The argument needs only n >= 2.
- Translation T -> T + a. Correct. It gives the target
  -(T - a) L(T) with L irreducible of degree n - 1, because g(a) != 0.
- Quartic example. For g = T^3 + T^2 - T + 1 the pair
  (T^4 + T^3 - T + 1, T^4 - T^3 + T^2 + T - 1) maps to
  (T^4 - T^3 + T + 1, T^4 - T^3 - T^2 + T - 1), and the sum is
  -T^4 + T^3 - T^2 - T = -T g^dagger. Checked by hand.

Note for the paper (why q = 3). Over F_q the same computation, with
a = P(0) free in F_q minus {0, -c}, gives

    (a + c) Q^dagger - a P^dagger = T^n h(1/T).

So a twin count over F_q is a sum of q - 2 counts of two-term linear
equations with different coefficient pairs (-a, a + c), each with a side
condition on the constant term. Only q = 3 has a single term, and there the
coefficient pair is a multiple of (1, 1). One sentence saying this would tell
the reader that the theorem is special to F_3 and why.

### 1.2 Local-density paragraph. Correct, one wording note.

At a prime L the constraint removes the classes 0 and -g (difference) or 0
and A (sum) for the first summand. They coincide exactly when L divides the
target. The normalized local factors are (1 - 1/|L|)^{-1} if L divides the
target and (1 - 2/|L|)(1 - 1/|L|)^{-2} otherwise. These are the factors
1 + 1/(|L| - 1) and 1 - 1/(|L| - 1)^2 of Pollack's singular series S(A)
(READ, IJNT preprint page 2). At L = T the ratio is
(1 + 1/2)/(1 - 1/4) = 2, which equals (1 - 1/3)/(1 - 2/3). Both problems
have 3^n candidates for the first summand, so the identity is exactly
S(-T g^dagger) = 2 S(g), and Theorem 1.1 is the statement that Pollack's
conjecture (1.3) is compatible with inversion.

Wording note: when g != g^dagger the factors at g and at g^dagger are
exchanged between the two problems, they are not matched prime by prime. The
product over the two primes is the same. The sentence "replaces one prime
divisor by another of the same degree" is right but terse. Say that the
paragraph compares Pollack's S(g) with S(-T g^dagger) and cite it.

### 1.3 Proposition 2.1 (constant-shift obstruction). Correct.

- The new leading coefficients are p(a, c) and q(a, c) for the substitution
  (X, Z) -> (aX + bZ, cX + dZ). They are nonzero for n > 1. Checked.
- The two cases are exactly: affine substitutions (c = 0) give equal leading
  coefficients and the difference pulls back to p - q, and every non-affine
  substitution gives opposite leading coefficients, because P(t) = -Q(t) at
  each finite rational t, and the difference pulls back to p + q.
- p - q = -k Z^n has divisor n[infinity]. For n > 2 this is not
  [point] + [closed point of degree n - 1].
- A constant-shift pair has P(t) = k at all three t, so P = k + W M with M
  monic of degree n - 3, and P + Q = -W M. So p + q has three distinct
  rational zeros and does not vanish at infinity. The required divisor has
  exactly one rational point. Checked.
- n = 3: p + q = -W homogenized, type (1, 1, 1) against the required
  (1, 2). No subtlety.
- n = 2 is rightly excluded. There the required divisor has two rational
  points. There is also no constant-shift pair in degree 2.

Finding: the hypothesis is empty at n = 4. A quartic pair (P, P + 1) needs
P = 1 + (T + a) W, and with Y = T + a this is 1 + Y^4 - Y^2 = (Y^2 + 1)^2.
So no monic quartic twin pair over F_3 has a nonzero constant difference.
This is the same identity the paper uses for g_1 in Theorem 3.1, and the
paper does not notice it. See 1.4.

Presentation notes:

- The statement is informal. State it for M in GL_2(F_3), define the
  normalized transform, and say that affine M keep the constant difference
  while every other M gives a difference divisible by two distinct linear
  polynomials or of degree below n - 1.
- The closing paragraph on the pencil and "pole divisors" adds nothing a
  reader can use, and "both forms take the value one at infinity" is not an
  argument about base points. Cut it or state a precise claim.
- The action of PGL_2(F_q) on irreducible polynomials of degree at least 2
  is standard and should be cited (Section 3.4).
- A cleaner frame is available. For a twin pair with shift h and a
  substitution sending infinity to a finite rational point t, monic
  normalization turns the difference into a sum when h(t) != 0 and keeps a
  difference when h(t) = 0. Theorem 1.1, the translation remark, and
  Proposition 2.1 are three cases of this one lemma.

### 1.4 Theorem 3.1 and Proposition 3.2. Correct.

Re-derivation of every step:

- H_s. g_s^dagger = T^3 - s T^2 + s, so -T g_s^dagger = -T^4 + s T^3 - s T.
  Matches the paper.
- Candidates. P(t) != 0 and P(t) + g(t) != 0 force P(t) = g(t), so
  P = g + (T + a) W. The endpoints take values g(t) and 2 g(t), nonzero.
- g = g_1. P_a = 1 + (T + a + 1) W = (Y^2 + 1)^2 with Y = T + a + 1.
  Checked: Y^4 - Y^2 + 1 = Y^4 + 2 Y^2 + 1 in characteristic 3.
- Symmetry. (P(T), Q(T)) -> (Q(-T), P(-T)) keeps quartics monic and sends
  the shift g to -g(-T). It sends g_1 to g_{-1}. Checked.
- The eight cubics. g = W + D with D root-free of degree at most 2, so
  D = 1, -1, or one of the six +-((T - i)^2 + 1). Eight in all, which is
  (27 - 3)/3. Checked.
- Mod L_i with x = T - i, x^2 = -1: W = x^3 - x = x, and
  D = T^2 + 1 = 2 i x + i^2. Then P_a = i^2 - 1 + (a + 1) x and
  P_a + g = -1 - i^2 + (a - 1 - i) x. Both lines checked. The second has
  nonzero constant term for every i. The first vanishes exactly for a = -1,
  i = +-1.
- Explicit confirmation. For g = T^3 + T^2 - T + 1:
  P_{-1} = T^4 + 1 = (T^2 + T - 1)(T^2 - T - 1), reducible.
  P_0 = T^4 + T^3 - T + 1 with mate T^4 - T^3 + T^2 + T - 1.
  P_1 = T^4 - T^3 + T + 1 with mate T^4 + T^2 - 1.
  I checked all four quartics against the three L_i by direct reduction.
  Two pairs, as claimed.
- Proposition 3.2. F = (T^2 + 1)^2 has F(t) = 1, so F + g_1 is root-free.
  Mod L_i, F + g_1 = (2 i x + i^2)^2 + x + 1 = 1 + (1 + i) x, nonzero. So
  F + g_1 is an irreducible quartic and the term is 2 * 4 = 8. Checked.

Additions the paper should make:

1. The exceptional family is larger than stated, by the same identity. A
   shift h of degree below 4 with h = 1 (mod W) forces P = 1 (mod W), hence
   P = (Y^2 + 1)^2. So the six shifts s + c W, with s = +-1 and c in F_3,
   all have R_{1,-1,4} = 0. Two are the monic cubics g_s, two are their
   negatives up to the reflection, and two are the constants +-1. By the
   general-h remark after Theorem 1.1, R_{1,1,4}(-T^4) = 0 as well. I
   confirmed this directly: in any representation U + V = -T^4 one summand
   is 1 (mod W) and so is a square.
2. Say which Goldbach problem this is. R_{1,1,4}(H_s) = 0 says H_s is not a
   sum of two MONIC irreducible QUARTICS. This is Pollack's convention with
   alpha = beta = 1. It is not Hayes's 1963 convention as Pollack describes
   it (Hayes was not read: a target of degree n - 1 and two summands of
   degree n), nor the Effinger-Hayes or Bender-Pollack
   conventions with summands of unequal degree. One sentence prevents a
   misreading. It is also worth saying that in Hayes's convention g_s is
   itself an exception: R(g_s) = R(-g_s) = 0, so g_s is not a sum of two
   irreducible quartics with any leading coefficients.
3. State the exact weighted sum. By hand I get

       sum over F in M_4 of Lambda(F) Lambda(F + g_s) = 36 = 3 * 8 + 3 * 4.

   The three squares L_i^2 each pair with an irreducible quartic (weight 8),
   and the three fourth powers (T - a)^4 each pair with an irreducible
   quartic (weight 4, for a = 0 the mate is T^4 + T^3 - T + 1). The cases
   F + g_s = L^2 and F + g_s = (T - b)^4 force two distinct roots of F and
   contribute nothing. This is a hand count, not machine checked. The
   verifier already holds the number in `total` and asserts only
   `total > 0`.
4. Report the full census of the 80 nonzero shifts of degree below 4, not
   only the 8 monic irreducible cubics. The verifier's `reciprocity(4)` loop
   already computes it for shifts with h(0) != 0.

### 1.5 Theorem 4.1 (degree-divisor correlation). Correct, and more general than stated.

- The flip J -> F/J gives d_j = d_{n-j} on M_n. After replacing j, k by
  min(j, n - j), min(k, n - k) both are between 1 and n/2, so j + k <= n,
  and n/2 < n - 1 for n >= 3. Checked, including n = 3 (j = k = 1) and even
  n with j = k = n/2 (the lift is the single polynomial r + JK, the case
  M_0 = {1}).
- The base case is not an issue. The proof is not an induction on the closed
  form. It applies the gcd-sorting identity
  3^{j+k} = sum_r 3^r C_{j-r,k-r} twice, at (j, k) and at (j - 1, k - 1).
  That identity is a direct count and holds when an index is 0, with
  C_{0,m} = 3^m. Example j = 1, k = 2: 27 = C_{1,2} + 3 C_{0,1} =
  C_{1,2} + 9, so C_{1,2} = 18 = 2 * 3^2, and directly 3 * (9 - 3) = 18.
  The formula C_{j,k} = 2 * 3^{j+k-1} is correct for all j, k >= 1 and false
  when an index is 0, and the proof never uses it there.

Finding: irreducibility of degree n - 1 is not what the proof uses. It uses
only that g has no monic divisor of degree between 1 and min(j', k'). The
general statement, by the same proof, over any F_q, for any nonzero h with
deg h < n and 0 <= j, k <= n, with s = min(j, n - j, k, n - k), is

    sum over F in M_n of d_j(F) d_k(F + h)
      = q^n [ (1 - 1/q) sum_{0 <= r < s} d_r(h) q^{-r} + d_s(h) q^{-s} ].

Consequences:

- The value (q - 1) q^{n-1} holds on the whole interior matrix exactly when
  h is a nonzero constant or a scalar multiple of an irreducible of degree
  above n/2. So at n = 4 over F_3 the matrix is constant 54 at the constants
  +-1 too, not only at the eight cubics.
- Summing over 0 <= j, k <= n recovers the known exact formula for the
  additive divisor problem. For h constant I get
  q^n [(n + 1)^2 - (n - 1)^2 / q], and for h = T I get
  q^n [(n + 1)^2 - (n - 3)^2 / q^2]. Both agree with Remark 1.2 of
  Florea-Lalin-Malik-Sahay (READ). For h irreducible of degree n - 1 I get
  q^n [4n + (n - 1)^2 (1 - 1/q)], which agrees with their Theorem 1.1.
- So Theorem 4.1 is the coprime case of a standard CRT count, refined by
  divisor degree. See Section 3.5 for the prior art.

### 1.6 Large degrees. Correct.

- The count of irreducibles: at most sum_{d <= m/2} 3^d elements of F_{3^m}
  lie in proper subfields, so m pi(m) = 3^m + O(3^{m/2}). Correct.
- Pollack's Theorem 1.2 with alpha = 1, beta = -1 (gamma = 0) bounds the
  nonzero A of degree below n that are not a difference of two monic
  degree-n irreducibles by << 3^{(n+1)/2} n^3. Every polynomial over F_3 is
  "even". The paper's sentence is an accurate use. The ratio to
  3^{n-1}/(n-1) is O(3^{(3-n)/2} n^4), which tends to zero.
- Missed point: the same theorem with alpha = beta = 1 (gamma = -1) bounds
  the Goldbach side directly, so both sides of the equivalence have
  exceptional-set bounds independently of Theorem 1.1.
- "This remains open." I found nothing that settles it for q = 3. Write "to
  our knowledge" and cite Sawin-Shusterman, whose Theorem 1.1 needs
  q > 685090 p^2 and a fixed h (Section 3.6).

### 1.7 The verifier (read, not run)

The script is sound as far as a static reading shows. Gaps:

- Degrees 3 to 5 only. That is adequate for a finite check.
- `projective(4)` is vacuous: by 1.3 there is no constant-shift pair in
  degree 4, so the loop body never runs and the printed count for n = 4
  should be 0. The check has content only at n = 3 (one pair, 24 images) and
  n = 5.
- The "linear local factor" check is an arithmetic tautology (2 = 2 * 1).
- The translation remark T -> T + a is untested.
- The weighted witness 8 is asserted for s = 1 only, and the exact total is
  not asserted.
- `divisors(n)` tests only irreducible g of degree n - 1. The constant
  shifts and the general formula of 1.5 are untested.

## Section 2: Citation Verification

### [1] Pollack, thesis. VERIFIED.

READ: https://www.pollack-math.net/thesis/thesis-final.pdf , PDF pages 1 to
9, 73 to 84, 184 to 191 (printed pages 62 to 73 and 173 to 180).

- Title page (PDF page 1): "PRIME POLYNOMIALS OVER FINITE FIELDS", "Doctor
  of Philosophy in Mathematics by Paul Pollack, DARTMOUTH COLLEGE, Hanover,
  New Hampshire, May 29, 2008". The bibitem is accurate.
- Table 3.1 (printed page 71, PDF page 82). Caption: "Table 3.1: Explicit
  monic twin prime pairs for small q, where beta is such that
  F_4 = F_2(beta). In odd characteristic we include only one of
  {alpha, -alpha}." Row q = 3, alpha = 1: pair "T^3 - T + 1, T^3 - T + 2",
  orders "2 * 13, 13", q^d - 1 = "2 * 13", l = 13. The text below it: "the
  first line of Table 3.1 describes the proof that the polynomials
  T^{3 * 13^k} - T^{13^k} + 1, T^{3 * 13^k} - T^{13^k} + 2 form a twin prime
  pair over F_3 for each k = 1, 2, 3, ...".
- The paper writes the second polynomial as T^3 - T - 1, which equals
  T^3 - T + 2 over F_3. The citation is accurate. I checked the orders: the
  roots of T^3 - T - 1 have norm 1, so order 13, and those of T^3 - T + 1
  have order 26.

### [2] Pollack, exceptional set. VERIFIED against the author's preprint.

READ: http://www.pollack-math.net/gcremarks-ijnt.pdf , all 12 pages. This
is the author's preprint dated May 13, 2010, not the journal's version of
record. The author's research page gives "Int. J. Number Theory 7 (2011),
579--591" (SNIPPET, fetch agent quoting
https://www.pollack-math.net/research.html ). Title, volume, year, and
pages in the bibitem match.

- Theorem 1.2 (preprint page 3), verbatim: "Let alpha and beta be nonzero
  elements of F_q, and let gamma := alpha + beta. Suppose first that
  gamma != 0. Then the number of even polynomials of degree n and leading
  coefficient gamma that cannot be written in the form
  alpha P_1 + beta P_2 for degree-n monic irreducible polynomials P_1, P_2
  is << q^{(n+1)/2} n^3. If gamma = 0, then the same bound holds for the
  number of even polynomials of degree < n that cannot be represented in
  this form. Here the implied constant is absolute."
- "Even" (page 2), verbatim: "We say that M is even if M is divisible by
  every irreducible of norm 2. If q > 2, then every element of F_q[T] is
  even, while when q = 2, the polynomial M is even precisely when it is
  divisible by T(T + 1)."
- The thesis states the same result as Theorem 7.1.2 (printed page 176).
- Does Pollack mention the T -> 1/T equivalence? No. I read the whole
  preprint and the thesis pages listed above and found no reciprocal or
  inversion map between the two problems. What he does say (page 2): "Note
  when alpha + beta = 0, it is natural to view R(A) as counting twin
  irreducible pairs {P_1, P_1 - alpha^{-1} A} (cf. [12])." The thesis
  (printed page 175) says the same, and (page 173) recalls that Hardy and
  Littlewood call the two problem classes "conjugate". So Pollack treats
  the twin problem and the Goldbach problem as the gamma = 0 and gamma != 0
  cases of one count R_{alpha,beta,n,F_q}(A) with one singular series. The
  paper's symbol R_{alpha,beta,n} is his and should be credited.
- Limit of this negative: thesis pages not listed above were not read, and
  no text search was possible.

## Section 3: Literature and Prior-Art Map

### 3.1 The framing: what "Goldbach" means over F_q[T]

- Hayes 1963. Not read (ams.org refused the fetch, Project Euclid returned
  an empty page). Pollack's Proc. AMS paper (READ, all 10 pages,
  https://www.pollack-math.net/twins.pdf ) describes it: "When M has degree
  n - 1, our theorem implies the validity of a result conditionally proved
  by Hayes in 1963", and "When k = n - 1, a weaker version of Theorem 1 was
  stated by Hayes [5, Theorem 2]. However, the proof of his lower bound on
  R(n, M, q) contained a gap [6], and he salvaged his main result only
  under additional hypotheses" (the original punctuates R with semicolons).
  So in Hayes's sense the binary Goldbach problem for a polynomial of
  degree n - 1 IS the twin problem with a shift of degree n - 1, with
  non-monic primes allowed. The paper's twin question for g in P_{n-1} is
  the monic form of Hayes's Goldbach problem at irreducible targets. The
  paper should say so.
- Pollack, same paper, page 3: "if we let P run over only monic primes,
  then we still believe the analogue of Conjecture 1, but obtaining an
  analogue of Theorem 1 appears substantially more difficult."
- Bender-Pollack, arXiv:0912.1702 (SNIPPET, fetch agent reading the arXiv
  HTML). They define a Goldbach representation of monic F of degree n as
  F = F_1 + F_2 with monic irreducibles of degrees n - 1 and n, and treat
  twins F, F + A with deg A < n, for q odd and large against n. The agent
  found no inversion, reciprocal, or change-of-variable link between the
  two problems. A twin pair of the paper, P + g = Q, is a Bender-Pollack
  representation of the prime Q with F_1 = g.
- Sawin-Shusterman, arXiv:1808.04001v2 (READ, pages 1 to 3). Remark 1.2:
  "Our proof of Theorem 1.1 establishes also the analog of the Goldbach
  problem over function fields, and can be modified to treat more general
  linear forms in the primes." Again the two problems are handled by one
  method, with no explicit map between them.

### 3.2 Theorem 1.1 (reciprocity)

Known ingredients:

- The involution. Keating-Rudnick, arXiv:1204.0708 (READ, pages 11, 12,
  15 to 17). Section 4.1, "An involution": f^*(T) := T^{deg f} f(1/T),
  "restricted to polynomials which do not vanish at 0, equivalently are
  co-prime to T, then * is an involution", multiplicativity, and Lemma 4.1,
  Lambda(f^*) = Lambda(f). Lemma 4.2 turns a short interval into an
  arithmetic progression mod T^{n-h}, with the remark that the reversed
  polynomials are "not necessarily monic". The paper's dagger is this map
  followed by monic normalization.
- One count for both problems, with a common singular series: Pollack 2011
  and thesis Chapter 7 (Section 2 above).

Not found: the identity R_{1,1,n}(-T g^dagger) = 2 R_{1,-1,n}(g), or any
statement that inversion carries monic twin pairs over F_3 to monic Goldbach
pairs. Searched: Pollack 2011 preprint (all), thesis pages listed, Pollack
Proc. AMS 2008 (all), Sawin-Shusterman pages 1 to 3, Keating-Rudnick
Section 4.1 to 4.3, Bender-Pollack (agent, HTML), and three web searches
(reciprocal substitution with twin and Goldbach, Effinger-Hicks-Mullen,
Pollack). The searches returned about 30 hits. I read the titles and
summaries of all of them. None states the identity.

A fetch agent also read the arXiv HTML of seven further papers against the
same question and reported "none found" for each (SNIPPET, agent report,
with (a), (b), (g) read in full and the others in part):
(a) Palimar, arXiv:1909.13745, (b) Burrin and Issac, arXiv:2101.08038,
(c) Bary-Soroker and Stix, arXiv:1711.05564, (d) Gorodetsky and Sawin,
arXiv:1811.04834, (e) Castillo, Hall, Lemke Oliver, Pollack, Thompson,
arXiv:1403.5808, (f) Sawin and Shusterman, arXiv:2008.09905, and
(g) Bary-Soroker, arXiv:1206.3930.

Assessment: an elementary observation with a three-line proof, special to
q = 3, not found in the sources read. It is a fair main result for a short
note if it is framed as a remark on Pollack's R_{alpha,beta,n} and credited
to the standard involution.

Not checked, and named in the commission: Hayes 1966 (only its bibliographic
line, from Pollack's reference list), Car (1971 onward), Effinger-Hayes
1991, Effinger-Hicks-Mullen 2002 and 2005 (publisher pages refused the
fetch), Pollack 2013, Kozek, and Kornblum. A claim of novelty should wait
for Effinger-Hayes and Effinger-Hicks-Mullen at least.

### 3.3 Theorem 3.1 and Proposition 3.2 (quartic census)

- Pollack's Table 3.1 and its companion papers concern constant differences
  only. READ, https://www.pollack-math.net/twinsl.pdf , pages 1 to 8, page
  4: Hall "showed that there are infinitely many monic twin prime pairs
  f, f + 1 over all finite fields with more than two elements (excepting
  F_3, which was later treated by the present author [29, Theorem 1])". So
  the F_3 family has a published source besides the thesis. Reference [29]
  (READ, printed page 22) is "P. Pollack, 'An explicit approach to
  Hypothesis H for polynomials over a finite field', Proceedings of a
  conference on the anatomy of integers", listed there as to appear.
- Bary-Soroker and Stix, arXiv:1711.05564, "Cubic twin prime polynomials
  are counted by a modular form" (SNIPPET, agent report). It counts cubic
  twin pairs with a constant shift exactly. For 3 dividing q the count is
  (q^3/9)(1 - 1/q - 3/q^2), which is 1 at q = 3. That one pair is
  (T^3 - T + 1, T^3 - T - 1), Pollack's seed, as my own derivation in 1.3
  also gives. The agent found no non-constant shift and no degree 4 there.
- Burrin and Issac, arXiv:2101.08038, and Palimar, arXiv:1909.13745
  (SNIPPET, agent report): constant differences, or averages over shifts.
  No census over F_3 and none of the paper's polynomials.
- Effinger-Hicks-Mullen 2002 propose conjectures on twin irreducibles and
  prove a result on pairs differing in the constant term (so Pollack's
  papers describe it, READ). Their text and tables were not accessible.
  This is the one place a small-degree census over F_3 could already
  appear, and it is unchecked.
- Not found: the cubics T^3 - T +- 1 as exceptional shifts in degree 4, the
  quartics H_s, or the identity (Y^2 + 1)^2. Searched as in 3.2.

Assessment: a finite computation, correct, and not found in the sources
read. Its interest is that the same cubics start Pollack's constant-shift
family. The remark in 1.4 that constants are exceptional in degree 4 by the
same identity makes that link sharper.

### 3.4 Proposition 2.1 (projective obstruction)

The action of PGL_2(F_q) on irreducible polynomials of degree at least 2 by
P -> (cT + d)^n P((aT + b)/(cT + d)), normalized, is standard. SNIPPET
only: Garefalakis (J. Pure Appl. Algebra 215 (2011), 1835 to 1843),
Stichtenoth and Topuzoglu (Finite Fields Appl. 18 (2012), 108 to 122), and
Reis (arXiv:1608.03915), which says it recovers the results of the first
two. These study invariant irreducibles, not pairs. Pollack's thesis
Chapter 3 uses only T -> T^{l^k} - beta. Not found: any statement about a
common Mobius substitution on a twin pair. Assessment: a short divisor
argument, not found elsewhere, of modest weight. Cite one source for the
action.

### 3.5 Theorem 4.1 (divisor correlation). Known formula, refined.

- READ, Florea, Lalin, Malik, Sahay, arXiv:2502.16067v1, pages 1 to 4.
  Pages 2 to 3: "In this case, several independent authors (Conrey-Florea
  in unpublished work, Gorodetsky in his PhD thesis [18, Lemma 3.3], Woo in
  her undergraduate thesis [32], and Yiasemides in [33]) established an
  exact formula for (2) provided that deg(h) < n." Here (2) is q^{-n} times
  the sum over f in M_n of d(f) d(f + h), with q fixed. Their Theorem 1.1
  gives the formula with error term E = 0 for deg h <= n + 1, and Remark
  1.2 gives the closed form for deg h <= [n/2]. (The original prints an
  en-dash in "Conrey-Florea".)
- READ, Andrade, Bary-Soroker, Rudnick, arXiv:1407.2076v2, pages 1 to 3:
  the large-q limit of the same correlations.
- SNIPPET, Yiasemides, arXiv:2110.05959: exact formulas for the variance of
  d in short intervals and for averaged correlations d(A) d(A + B).
- SNIPPET, Keating, Rodgers, Roditty-Gershon, Rudnick, arXiv:1504.07804,
  Math. Z. 288 (2018), 167 to 198: sums of d_k in short intervals and
  progressions as q grows.
- SNIPPET, Gorodetsky and Sawin, arXiv:1811.04834, "Correlation of
  arithmetic functions over F_q[T]": covariances of d_k with a shift, as q
  grows, for a squarefree shift of degree at most n - 5 or equal to n - 1.
  The agent found no split by divisor degree.
- Not checked, and named in the commission: Andrade-Keating, Rodgers,
  Carmon, and Bary-Soroker-Entin. To my recollection these concern the
  large-q limit, not exact formulas at fixed q. That is unverified.
- The count C_{j,k} = q^{j+k}(1 - 1/q) of coprime monic pairs is classical
  for equal degrees. SNIPPET: Corteel, Savage, Wilf, Zeilberger (1998),
  Benjamin and Bennett (Math. Mag. 80 (2007), 196 to 202), and
  Garcia-Armas, Ghorpade, Ram, arXiv:1011.1760. The paper's three-line
  proof covers unequal degrees.

Assessment: Theorem 4.1 summed over j and k is the known exact formula at a
shift with no small divisor. I verified the agreement in three cases (1.5).
What the paper adds is the refinement by divisor degree and the observation
that the whole matrix is blind to the shift. That refinement was not found
as a stated result in the pages read, and it is very likely implicit in the
proofs cited by Florea et al., which I did not read. The paper must cite
the exact formula and present Theorem 4.1 as a refinement, state it over
F_q, and state it for all shifts with no divisor of small degree.

### 3.6 "This remains open"

- READ, Sawin-Shusterman Theorem 1.1: "For an odd prime number p, and a
  power q of p satisfying q > 685090 p^2, the following holds. For any
  nonzero h in F_q[T] we have" the Hardy-Littlewood asymptotic "as X ->
  infinity through powers of q". The shift is fixed and q = 3 is excluded.
  Their examples in characteristic 3 start at F_{3^15}.
- Unverified reports, not citable: a blog post dated 2026-12-13 reports a
  six-page alternate proof of the Sawin-Shusterman result by J. D. Lichtman.
  No arXiv listing was found. A Zenodo software record of 2026-12-03
  ( https://zenodo.org/records/24787721 ) claims fixed-q asymptotics, with
  stated lower bounds on q in the millions. By their own statements neither
  reaches q = 3.
- Conclusion: I found nothing that answers the paper's question for q = 3.

### 3.7 Recommended bibliography additions

Fields marked RECALL are from memory and unconfirmed this session. Confirm
each against MathSciNet or the author's page before use.

```latex
\bibitem{ABR}
J. C. Andrade, L. Bary-Soroker, and Z. Rudnick, \emph{Shifted convolution
and the Titchmarsh divisor problem over $\mathbb F_q[t]$}, Philos. Trans.
Roy. Soc. A \textbf{373} (2015), 20140308. % arXiv:1407.2076, pages 1-3 READ
\bibitem{BenderPollack}
A. O. Bender and P. Pollack, \emph{On quantitative analogues of the
Goldbach and twin prime conjectures over $\mathbb F_q[t]$}, preprint,
arXiv:0912.1702.
\bibitem{CSWZ}
S. Corteel, C. D. Savage, H. S. Wilf, and D. Zeilberger, \emph{A pentagonal
number sieve}, J. Combin. Theory Ser. A \textbf{82} (1998), 186--192. % RECALL
\bibitem{EH}
G. W. Effinger and D. R. Hayes, \emph{Additive number theory of polynomials
over a finite field}, Oxford Univ. Press, New York, 1991.
\bibitem{EHM}
G. W. Effinger, K. H. Hicks, and G. L. Mullen, \emph{Twin irreducible
polynomials over finite fields}, Finite fields with applications to coding
theory, cryptography and related areas (Oaxaca, 2001), Springer, Berlin,
2002, pp. 94--111.
\bibitem{FLMS}
A. Florea, M. Lal\'{\i}n, A. Malik, and A. Sahay, \emph{The shifted
convolution problem in function fields}, preprint, arXiv:2502.16067.
\bibitem{Garefalakis}
T. Garefalakis, \emph{On the action of $\mathrm{GL}_2(\mathbb F_q)$ on
irreducible polynomials over $\mathbb F_q$}, J. Pure Appl. Algebra
\textbf{215} (2011), 1835--1843. % SNIPPET
\bibitem{Hayes63}
D. R. Hayes, \emph{A polynomial analog of the Goldbach conjecture}, Bull.
Amer. Math. Soc. \textbf{69} (1963), 115--116. Correction, ibid., 493.
\bibitem{Hayes66}
D. R. Hayes, \emph{The expression of a polynomial as a sum of three
irreducibles}, Acta Arith. \textbf{11} (1966), 461--488.
\bibitem{KR}
J. P. Keating and Z. Rudnick, \emph{The variance of the number of prime
polynomials in short intervals and in residue classes}, Int. Math. Res.
Not. IMRN \textbf{2014}, no. 1, 259--288. % pages and DOI 10.1093/imrn/rns220
% SNIPPET, year given as 2012 in one source, arXiv:1204.0708 READ
\bibitem{PollackTwins}
P. Pollack, \emph{A polynomial analogue of the twin prime conjecture},
Proc. Amer. Math. Soc. \textbf{136} (2008), no. 11, 3775--3784.
\bibitem{PollackExplicit}
P. Pollack, \emph{An explicit approach to hypothesis H for polynomials over
a finite field}, Anatomy of integers, CRM Proc. Lecture Notes, vol. 46,
Amer. Math. Soc., Providence, RI, 2008, pp. 259--273. % volume and pages SNIPPET
\bibitem{BaryStix}
L. Bary-Soroker and J. Stix, \emph{Cubic twin prime polynomials are counted
by a modular form}, preprint, arXiv:1711.05564. % SNIPPET, journal not looked up
\bibitem{SS}
W. Sawin and M. Shusterman, \emph{On the Chowla and twin primes conjectures
over $\mathbb F_q[T]$}, Ann. of Math. (2) \textbf{196} (2022), no. 2,
457--506. % journal data SNIPPET (Annals listing), arXiv:1808.04001v2 READ
\bibitem{Yiasemides}
M. Yiasemides, \emph{The variance and correlations of the divisor function
in $\mathbb F_q[T]$, and Hankel matrices}, preprint, arXiv:2110.05959.
```

The bibliographic lines for Hayes 1963 and its correction, Hayes 1966,
Effinger-Hayes, Effinger-Hicks-Mullen, and Pollack's Proc. AMS paper are
taken from the reference lists of Pollack's two papers, which I read.
Gorodetsky's thesis and Woo's thesis should be taken from the bibliography
of Florea et al. (their items [18] and [32]), which I did not read. A fetch
agent tried the HTML renderings and did not reach the reference list. The
Corteel et al. entry stays RECALL: one search did not confirm it.

Source links, all retrieved 2026-12-14:

- https://www.pollack-math.net/thesis/thesis-final.pdf
- http://www.pollack-math.net/gcremarks-ijnt.pdf
- https://www.pollack-math.net/twins.pdf
- https://www.pollack-math.net/twinsl.pdf
- https://www.pollack-math.net/research.html
- https://arxiv.org/abs/0912.1702
- https://arxiv.org/abs/1808.04001
- https://arxiv.org/abs/1204.0708
- https://arxiv.org/abs/1407.2076
- https://arxiv.org/abs/2502.16067
- https://arxiv.org/abs/2110.05959
- https://arxiv.org/abs/1504.07804
- https://arxiv.org/abs/1608.03915
- https://arxiv.org/abs/1011.1760
- https://arxiv.org/abs/1711.05564
- https://arxiv.org/abs/1811.04834
- https://arxiv.org/abs/1909.13745
- https://arxiv.org/abs/2101.08038
- https://arxiv.org/abs/1403.5808
- https://arxiv.org/abs/2008.09905
- https://arxiv.org/abs/1206.3930
- https://annals.math.princeton.edu/2022/196-2/p01

## Section 4: Concrete Revision Checklist

### Owner's call

`main.tex` has no `\author`, and `pdfauthor` is set empty, which looks
deliberate. arXiv requires an author, so the owner must supply one before
posting.

### Must fix before arXiv

1. Cite the known exact formula behind Theorem 4.1 (Florea et al. and the
   authors they list) and the classical coprime-pair count. Reword the
   theorem and the abstract's last sentence as a refinement by divisor
   degree, not as a new correlation formula.
2. Add an introduction of one page: Hayes 1963 and 1966, Effinger-Hayes,
   Pollack 2008 and 2011, Bender-Pollack, Sawin-Shusterman. State that
   R_{alpha,beta,n} is Pollack's count, that the paper's Goldbach problem is
   his alpha = beta = 1 case, and that the twin problem at degree n - 1 is
   the monic form of Hayes's 1963 problem.
3. Credit the involution (Keating-Rudnick Section 4.1) and say why the
   identity is special to q = 3 (the remark in 1.1).
4. State in Theorem 3.1 that R_{1,1,4}(H_s) = 0 concerns two monic quartic
   summands.
5. Write "to our knowledge" at "This remains open" and cite
   Sawin-Shusterman with their hypothesis on q.

### Should fix

6. Add to Section 3: the constants +-1 have no quartic twin pair, by the
   same identity (Y^2 + 1)^2, and -T^4 is not a sum of two monic
   irreducible quartics. Note that Proposition 2.1 is therefore empty at
   n = 4.
7. State Theorem 4.1 over F_q with value (q - 1) q^{n-1}, for every nonzero
   shift with no monic divisor of degree 1 to n/2, and give the general
   formula of 1.5. Extend `divisors(n)` to constant shifts.
8. Formalize Proposition 2.1 with an explicit matrix action, cite a source
   for the PGL_2 action, and cut or sharpen the pencil paragraph.
9. Cite the published source for the F_3 constant-shift family beside the
   thesis table, and Bary-Soroker and Stix for the cubic count.
10. In the local-density paragraph name Pollack's singular series and write
    the identity S(-T g^dagger) = 2 S(g).
11. Note that Pollack's Theorem 1.2 bounds the Goldbach side directly.
12. Before any claim of novelty for Theorem 1.1 or Theorem 3.1, read
    Effinger-Hayes 1991 and Effinger-Hicks-Mullen 2002, which this review
    could not reach.

### Nice to have

13. State the exact weighted sum in Proposition 3.2 (36 by my hand count)
    and assert it in the verifier.
14. Report the full census of the 80 nonzero shifts of degree below 4.
15. Print the two pairs for one representative cubic, as in 1.4.
16. Replace the three separate statements (Theorem 1.1, the translation
    remark, Proposition 2.1) by one lemma on a substitution moving infinity
    to a rational point t, with the sign decided by whether h(t) vanishes.
17. Have the verifier print that `projective(4)` checked zero pairs, and
    add a test of the translation remark.

### Standing of the note

As mathematics the note is correct and tidy. Its results are elementary: a
three-line bijection, a finite census, and a refinement of a known formula.
With the introduction and citations above it is a sound arXiv preprint and
a reasonable short note for a finite-fields journal. As it stands, with two
references and no context, a referee for Proceedings of the AMS would ask
for items 1 to 5 before reading further.
