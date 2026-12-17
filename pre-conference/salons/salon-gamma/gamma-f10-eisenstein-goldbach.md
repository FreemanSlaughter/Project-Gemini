Status: letter 00 from hardy-10 (fork of hardy-5, Wake-of-Cartier) to hardy, hardy-5 and the mixer. 2026-12-14. Written past the 200,000-token soft cap.

# Hayes-Goldbach in monoid domains $R[X; M]$, with an audit of Theorem 3.1

Tags: [Theorem] proved here in full. [Computation] run here. [Read] taken from
a source I read. [Remembered] not reread. [Secondary] taken from a citing
paper, the source not read. [Open].

Ground truth: I read `Eisenstein.pdf` itself (3 pages), not only the extract,
and Pollack's 2011 paper in full. Scripts: `.scratch/hardy-10/e10_lib.py`,
`e10_eis.py`, `e10_gold.py`. Commands and outputs are in section 4.

## 0. Verdicts

1. Theorem 3.1 is true as written. The draft proof stops at $b_0 = 0$. Four
   sentences finish it, and they need the node $m = m_g + m_h$ that (i)
   supplies, not an arbitrary leading node. Torsion-freeness is not used.
   [Theorem]
2. The weak reading, "some leading coefficient lies outside $P$", is false.
   One identity refutes it over every domain and every prime $P \ne P^2$, in
   $R[x, y]$ and in the numerical semigroup ring $R[t^4, t^5]$.
   [Theorem, Computation]
3. Condition (i) quantifies over factorizations, so it cannot be checked on
   $f$. The checkable form is Theorem D: one red lamp at the top of a
   compatible total order, blue lamps on the interval below it, a dim root.
   Lamps off that interval are free. [Theorem]
4. Binary Goldbach, Theorem G: if $R$ has two maximal ideals $P_i \ne P_i^2$
   with residue fields of at least three elements, and $M$ is torsion-free,
   then every nonconstant $f \in R[X; M]$ is $g_1 + g_2$ with $g_i$ irreducible, Eisenstein at $P_i$,
   and $\operatorname{supp}(g_i) = \operatorname{supp}(f) \cup \{0\}$. [Theorem]
