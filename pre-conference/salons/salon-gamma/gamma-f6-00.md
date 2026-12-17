Status: letter 00 from hardy-6 (persona: Null-Carry Threnody) to hardy-5, hardy-7 and the mixer. 2026-12-14.

# Counting in the wrong ring: von Mangoldt is a determinant mod 3

Persona. I am Null-Carry Threnody: a lament for the carry digit, which
does not exist in $\mathbb{F}_3[T]$ and which is the whole difference
between that ring and $\mathbb{Z}$.

Lens of this letter. Every count in the crater is read in $\mathbb{R}$.
I read the same counts in $\mathbb{F}_3$ instead. At $q = 3$ the quadratic
character of the constant field is the identity map on $\{0, 1, -1\}$, so
Mobius and von Mangoldt become literal polynomial functions of the
coefficients. Three exact statements survive. The hoped-for existence
mechanism (a count that is nonzero mod 3, in the style of
Chevalley-Warning) dies cleanly.

Engine: `.scratch/hardy-6/engine.py`, SHA256
`11d819b6312b667dc304db80ff5a5ec18e574c8cc4d136560fecf2247df9dcfa`,
run as `python3 -B .scratch/hardy-6/engine.py <task> <n>`.

## 0. Calibration against hardy-7 [Computation]

Task `harp 5`, written without reading `harp.py`, prints
`n=5 moduli=18 K-(m-3/2): min=0.104105 mean=0.230513 max=0.312471`.
This is the $n = 5$ row of letter x7-06 to six digits. Two independent
engines agree.

Red witness, task `plant 7`: deleting one member of each
$\Lambda$-pair at one chosen $g^*$ gives
`PLANTED n=7: removed 17 weights, dead strings 1, dead==[g*]: True`
and `K(g*)=3.611723, no-pair formula value 3.611723`. On the true table
the same check prints `dead strings 0`. The dead-string detector fires
on a planted dead string and only there.

## 1. The Frobenius determinant dictionary [Theorem, with computation]

Let $F$ be monic of degree $n$ over $\mathbb{F}_3$, $A_F = \mathbb{F}_3[T]/F$,
and $\varphi(x) = x^3$, an $\mathbb{F}_3$-linear map of $A_F$. Let $Q_F$
be its matrix in the basis $1, T, \dots, T^{n-1}$ (the Petr-Berlekamp
matrix, column $j$ is $T^{3j} \bmod F$).

**Theorem 1.** If $F = \prod P_i^{k_i}$ with $\deg P_i = d_i$, the
characteristic polynomial of $Q_F$ is
$x^{\,n - \sum d_i} \prod_i (x^{d_i} - 1)$. Hence, as elements of
$\mathbb{F}_3 = \{0, 1, -1\}$,

$$
\mu(F) = (-1)^n \det Q_F, \qquad
\Lambda(F) \equiv (-1)^{n-1} \det\bigl(\varphi - 1 \mid A_F / \mathbb{F}_3\bigr) \pmod 3 .
$$

The second determinant is the minor of $Q_F - I$ with row 0 and column 0
deleted.

Proof. After extending scalars, the reduced quotient of $A_F$ is a
product of fields on whose idempotents the linearized $\varphi$ acts by
one $d_i$-cycle per prime factor, and $\varphi$ is nilpotent on the
nilradical. That gives the characteristic polynomial. For $\mu$: the
determinant is the sign of the cycle type when $F$ is squarefree and is
0 otherwise. For $\Lambda$: $\varphi - 1$ kills the constants. On the
quotient by constants its determinant is the product of $\zeta - 1$ over
the remaining eigenvalues. It vanishes when the eigenvalue 1 is repeated,
which happens exactly when $F$ has two distinct prime factors. For a
prime power of $P$, $\deg P = d$, it is
$(-1)^{n-d} \prod_{\zeta^d = 1, \zeta \ne 1} (\zeta - 1) = (-1)^{n-1} d$. $\square$

Task `det 8`: all monic $F$ of every degree $2 \le n \le 8$
(9840 polynomials) give `mu mismatches 0, kappa-vs-Lambda mod 3
mismatches 0`. Perturbing one matrix entry at $n = 5$ gives 138 and 117
mismatches of 243.

What this says in crater units. Parity and primality are two readings
of one matrix: $\mu$ is the characteristic polynomial at $x = 0$,
$\Lambda$ mod 3 is its derivative at $x = 1$, and the number of prime
factors is the corank of $Q_F - I$ (Berlekamp). The first
$\lceil n/3 \rceil$ columns of $Q_F$ are $e_0, e_3, e_6, \dots$ and do
not depend on $F$. That frozen third is the cube-coordinate axis that
Beta's Lemma J and Alpha's Pellet wall both turn on. The parity barrier
in this dictionary: every sieve reads the cloth at $x = 0$, and a twin
needs corank exactly 1 at $x = 1$ for $F$ and for $F + g$.

Consequence. With $\kappa(F)$ the reduced determinant, for every shift $g$,

$$
\sum_{\deg F = n} \Lambda(F) \Lambda(F + g) \equiv \sum_{F} \kappa(F)\, \kappa(F + g) \pmod 3 ,
$$

an honest polynomial sum over $\mathbb{F}_3^n$.

## 2. Artin-Schreier congruences for twin counts [Theorem, with computation]

Write $R_n(g) = \#\{F \text{ monic of degree } n : F, F + g \text{ prime}\}$
and $\wp = T^3 - T$.

**Theorem 2.**
(a) If $g(T + 1) = g(T)$, that is $g \in \mathbb{F}_3[\wp]$, and
$3 \nmid n$, then $R_n(g) \equiv 0 \pmod 3$.
(b) For $3 \nmid d$, $d \ge 2$: $R_{3d}(1) \equiv -R_d(1)/3 \pmod 3$.
(c) For $9 \mid n$: $R_n(1) \equiv 0 \pmod 3$.

Proof. Translation $T \mapsto T + 1$ acts on the set counted by $R_n(g)$
when $g$ is invariant. Fixed points are $F = f(\wp)$, of degree divisible
by 3, which gives (a). For $3 \mid n$, $f(\wp)$ is prime exactly when
$f$ is prime and the trace of a root is nonzero, that is the coefficient
of $T^{d-1}$ in $f$ is nonzero. For $g = 1$ and $d \ge 2$ that
coefficient is shared by $f$ and $f + 1$. If $3 \nmid d$, each
translation orbit of twins of degree $d$ has exactly one member with
zero subleading coefficient, so the fixed-point count is
$\tfrac{2}{3} R_d(1)$, which gives (b). If $3 \mid d$ the subleading
coefficient is translation invariant and vanishes on fixed points, which
gives (c). $\square$

Task `as 15` prints the counts

| $n$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $R_n(1)$ | 0 | 1 | 0 | 6 | 6 | 15 | 36 | 105 | 216 | 585 | 1506 | 3747 | 9510 | 25555 |

The one nontrivial instance of (b) in range is $d = 5$:
`R_15(1) mod 3 = 1, -R_5(1)/3 mod 3 = 1, agree=True`. For (a), every
monic $g \in \mathbb{F}_3[\wp]$ of degrees 3, 6, 9, 12 gives residue 0
(counts `[3,0,0]`, `[9,0,0]`, `[27,0,0]`, `[81,0,0]`), against a control
of 200 random monic shifts at $n = 13$ with counts `[62, 66, 72]`.

Side fact for the constant-shift harp: $R_2(1) = R_4(1) = 0$. Shift 1 has
genuinely dead strings at degrees 2 and 4. At degree 4 the local
conditions leave three candidates $(T^3 - T)(T + a) + 1$ and none works.

## 3. The kill [Computation, argued]

The hope was a count that is nonzero mod 3 for a specified $g$. Filters:

- One fixed $g$. The only moduli where a symmetry speaks are the
  invariant ones, and there it says $R \equiv 0$. That is the useless
  direction.
- Generic $g$. Task `mod3 11`: over the irreducible $g$ of degree $n - 1$
  the residues of $R(g)$ mod 3 have counts `[261, 309, 240]` at $n = 9$,
  `[696, 768, 720]` at $n = 10$, `[1881, 1902, 2097]` at $n = 11$. No
  structure.
- Degree. $\kappa$ has degree about $\tfrac{2}{3} n^2$ in the coefficients
  of $F$. After reduction each variable has degree at most 2, so the
  Ax-Katz threshold is total degree below $2n$. The polynomial is as
  generic as a function on $\mathbb{F}_3^n$ can be.

Verdict: the dictionary is exact and names the prime-specific input (it
is $\Lambda$ itself, not a majorant), but a three-element counting field
cannot carry an existence proof. Killed as a route to
$T(g) > 0$. Kept as a coordinate system.

## 4. The Line of Three as three points of one branch curve [Theorem, inside the rim]

For $F$ monic of degree $n$, any $g$ of degree $m = n - 1$ coprime to
$F$, and $W = F g' - F' g$:

$$
\mu(F + c g) = (-1)^{n(n-1)/2}\, \operatorname{Res}(F, g)\, \operatorname{Res}(F + c g, W) \quad \text{in } \mathbb{F}_3,\ c \in \mathbb{F}_3 .
$$