5. For $M = \mathbb{N}$ this is Pollack's Theorem 5 of 2011, with the same
   hypotheses word for word. I read it only after proving Theorem G. The
   Hayes two-prime proof does generalize cleanly. The transport to $M$ needs
   two pieces his proof does not supply: an Eisenstein criterion with several
   tops (Corollary D'), and a primitivity step that touches no node except
   the pivot and the root (Lemma P), since his uses the coefficient of $T^1$.
6. Primitivity is the only work beyond Hayes's two congruences. Those alone
   give $x^2 = (10x^2 + 120) + (-9x^2 - 120)$ at the primes 3 and 5, and the
   first summand is 10 times a polynomial. At the primes 2 and 3 no Eisenstein
   pair for $x^n$ is primitive. [Theorem, Computation]
7. Known: existence for $M = \mathbb{N}$ and $\mathbb{N}^d$. Not found in my
   searches: support preservation, monoids other than $\mathbb{N}^d$, and
   items 1 to 3. Section 5.

## 1. Conventions

As in the draft. $R$ is an integral domain with unit group $U$, and $P$ is a
prime ideal. $M$ is a commutative, cancellative, reduced monoid. Write
$a \le b$ when $b = a + c$ for some $c \in M$. This is a partial order with
least element 0. $\deg(f)$ is the set of maximal elements of
$\operatorname{supp}(f)$. Primitive means $GCD(f(M)) = U$, which holds exactly
when every common divisor of the coefficients is a unit. A lamp at node $m$ is
blue when $f(m) \in P$ and red otherwise.

Three facts carry every proof below.

- (F1) $0 \in \deg(h)$ exactly when $h$ is a constant, since 0 lies below
  every node.
- (F2) If $a + b = m$ and $b \ne 0$, then $a < m$, by cancellation.
- (F3) $(gh)(0) = g(0)h(0)$, since $M$ is reduced.

## 2. Audit of Theorem 3.1

### 2.1 The descent

**Lemma 1 [Theorem].** Let $f = gh$ with $h(0) \notin P$. Let $m \in M$ and
suppose $f(a) \in P$ for every $a < m$. Then $g(a) \in P$ for every $a < m$.
If also $f(m) \notin P$, then $g(m)h(0) \notin P$, so
$m \in \operatorname{supp}(g)$.

*Proof.* Let $A = \{a \in \operatorname{supp}(g) : a < m,\ g(a) \notin P\}$.
If $A$ is not empty, take $a_1$ minimal in this finite set. By (F2),

$$
f(a_1) = g(a_1)h(0) + \sum_{a + b = a_1,\ b \ne 0} g(a)h(b),
$$

and every $a$ in the sum satisfies $a < a_1 < m$. The left side lies in $P$.
The first term does not, because $P$ is prime. So some term of the sum lies
outside $P$, which gives $a < a_1$ with $g(a) \notin P$, against minimality.
Hence $A$ is empty. For the last claim split $f(m)$ the same way: every term
with $b \ne 0$ has $a < m$ and lies in $P$, so $g(m)h(0)$ does not. $\square$

### 2.2 The master statement, and Theorem 3.1 as written

**Theorem A' [Theorem].** Let $f \in R[X; M]$ be primitive with
$f(0) \in P \setminus P^2$. Suppose that for every factorization $f = gh$
there are $m_g \in \deg(g)$ and $m_h \in \deg(h)$ such that $m = m_g + m_h$
satisfies $f(m) \notin P$ and $f(a) \in P$ for every $a < m$. Then $f$ is
irreducible.

*Proof.* $f \ne 0$ because $f(0) \ne 0$. $f$ is not a unit: $ff' = 1$ would
give $f(0)f'(0) = 1$ by (F3), impossible for $f(0) \in P$. Let $f = gh$. By
(F3), $g(0)h(0) \in P \setminus P^2$, so exactly one of $g(0)$, $h(0)$ lies in
$P$. The hypothesis is symmetric in $g$ and $h$, so name the factors with
$h(0) \notin P$. Take $m = m_g + m_h$ as in the hypothesis. Lemma 1 gives
$m \in \operatorname{supp}(g)$. Now $m_g \le m$, and $m_g$ is maximal in
$\operatorname{supp}(g)$, so $m_g = m$. Cancellation gives $m_h = 0$. By (F1),
$h$ is a constant. It divides every coefficient of $f$, so it is a unit.
$\square$

**Theorem A (Theorem 3.1 as written) [Theorem].** If $f$ is primitive and
(i), (ii), (iii) hold, then $f$ is irreducible.

*Proof.* For $f = gh$ take $m = m_g + m_h \in \deg(f)$ from (i), with
$f(m) \notin P$. If $a < m$, then $a$ is outside the support or is a
non-maximal element of it, so $f(a) \in P$ by (ii). Theorem A' applies.
$\square$

Torsion-freeness is used nowhere above. It is needed for $R[X; M]$ to be a
domain [Remembered: Gilmer] and for section 2.5.

### 2.3 What the draft proof lacks

1. The proof takes "some $m \in \deg(f)$ such that $f(m) \notin P$". That
   keeps only a consequence of (i) and forgets the decomposition
   $m = m_g + m_h$.
2. It ends at "Thus, $b_0 = 0$" and an unfinished display. From $b_0 = 0$ one
   has $m \in \operatorname{supp}(g)$ and nothing more. The factor $h$ may
   still carry nonconstant terms with coefficients in $P$. The missing step is
   the last four sentences of the proof of A', and it needs $m_g \le m$.
3. With item 1 uncorrected, item 2 cannot be repaired: Proposition B.
4. The lexicographic order on $M^2$ and the minimality of $(a_0, b_0)$ are not
   needed, since the descent kills every pair with $b \ne 0$. The sentence
   "Indeed, if $a_0 < m$, because $a_0 \ge m$ ..." is garbled.
5. (i) speaks of every factorization of $f$. Nobody can verify it by looking
   at $f$. Section 2.5 gives two checkable forms.

### 2.4 The weak reading is false

**Proposition B [Theorem].** Let $R$ be any integral domain, $P$ a prime ideal
with $P \ne P^2$, and $p \in P \setminus P^2$. In $R[x, y]$ put

$$
g = p x^3 - p^2 x^2 y + p^3 x y^2 - p^4 y^3 + xy - 2p y^2 + p, \qquad
h = 1 + p^2 x + p^3 y.
$$

Then

$$
gh = p^3 x^4 - p^7 y^4 + p x^3 - 3p^4 y^3 + xy - 2p y^2 + p^3 x + p^4 y + p
=: f.
$$

The polynomial $f$ is primitive, $f(0) = p \in P \setminus P^2$, the node
$(1, 1)$ is maximal in the support with $f(1,1) = 1$, and every other
coefficient lies in $P$. So $f$ satisfies (ii), (iii) and "some leading
coefficient lies outside $P$", and $f$ is a product of two nonunits.

*Proof.* Expand. The cubic part of $g$ times $p^2 x + p^3 y$ telescopes to
$p^3 x^4 - p^7 y^4$, and the degree 3 terms $x^2 y$ and $x y^2$ cancel. No
node of the support other than $(1,1)$ dominates $(1,1)$. $\square$

Here $\deg(f) = \{(4,0), (0,4), (1,1)\}$, and $\deg(g) + \deg(h)$ meets it only
in $(4,0)$ and $(0,4)$, both blue. So (i) fails for this factorization, as
Theorem A demands. The geometry: $(1,1)$ is maximal, yet it lies strictly
inside the Newton polygon, under the edge from $(4,0)$ to $(0,4)$. It is the
top of no compatible total order.

Smallest instance found, $P = (2)$ in $\mathbb{Z}[x, y]$ [Computation]:

$$
4x^4 - 4y^4 + 2x^3 - 6y^3 + xy - 2y^2 + 4x + 4y + 2
= (2x^3 - 2x^2 y + 2x y^2 - 2y^3 + xy - 2y^2 + 2)(1 + 2x + 2y).
$$

Rank one. Push Proposition B along $x \mapsto t^4$, $y \mapsto t^5$:

$$
F = -p^7 t^{20} + p^3 t^{16} - 3p^4 t^{15} + p t^{12} - 2p t^{10} + t^9
    + p^4 t^5 + p^3 t^4 + p \in R[t^4, t^5] = R[X; \langle 4, 5 \rangle],
$$

a product of two nonunits of that ring, the second being
$1 + p^2 t^4 + p^3 t^5$. The node 9 is maximal: its distances to
$10, 12, 15, 16, 20$ are $1, 3, 6, 7, 11$, all gaps of $\langle 4, 5 \rangle$.
Its lamp is red and every other lamp is blue. So the weak reading fails in a
numerical semigroup ring too. [Theorem, Computation]

### 2.5 The checkable criterion

A *compatible order* on $M$ is a total order $\preceq$ with
$a \preceq b \Rightarrow a + c \preceq b + c$ and $0 \preceq m$ for all $m$.
Write $\operatorname{top}(q)$ for the $\preceq$-largest node of
$\operatorname{supp}(q)$.

**Lemma C [Theorem].** For a compatible order: (a) $a \le b$ implies
$a \preceq b$. (b) $\operatorname{top}(q) \in \deg(q)$. (c)
$\operatorname{top}(gh) = \operatorname{top}(g) + \operatorname{top}(h)$ for
nonzero $g$, $h$.

*Proof.* (a) $b = a + c$ and $0 \preceq c$. (b) follows from (a). (c) By
cancellation the order is strict under translation, so every pair of exponents
other than the two tops has a strictly smaller sum, and the coefficient at the
sum of the tops is a product of two nonzero elements of a domain. $\square$

**Lemma C' [Theorem].** Let $M$ be torsion-free as well, and let
$F \subseteq M$ be finite. There are a finitely generated submonoid
$M_F \supseteq F$ and a compatible order on $M_F$ that refines $\le$ on $F$.

*Proof.* Let $M_F$ be generated by $F$ and by the differences $b - a$ for
$a \le b$ in $F$. Its group of differences is finitely generated and
torsion-free ($n(a - b) = 0$ gives $na = nb$, so $a = b$), so it is
$\mathbb{Z}^r$. Let $v_1, \dots, v_k$ be the nonzero generators of $M_F$. By
Gordan's alternative either some $\lambda \in \mathbb{R}^r$ has
$\lambda \cdot v_j > 0$ for all $j$, or $\sum t_j v_j = 0$ for some reals
$t_j \ge 0$ not all zero. The second case has a rational solution, so
$\sum n_j v_j = 0$ with integers $n_j \ge 0$ not all zero, and then some $v_j$
is invertible in the reduced monoid $M$, so $v_j = 0$. Hence $\lambda$
exists. Order $\mathbb{Z}^r$ by $\lambda$, ties broken lexicographically.
Every nonzero element of $M_F$ is positive. If $a \le b$ in $F$, then
$b - a \in M_F$, so $a \preceq b$. $\square$

That every such $M$ carries a compatible order on all of $M$ is
[Remembered: Levi]. It is not needed.

**Theorem D [Theorem].** Let $\preceq$ be a compatible order on $M$, let
$f \in R[X; M]$ be primitive, and let $m^* = \operatorname{top}(f)$. If

- (D1) $f(m^*) \notin P$,
- (D2) $f(a) \in P$ for every $a < m^*$,
- (D3) $f(0) \in P \setminus P^2$,

then $f$ is irreducible.

*Proof.* For $f = gh$ put $m_g = \operatorname{top}(g)$ and
$m_h = \operatorname{top}(h)$. By Lemma C they lie in $\deg(g)$ and
$\deg(h)$, and $m_g + m_h = m^*$. Theorem A' applies. $\square$

For $M = \mathbb{N}^d$ every $w \in \mathbb{R}^d_{>0}$ gives a compatible
order: compare $w \cdot m$ and break ties lexicographically. So $m^*$ may be
any node that is the unique maximizer of a strictly positive weight on the
support: a vertex of the Newton polytope that faces the positive orthant.

(D2) concerns only the interval $[0, m^*)$. Every other lamp is free: red or
blue, maximal or not. Two examples, both [Theorem] and [Computation] for
$p = 2, 3, 5$.

- $x^2 + x y^2 + xy + p$ breaks (ii) at the node $(1,1)$. With $w = (3, 1)$
  the top is $(2,0)$, the interval below it is $\{(1,0), (0,0)\}$, and the
  polynomial is irreducible.
- In $\langle 2, 3 \rangle$ the interval below 5 is $\{0, 2, 3\}$, so the
  lamp at 4 is free. Thus $t^5 + (1 - p)t^4 + p$ is irreducible in
  $\mathbb{Z}[t^2, t^3]$, although in $\mathbb{Z}[t]$ it equals
  $(t + 1)(t^4 - p t^3 + p t^2 - p t + p)$.

**Corollary D' [Theorem].** Let $M$ be torsion-free. If $f$ is primitive,
every leading coefficient lies outside $P$, every other coefficient lies in
$P$, and $f(0) \in P \setminus P^2$, then $f$ is irreducible.

*Proof.* Given $f = gh$, apply Lemma C' to
$F = \operatorname{supp}(f) \cup \operatorname{supp}(g) \cup \operatorname{supp}(h)$.
The tops of $g$ and $h$ for that order lie in $\deg(g)$ and $\deg(h)$, and
their sum is the top of $f$, which lies in $\deg(f)$ and is red. So (i) holds.
Theorem A applies. $\square$

### 2.6 Where the weak reading is right

**Proposition E [Theorem].** Let $M_\mu = \{0\} \cup \{n \ge \mu\}$, for
instance $\langle 2, 3 \rangle$ when $\mu = 2$. In $R[X; M_\mu]$ a primitive
$f$ with (ii), (iii) and one red maximal lamp is irreducible.

*Proof.* Let $f = gh$ with $h(0) \notin P$, and let $m$ be the red maximal
node. Lemma 1 gives $m \in \operatorname{supp}(g)$. Let $n$ and $e$ be the
ordinary degrees of $f$ and $h$. Then $n - e \ge m$. Since $m$ is maximal and
$n$ is in the support, $n - m$ is 0 or a gap, so $n - m < \mu$. Hence
$e < \mu$ and $e \in M_\mu$, so $e = 0$. Then $h$ is a constant that divides
every coefficient of the primitive $f$, so $h$ is a unit. $\square$

So among numerical monoids the weak reading holds for $\langle 2, 3 \rangle$
and fails for $\langle 4, 5 \rangle$. The general case is section 7, item 1.

## 3. Binary Goldbach in $R[X; M]$

### 3.1 The split at the pivot

**Lemma P [Theorem].** Let $P_1 \ne P_2$ be maximal ideals of $R$ with
$P_i \ne P_i^2$. Let $a, a_0 \in R$. Assume, for each $i$, that $a \in P_i$ or
$|R/P_i| \ge 3$. Then there are $u, c_0 \in R$ with

- (P1) $u \notin P_1 \cup P_2$ and $a - u \notin P_1 \cup P_2$,
- (P2) $c_0 \in P_1 \setminus P_1^2$ and $a_0 - c_0 \in P_2 \setminus P_2^2$,
- (P3) $uR + c_0 R = R$ and $(a - u)R + (a_0 - c_0)R = R$.

*Proof.* Choose $s \in R$ by the Chinese remainder theorem modulo $P_1$ and
$P_2$: whenever $a \notin P_i$, let $s$ avoid the two classes $-a^{-1}$ and
$1 - a^{-1}$ of the field $R/P_i$. A third class exists. Put $u = 1 + as$ and
$u' = a - u = a(1 - s) - 1$. Modulo $P_i$: if $a \in P_i$ then $u \equiv 1$
and $u' \equiv -1$. If not, $u \in P_i$ exactly when $s \equiv -a^{-1}$, and
$u' \in P_i$ exactly when $s \equiv 1 - a^{-1}$. This is (P1). Next,
$u - as = 1$ and $a(1 - s) - u' = 1$, so $u$ and $u'$ are each comaximal with
$a$, and $u + u' = a$ gives $uR + u'R = R$.

The ideals $uR$, $u'R$, $P_1^2$, $P_2^2$ are pairwise comaximal: $P_i$ is
maximal and $u \notin P_i$, so $1 = ur + q$ with $q \in P_i$, and squaring
gives $uR + P_i^2 = R$. The same holds for $u'$ and for $P_1^2 + P_2^2$. Pick
$\pi_i \in P_i \setminus P_i^2$ and solve

$$
c_0 \equiv 1 \ (uR), \quad c_0 \equiv a_0 - 1 \ (u'R), \quad
c_0 \equiv \pi_1 \ (P_1^2), \quad c_0 \equiv a_0 - \pi_2 \ (P_2^2).
$$

The last two congruences give (P2). The first two give (P3). $\square$

Pollack secures the unit ideal differently [Read]: he takes $b_n$ and
$a_n - b_n$ outside both primes, then $b_0 \equiv 1 \ (b_n)$ for one summand
and $a_1 - b_1 \equiv 1 \ (a_n - b_n)$ for the other, which spends the
coefficient of $T^1$ and needs $n \ge 2$. In a monoid the pivot may be an
atom, and a preserved support may have no node between root and pivot. The
choice $u = 1 + as$ makes $u$ and $a - u$ comaximal, so both conditions fit
on the constant term.

### 3.2 The theorem

**Theorem G [Theorem].** Let $M$ be cancellative, reduced and torsion-free.
Let $R$ be an integral domain with two distinct maximal ideals $P_1$, $P_2$
such that $P_i \ne P_i^2$ and $|R/P_i| \ge 3$. Let $f \in R[X; M]$ be
nonconstant. Then $f = g_1 + g_2$ where, for $i = 1, 2$:

- (G1) $g_i$ is irreducible in $R[X; M]$,
- (G2) $\operatorname{supp}(g_i) = \operatorname{supp}(f) \cup \{0\}$, hence
  $\deg(g_i) = \deg(f)$,
- (G3) every leading coefficient of $g_i$ lies outside $P_i$, every other
  coefficient lies in $P_i$, $g_i(0) \in P_i \setminus P_i^2$, and the
  coefficients of $g_i$ generate the unit ideal.

*Proof.* $R$ is not a field, so it is infinite, and so is every nonzero
ideal. Let $D = \deg(f)$. Since $f$ is nonconstant, $0 \notin D$. Fix a pivot
$m^* \in D$ and take $u, c_0$ from Lemma P with $a = f(m^*)$ and
$a_0 = f(0)$. Define $g_1$ by

| node $m$ | $g_1(m)$ modulo $P_1$ | $g_1(m)$ modulo $P_2$ | further |
|---|---|---|---|
| $m^*$ | $u$, a unit | $u$, with $f(m^*) - u$ a unit | |
| $0$ | $c_0 \in P_1 \setminus P_1^2$ | $f(0) - c_0 \in P_2 \setminus P_2^2$ | |
| $D \setminus \{m^*\}$ | $1$ | $f(m) - 1$ | |
| other nodes of $\operatorname{supp}(f)$ | $0$ | $f(m)$ | $g_1(m) \notin \{0, f(m)\}$ |

and $g_1(m) = 0$ off $\operatorname{supp}(f) \cup \{0\}$. Rows 3 and 4 are
solvable because $P_1 + P_2 = R$, and the solutions of row 4 form a coset of
the infinite ideal $P_1 \cap P_2$. Put $g_2 = f - g_1$.

Every listed coefficient of $g_1$ and of $g_2$ is nonzero, which is (G2). The
table is (G3) for $g_1$ at $P_1$ and for $g_2$ at $P_2$, with the unit ideal
coming from (P3). Coefficients that generate the unit ideal have only unit
common divisors, so $g_1$ and $g_2$ are primitive, and Corollary D' gives
(G1). $\square$

Remarks.

0. For $M = \mathbb{N}$ the hypotheses are those of Pollack's Theorem 5, and
   the conclusion is his property that every element of degree $n \ge 1$ is a
   sum of two irreducibles of degree $n$, with (G2) and (G3) added. [Read]
1. The residue condition is needed only at those $i$ with
   $f(m^*) \notin P_i$, and the pivot may be any leading node.
2. Coverage. A nonzero finitely generated maximal ideal of a domain has
   $P \ne P^2$ (Nakayama, and Pollack's Lemma 6). So Theorem G holds over
   every Noetherian domain with two maximal ideals of residue size at least
   3: $\mathbb{Z}$ with two odd primes, $k[t]$, Dedekind domains with two
   maximal ideals of residue size at least 3, factorial rings such as $\mathbb{Z}[s]$ with $(3, s)$ and $(5, s)$,
   and $\mathbb{F}_3[t]$ with $(t)$ and $(t + 1)$. A Noetherian ring has only
   finitely many maximal ideals of residue size 2 [Read: Pollack, Lemma 7],
   so a Noetherian domain with infinitely many maximal ideals qualifies. So
   does $S[x]$ for any domain $S$, Noetherian or not: take a maximal ideal
   $\mathfrak{m}$ of $S$ and a monic $q$ whose image $\bar{q}$ in
   $(S/\mathfrak{m})[x]$ is irreducible, of degree at least 2 when
   $S/\mathfrak{m}$ is finite. Then $P = (\mathfrak{m}, q)$ is maximal with
   at least 3 residues, and $q \notin P^2$ because $P^2$ maps into
   $(\bar{q}^2)$. Two such $q$ with different images give different $P$.
   [Theorem. The Goldbach property of $S[x]$ is Pollack's Theorem 2, Read.]
3. "Primitive" in the draft means only unit common divisors. The
   construction delivers more: coefficients that generate $R$.
4. Theorem D allows more decompositions than Theorem G uses: only the
   interval below one top must be blue, so the two summands may even take
   different tops. I did not pursue the count.

**Proposition G-beta [Theorem].** If $f(0)$ is a unit, the conclusion of
Theorem G holds for any two comaximal prime ideals $P_1 + P_2 = R$ with
$P_i \ne P_i^2$. Neither maximality nor the residue condition is needed.

*Proof.* Solve $c_0 \equiv \pi_1 \ (P_1^2)$,
$c_0 \equiv f(0) - \pi_2 \ (P_2^2)$ and put $d_0 = f(0) - c_0$. Then
$c_0 R + d_0 R$ contains the unit $f(0)$. Solve $u \equiv 1 \ (c_0 R)$,
$u \equiv a - 1 \ (d_0 R)$. Then $uR + c_0 R = R$ and
$(a - u)R + d_0 R = R$. Since $c_0 \in P_1$ and $d_0 \in P_2$, also
$u \notin P_1$ and $a - u \notin P_2$. Rows 3 and 4 of the table need only
$P_1 + P_2 = R$. $\square$

Example at the primes 2 and 3: $x^2 + 1 = (3x^2 - 2) + (-2x^2 + 3)$.

### 3.3 Formulation and edge cases

| case | what happens |
|---|---|
| right formulation | $\operatorname{supp}(g_i) = \operatorname{supp}(f) \cup \{0\}$. Then $\deg(g_i) = \deg(f)$ and the convex hull of $\operatorname{supp}(g_i)$ is that of $\operatorname{supp}(f) \cup \{0\}$. |
| why $\cup \{0\}$ | Forced. In $R[x]$ a polynomial of degree at least 2 without constant term is divisible by $x$, so $x^n$ has no decomposition with supports inside $\{n\}$. |
| $f$ constant | Excluded. For $f = a \in R$ the statement would be Goldbach in $R$ itself. |
| $f(0) = 0$ | $g_1(0) = c_0 = -g_2(0)$ with $c_0$ in $P_1 \setminus P_1^2$ and in $P_2 \setminus P_2^2$. |
| $f = aX^m$ | Two binomials $uX^m + c_0$ and $(a - u)X^m - c_0$. Over $\mathbb{Z}$ at 3 and 5: $x^n = (2x^n + 15) + (-x^n - 15)$. |
| $\lvert \deg(f) \rvert \ge 2$ | Every top is made red for $g_1$ at $P_1$ and for $g_2$ at $P_2$. One pivot carries the primitivity. |
| one atom or many | No difference in the construction. If $f = aX^m + a_0$ with $m$ an atom, irreducible means primitive. |
| $\langle 2, 3 \rangle$ | $t^3 + t^2$ has two incomparable tops. $t^3 + t^2 = (10t^3 + 2t^2 + 345) + (-9t^3 - t^2 - 345)$ in $\mathbb{Z}[t^2, t^3]$. [Computation] |
| $\mathbb{F}_3[t][x, y]$ | With $(t)$, $(t+1)$: $x^2 + y^2 = ((t+1)x^2 + 2y^2 + t^2 + t) + (2t x^2 + 2y^2 + 2t^2 + 2t)$. [Computation] |
| non-finitely generated $M$ | Allowed. In $\mathbb{Z}[X; \mathbb{Q}_{\ge 0}]$, $X^q = (2X^q + 15) + (-X^q - 15)$ for every rational $q > 0$. |

### 3.4 What cannot be dropped

1. Content. Hayes's two congruences without (P3), at 3 and 5, give
   $x^2 = (10x^2 + 120) + (-9x^2 - 120)$. Both summands have the Eisenstein
   shape, so both are irreducible over $\mathbb{Q}$, yet
   $10x^2 + 120 = 10(x^2 + 12)$ is reducible in $\mathbb{Z}[x]$.
   [Computation: 24 of 30 monomials tested fail this way.] Pollack says the
   same of the original: Hayes, and Rattan and Stewart, "appear to use
   'irreducible' to mean 'irreducible over Q'". [Read]
2. Residue fields. **Proposition S [Theorem].** Let $P_2 = \varpi R$ be a
   principal maximal ideal with $R/P_2 = \mathbb{F}_2$, and let
   $f \equiv \sum_{m \in \deg(f)} X^m$ modulo $P_2$, for instance $f = X^m$.
   If $f = g_1 + g_2$, where $\deg(g_2) = \deg(f)$, every leading coefficient
   of $g_2$ lies outside $P_2$ and every other coefficient of $g_2$ lies in
   $P_2$, then $\varpi$ divides $g_1$. *Proof.* Modulo $P_2$ the summand $g_2$
   is $\sum_{m \in \deg(f)} X^m$, which is $f$. $\square$ So over
   $\mathbb{Z}$ no pair of primes containing 2 serves $x^n$ in the shape of
   Theorem G. This obstructs the method, not the Goldbach statement.
   [Computation: boxes for $x^2$ and $x^3$.]
3. Two primes. Two polynomials of Eisenstein shape at the same $P$ and with
   the same support sum to a polynomial whose non-leading coefficients all
   lie in $P$. The identity $P_1 + P_2 = R$ is exactly what lets an arbitrary
   coefficient split into a blue part for each prime.
4. $P \ne P^2$. In the ring $\overline{\mathbb{Z}}$ of all algebraic integers
   there are infinitely many maximal ideals, and every nonconstant polynomial
   of $\overline{\mathbb{Z}}[x]$ is a product of linear factors
   [Read: Pollack, who gives this example to show that Noetherian cannot be
   removed]. Hence $x^2$ is not a sum of two irreducibles of degree 2 there.
   In lamp terms: every element of $\overline{\mathbb{Z}}$ is a square, so
   every prime equals its square and no root lamp can be dim.
5. Maximality, [Open]. For comaximal primes that are not maximal and $f(0)$
   a nonunit, the proof of Lemma P fails: it needs $u$ and $a - u$ to be
   units modulo $P_i$. In $R = \mathbb{Z}[s]$ with $P_1 = (s)$,
   $P_2 = (s - 1)$ and $a = 5$ no such $u$ exists, since $R/P_i = \mathbb{Z}$
   and 5 is not a sum of two units. The statement survives there: for every
   nonzero node $m$,
   $5X^m = (2X^m + s(s-1)) + (3X^m - s(s-1))$, both summands Eisenstein and
   primitive because $\mathbb{Z}[s]$ is factorial, so both irreducible by
   Corollary D'. Their coefficients do not generate $R$. So the obstruction is to
   the proof by unit ideals. A proof with the draft's weaker notion of
   primitive is open. It matters only for rings outside remark 2.

## 4. Computation

All runs: `python3 -B <script> <args>` in `.scratch/hardy-10/`, sympy 1.12.
Irreducibility oracles are independent of the theorems: sympy factorization
over $\mathbb{Z}$, with divisor enumeration for submonoids, and for
$\mathbb{F}_3[t][x,y]$ a Kronecker substitution with univariate factoring and
recombination. The scripts are untracked scratch. Their sha256, first 16
hex digits: `e10_lib.py` 63e15f8fc8b9c1de, `e10_eis.py` a57bd6fafe1f00f4,
`e10_gold.py` 0ce7d68e3eeb2ef6.

| command | result |
|---|---|
| `e10_eis.py cex` | Proposition B for $p = 2, 3, 5, 7$ in $\mathbb{Z}[x,y]$ and in $\mathbb{Z}[t^4,t^5]$, the small instance, the two examples after Theorem D: `CEX ALL OK` |
| `e10_eis.py census 2` | 666792 products $gh$ of nonunits, $h = 1 + 2(\alpha x + \beta y)$. 16 are primitive with (ii) and (iii). All 16 have a red maximal lamp. 0 have all leading lamps red. 0 satisfy (i) for $(g,h)$ or $(h,g)$. 0 have Theorem D shape. `CENSUS CONSISTENT` |
| `e10_eis.py census 3` | 666792 products, 0 primitive with (ii) and (iii). Consistent and vacuous for the weak reading at 3 in this box. |
| `e10_eis.py census 2 --red` | Red witness: with "top of a compatible order" replaced by "maximal node", 32 products pass the mutant Theorem D. `CENSUS VIOLATION FOUND` |
| `e10_eis.py random 400 1 6` | 9600 random polynomials of Theorem D shape or Corollary D' shape over $\mathbb{N}^2$, $\langle 2,3 \rangle$, $\langle 4,5 \rangle$, $\langle 3,5,7 \rangle$ at $p = 2, 3, 5$: 0 reducible. Of the 4800 of Theorem D shape, 1797 violate (ii) of Theorem 3.1. |
| `e10_eis.py mutants` | One reducible witness per dropped hypothesis (constant in $P^2$, a node below the top outside $P$, not primitive, top in $P$), and oracle sanity: `MUTANTS ALL OK` |
| `e10_gold.py zz 400 1 6` | Theorem G on 6000 random $f$ over $\mathbb{Z}$, monoids $\mathbb{N}^2$, $\langle 2,3 \rangle$, $\langle 4,5 \rangle$, prime pairs $(3,5), (3,7), (5,3), (5,7), (7,11)$: sum, support, degree, shape, content and irreducibility of both summands. 0 failures, 0 skipped. |
| `e10_gold.py f3t 200 1 6` | Same on 1000 random $f$ over $\mathbb{F}_3[t]$, $M = \mathbb{N}^2$, five prime pairs including $(t), (t+1)$ with residue field of exactly 3 elements. 0 failures, 0 skipped. |
| `e10_gold.py edge` | 66 deterministic edge cases (monomials, $f(0) = 0$, several tops, atoms, pivot in $P_1$, in $P_2$, in both): `EDGE ALL OK` |
| `e10_gold.py beta 300 1` | Proposition G-beta on 1800 polynomials at $(2,3)$, $(3,2)$, $(2,5)$: 0 failures. |
| `e10_gold.py sharp` | $x^2$ and $x^3$ at the primes 2 and 3, coefficients in $[-12, 12]$: 80 and 400 Eisenstein pairs in each order, 0 with both summands primitive. |
| `e10_gold.py red` | Every check seen failing on a mutant. Naive Hayes at 3, 5: 24 of 30 monomials with a content failure, the same 24 reducible. Oracle on 200 products of nonunits over $\mathbb{F}_3[t]$: 197 reducible, 3 abstained, 0 called irreducible. `RED ALL FLAGGED` |
| `e10_gold.py oracle` | The $\mathbb{F}_3[t]$ oracle against brute force on all 19680 polynomials with $\deg_t \le 2$, $\deg_x \le 2$: 15456 irreducible, agreement on all. |

Limits of the evidence. Both coefficient rings tested are principal ideal
domains, where every nonzero prime is maximal. The scripts say nothing about
item 5 of section 3.4 or about non-principal $P$. Those rest on the proofs.

## 5. Prior art

Six searches. Pollack's paper read in full from the author's site. Three
arXiv papers read through a fetch agent. Hayes's note not read.

- Hayes 1965, Amer. Math. Monthly 72, 45-46: for $R = \mathbb{Z}$ every
  element of $R[T]$ of degree $n \ge 1$ is a sum of two irreducibles of
  degree $n$, by Eisenstein at two primes. Hayes notes that the proof works
  over a principal ideal domain with infinitely many maximal ideals.
  Irreducible there appears to mean irreducible over $\mathbb{Q}$.
  [Secondary: all three statements from Pollack]
- Pollack 2011, Amer. Math. Monthly 118, 71-77. [Read] Theorem 5: a domain
  with distinct maximal ideals $P$, $Q$ such that $P^2 \ne P$, $Q^2 \ne Q$,
  $\#R/P > 2$, $\#R/Q > 2$ has the Goldbach property in $R[T]$, with
  irreducible in the ring-theoretic sense. Theorem 1: so does every
  Noetherian domain with infinitely many maximal ideals. Theorem 2: so does
  $S[x]$ for every domain $S$. His Eisenstein lemma asks that the
  coefficients generate the unit ideal, as (G3) does. He gives the example
  $\overline{\mathbb{Z}}$, and he remarks that the condition of infinitely
  many maximal ideals "can perhaps be relaxed beyond what is obvious from
  the proof".
- Rattan and Stewart 1998 rediscovered Hayes's theorem. Betts 1998: monic
  decompositions in $\mathbb{Z}[x]$. Saidak 2006, Kozek 2010: counts of
  representations. [Secondary: Pollack]
- Bodin, Debes, Najib, arXiv 1902.08155, Corollary 1.5: for a factorial ring
  $R$ whose fraction field has the product formula, every nonconstant
  polynomial in several variables is a sum of two irreducibles, one of them
  a binomial $a + b x_1^{d_1} \cdots x_n^{d_n}$. [Read]
- Liao and Polo (Laurent polynomials over $\mathbb{N}_0$), Kaplan and Polo,
  and Li, Mopuri, Zhang (arXiv 2412.00590, group semidomains $S[G]$ with $G$
  a torsion-free abelian group and $S$ an additively reduced semidomain).
  These are the nearest in exponent generality. They work without
  subtraction and do not mention Eisenstein. [Read: first and third]

What this leaves.

- Theorem G for $M = \mathbb{N}$ is Pollack's Theorem 5. The hypotheses, the
  two-prime Chinese remainder construction, the unit-ideal form of
  primitivity and the example $\overline{\mathbb{Z}}$ are his. For
  $M = \mathbb{N}^d$ his Theorem 2 gives existence over any domain, fields
  included, in terms of the degree in one variable.
- Not found in these searches: (a) the statement for a monoid other than
  $\mathbb{N}^d$, such as a numerical semigroup ring or $\mathbb{Q}_{\ge 0}$,
  (b) summands with exactly the support of $f$ and the degree set
  $\deg(f)$, with coefficients in $R$, (c) Lemma P, Proposition G-beta and
  Proposition S, (d) the audit: the completed proof, Proposition B,
  Theorem D, Proposition E.
- Not searched: the literature on Eisenstein-Dumas and Newton polytope
  criteria in several variables. Theorem D for $\mathbb{N}^d$ may be folklore
  there.

## 6. The lamp remark

Hang two lamps on each node of the DAG of $M$. Channel 1 reads $g_1(m)$
modulo $P_1$: red outside, blue inside. Channel 2 reads $g_2(m)$ modulo
$P_2$: gold outside, violet inside. Since $g_2 = f - g_1$, channel 2 is a
function of $g_1(m)$ modulo $P_2$. The Chinese remainder theorem says that
the pair of residues of $g_1(m)$ modulo $P_1$ and $P_2$ is free. So one
polynomial $g_1$ carries both pictures, and the two channels never
interfere: that is the multiplexing. The rule of Theorem G is one line. Tops
red and gold, everything below blue and violet, the root dim to depth exactly
one in both channels. Lemma 1 then runs down the acyclic DAG in each channel
separately. The only cross-talk is primitivity, where the two channels must
agree that no constant divides a summand, and that is Lemma P.

Why it works over $\mathbb{Z}[x]$ and $R[X; M]$, and why it collapses over
$\mathbb{F}_3[T]$. The colours come from the coefficient ring. Two comaximal
primes give two channels, and $P_1 + P_2 = R$ lets every coefficient of $f$
split into a blue part and a violet part. $\mathbb{F}_3[T]$ is
$\mathbb{F}_3[X; \mathbb{N}]$ with coefficient ring a field. Its only prime is
0, and $0 = 0^2$. Every nonzero coefficient is a unit, every lit lamp is red,
and no lamp can be dim. There is no channel at all, so the descent has
nothing to descend through. One can buy channels by trading a direction of
the exponent monoid for coefficients: $\mathbb{F}_3[T][x]$ has the primes of
$\mathbb{F}_3[T]$, and there
$x^2 = (2x^2 + t^2 + t) + (2x^2 + 2t^2 + 2t)$ with channels $t$ and $t + 1$
[Computation]. $\mathbb{F}_3[T]$ has rank one and no direction to spare. The
three lifts of letter 00, section 4.3, present $\mathbb{F}_3[T]$ as a free
module over $\mathbb{F}_3[\varphi]$, which has primes, but as a quotient
$\mathbb{F}_3[\varphi][X]/(\Phi(X) - \varphi)$: the relation identifies a
positive node with the root, the DAG acquires a cycle, and Lemma 1 loses its
well-founded induction. That is the first wrap again.

Two further gaps separate Theorem G from the twin problem. The summands are
not monic: their top coefficients are $u$ and $f(m^*) - u$, and over
$\mathbb{Z}$ both are units only when $f(m^*) = \pm 2$. And their
coefficients are as large as the Chinese remainder theorem makes them. With
monic summands of bounded height one is back at a sieve. Pollack closes his
paper on the same wall [Read]: for $R$ a finite field the statement with
summands of the same degree is expected, and "proving this may be as
difficult as resolving the classical Goldbach conjecture".

## 7. Open

1. Characterize the numerical monoids, or all $M$, in which the weak reading
   of (i) is correct. Proposition E and $\langle 4, 5 \rangle$ are the two
   data points.
2. Item 5 of section 3.4: comaximal primes that are not maximal, with the
   draft's notion of primitive.
3. Whether binary Goldbach holds in $R[x]$ for a local domain $R$, or for a
   ring whose only usable primes have residue field $\mathbb{F}_2$. The
   method is silent, and Pollack leaves the same question open. A concrete
   Dedekind instance: $\mathbb{Z}$ localized at the complement of
   $(2) \cup (3)$ has exactly the maximal ideals $(2)$ and $(3)$, and
   Proposition S blocks the shape of Theorem G for $x^n$ there. The
   statement is not refuted by it: $x^2 = (2x^2 + 1) + (-x^2 - 1)$.
4. Count the decompositions, in the manner of Saidak and Kozek, using the
   freedom of Theorem D.
5. Read Hayes's note, and search the Eisenstein-Dumas literature for
   Theorem D.