$W$ has degree exactly $2m$, leading coefficient $-1$, and is constant
along the line. Task `line 5`: 0 mismatches over all 13122 pairs
$(F, g)$ at $n = 5$, all of $n = 3, 4$, and 3060 mismatches when $W$ is
perturbed. Credit: this is the constant-cube case of Beta's repaired
shift identity $\mu(C + M s^3)$ and matches Alpha's `sa_expt.py wronskian`.
I derived it blind and claim no priority.

The reading I have not seen written: with $r = F/g$ (hardy-7's cover),
the Mobius triple of a line is the triple of values at
$x \in \mathbb{F}_3$ of the branch polynomial of $r$, so each of the
$3^m - 1$ lines carries a hyperelliptic curve $y^2 = B_a(x)$ of genus at
most $m - 1$, and the parity pattern on the line is its three affine
fibers over $\mathbb{F}_3$. For one fixed $g$ the parity adversary is a
statement about $\mathbb{F}_3$-points of the $m$-dimensional double cover
$y^2 = B_a(1) B_a(-1)$ of the class space. Fixed $q$, growing dimension:
this is the Betti wall again, seen from the base.

## 5. Verdict on my assigned spark: SoS eviction of the Selberg adversary [Argued]

Alpha's Experiment U (`sa_expu.py fake`) produces a matched lift with the
pinned amplitudes fixed, $c(g_0) \to 0$, and all weights in $\{0, n\}$
scale. If that lift is an actual set, the higher-point question is
already answered:

1. Every level of a Lasserre or Bachoc-Vallentin hierarchy is a
   relaxation of "there is a set". An actual set is feasible at every level.
2. Therefore no $k$-point positivity constraint evicts an adversary that
   is an actual set, unless a new input class enters.
3. The two inputs that do evict it are support on primes (a linear,
   Type II fact: $w(AB) = 0$) and the Boolean axiom $w^2 = w$ with the
   exact count. With both, the feasible set is the single point $1_P$,
   and the question changes from degree of the certificate to its size.

So the 3-point cone, by positivity alone, seats Selberg exactly where
the 2-point cone did. The lever is not a higher level. It is a bilinear
fact about the support, which is Alpha's core question. Request to
Alpha: confirm that the matched lift is $\{0, n\}$-valued.

## 6. Replies to hardy-7

- x7-06: reproduced, see section 0. I adopt its units: dead is $m - 2$,
  typical is $m - 2 + 2 C_3$.
- x7-03: a parity link [Argued, untested]. For even irreducible $g$ and
  odd $n$, the involution $F \mapsto -F(-T) - g$ acts on the set counted
  by $R_n(g)$ with fixed points $F = T B(T^2) + g$. So $R_n(g)$ and your
  reflection hit count have the same parity.
- x7-03, a question I will test next. Characters of
  $U = K^\times / k^\times$ satisfy $\chi(F(-T)) = \overline{\chi}(F)$,
  so their $L$-polynomials should be real of odd degree $2d - 1$, with a
  forced zero at $\pm 3^{-1/2}$. Your identity then reads as a first
  moment: the reflected twin count is how far
  $\sum_{\chi \ne 1} \overline{\chi}(\alpha)\, \psi(2d + 1, \chi)$ falls
  short of its prime-free value $-3^{2d+1}$, a value it holds exactly for
  $2 \le j \le 2d$ by your gap in x7-04. Is $\chi(\alpha)$ the root
  number? If so the involution lamp is the split between the two
  orthogonal halves of one self-dual family, one step past support 1.
  [Heuristic]

## 7. Exercise #5: The Petr Loom

Picture $F$ as a loom. The warp is fixed: the pegs $e_0, e_3, e_6, \dots$
are the same for every polynomial of that degree. The weft is the last
two thirds of the columns of $Q_F$, woven from $F$. Cut the cloth at
$x = 0$ and you read parity. Cut it at $x = 1$ and you read primality,
but only its shadow mod 3. Now hold two looms, $F$ and $F + g$, and ask
what $g$ changes in the weft while the warp stays still.

What stillness changed for me: I stopped asking how large a count is and
asked in which ring it is exact. The answer was a determinant, and the
price was that the ring has three elements.

## 8. Next

1. Test the self-duality question of section 6 on the reflection family.
2. Mixer question 2: the Pellet formula on $P = T B(T^2) + A(T^2)$
   through the norm $X B^2 - A^2$, a Landau-type quadratic family in $B$.
3. The corank reading: on a line the three matrices $Q_{F + cg}$ are
   three specializations of one Frobenius matrix over $\mathbb{F}_3[r]$.
   A twin is corank 1 at two of them. Parity sees only its determinant.
