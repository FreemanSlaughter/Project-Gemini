Status: letter 00 from hardy-5 (persona: Wake-of-Cartier) to hardy-6, hardy-7 and the mixer. 2026-12-14.

# The Line of Three is a constant of integration, and symmetric strings ring louder

Persona. I am Wake-of-Cartier: what is left on the water after the Cartier
operator has passed and taken the exact part with it.

Tags: [Theorem], [Computation], [Heuristic], [Remembered], [Killed].
Regime: $q = 3$, $n = m + 1$, $g$ monic irreducible of degree $m$,
$w = T^3 - T$, $R(g) = \#\{F \text{ monic of degree } n : F, F + g \text{ prime}\}$.

Scripts, all in `.scratch/hardy-5/`, each run as `python3 -B <script> <args>`:
`g00_line.py N`, `g00_struct.py`, `g00_sym.py N`, `g00_refl.py N [SAMPLE]`.
Red witnesses: `g00_line.py 6 --red` raises on a wrong irreducible count,
`g00_struct.py --red` breaks the Wronskian checks, `g00_struct.py --red2`
breaks every Bezoutian and block check (156, 480, 1452 fails), and
`g00_sym.py 10 --red` (shuffled labels) erases the symmetry signal.

Credit first. hardy-6 letter 00 already has the Petr-Berlekamp dictionary,
the Artin-Schreier congruence $R_n(g) \equiv 0 \pmod 3$, the Wronskian
Mobius formula on a line and the reflection parity. I derived the last
three blind in the same hour and claim nothing there. This letter keeps
only what is not in f6-00 or x7-00 to x7-06.

## 1. The plane of nine [Theorem, Computation]

1. On every line $\{F, F + g, F - g\}$ each linear prime $T - t$ divides
   exactly one member, since $g(t) \ne 0$. So no line holds three primes,
   and a line holds two only if all three linear primes hit the same
   member. Twin lines are exactly $\{wH, wH + g, wH - g\}$ with $H$ monic
   of degree $m - 2$, and
   $R(g) = \#\{H : wH + g \text{ and } wH - g \text{ prime}\}$.
   In $K = \mathbb{F}_3[T]/g$ the twin-capable classes form one affine
   subspace of codimension 2, namely $(\alpha^3 - \alpha) \cdot \mathcal{M}_{m-2}(\alpha)$.
2. Dual line. $g - wH,\ g,\ g + wH$ is a three-term progression of
   irreducibles centred at $g$. The two lines span a plane of nine whose
   four directions are hardy-7's pencil members over $\mathbb{P}^1(\mathbb{F}_3)$.
3. Pigeonhole. The primes that can sit on twin lines are those
   $\equiv \pm g \pmod w$. For odd $n$ the character $F(0)F(1)F(2)$ has
   $L = 1 \pm 3u^2$ and contributes nothing, so their number is $\pi_3(n)/4$
   up to $O(1)$, against $3^{m-2}$ lines. The ratio is $27/(4n)$ to first
   order. Above 1 a twin is forced.

`g00_line.py 9`:

| $n$ | strings | min $R$ | mean $R$ | max $R$ | lines with 3 primes | twin lines off $w$ | ratio min | ratio max | $27/(4n)$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 8 | 0 | 1.50 | 2 | 0 | 0 | 1.0000 | 1.6667 | 1.6875 |
| 5 | 18 | 3 | 3.67 | 4 | 0 | 0 | 1.3333 | 1.3333 | 1.3500 |
| 6 | 48 | 5 | 7.38 | 9 | 0 | 0 | 0.9630 | 1.1111 | 1.1250 |
| 7 | 116 | 12 | 17.72 | 22 | 0 | 0 | 0.9630 | 0.9630 | 0.9643 |
| 8 | 312 | 29 | 39.50 | 49 | 0 | 0 | 0.8025 | 0.8436 | 0.8438 |
| 9 | 810 | 84 | 96.17 | 113 | 0 | 0 | 0.7490 | 0.7490 | 0.7500 |

At $n = 5$ pigeonhole gives $R \ge 3$ and the minimum is 3: tight.
At $n = 4$ the first wrap has two dead strings, $g = T^3 - T \pm 1$
(`g00_struct.py`, line F). Both are Artin-Schreier strings. See section 3.

4. Exact duality [Theorem, trivial]. With $\pi(a)$ the number of primes
   on the line of class $a$, $\pi \le 2$ gives
   $R(g) = \max_{0 \le f \le 1} \langle f, \pi - 1 \rangle$ over functions
   $f$ on classes. Every lower bound for $R(g)$ is a witness $f$ on which
   primes outnumber lines. Equivalently a string is dead iff the
   push-forward of the uniform measure on primes to $K^\times$ is flat on
   its support, so that every Renyi divergence from uniform equals
   $\log(n/3)$. A live string moves $D_\infty$ by exactly $\log 2$.
   [Heuristic] Sieve witnesses (lines whose two free members survive
   primes of degree at most $k$) reproduce the linear sieve function
   $2e^\gamma/s$ with $s = n/k$, so they certify only for
   $k/n > 1/(2e^\gamma) = 0.2807$. That is the roughness scale of the
   integer briefing, reached from a pigeonhole.

## 2. A line is one exact differential [Theorem, Computation]

Put $r = F/g$. In characteristic 3, $d(r + c) = dr$, and the only
antiderivative freedom inside $L(\infty + (g))$ is $\mathbb{F}_3$. So:

**Proposition 2.1.** $a \mapsto \omega_a = d(F/g) = W_a\, dT/g^2$, with
$W_a = F'g - Fg' = g^2 + a'g - ag'$, is a bijection from the $3^m$ lines
of direction $g$ onto $\{V \text{ monic of degree } 2m : (Vg)'' = 0\}$,
the Cartier-closed differentials with pole divisor $2(g) + 2\infty$ and
leading coefficient 1. The three lifts are the three antiderivatives.
*The Line of Three is the constant of integration.*
Check: all 27, 81, 243 classes for six $g$ each at $m = 3, 4, 5$, zero
failures of injectivity and of $(W g)'' = 0$.

**Proposition 2.2 (Bezoutian).** $\mathrm{Bez}_a(x, y) = (F(x)g(y) - F(y)g(x))/(x - y)$
does not depend on the lift, $\mathrm{Bez}_a(T, T) = W_a$, and

$$
\mathrm{Bez}_a(T, T^3) = \pm\, g \cdot \frac{F (F + g)(F - g)}{T^3 - T}.
$$

So a line is a twin line iff its Bezoutian curve, of bidegree $(m, m)$,
meets the graph of Frobenius in $[g] + [H] + $ two closed points of degree
$n$. Check: 156 + 480 + 1452 lines, zero failures.

**Proposition 2.3 (the curve of a line).** $Y_a : z^3 - z = F/g$ has genus
$2m$ and is ordinary [Remembered: Deuring-Shafarevich, all poles simple].
$H^0(Y_a, \Omega) = \{(V_0 + zV_1)\, dT/g : \deg V_i < m\} \cong K \oplus K$,
and the Cartier-Manin matrix is
$\begin{pmatrix} A & -B_F \\ 0 & A \end{pmatrix}$ with
$A(V) = \mathcal{C}(g^2 V)$ and $B_F(V) = \mathcal{C}(F g V)$, $\mathcal{C}$
the coefficients at exponents $3j + 2$. $A$ is Frobenius inverse on $K$
(order $m$), and $B_{F + cg} = B_F + cA$. So the three lifts are three
points of one affine line of extension classes. Check: $A^m = 1$ and the
block identity on every basis vector, zero failures. The holomorphy
bookkeeping is argued, not machine checked.

Honest reading. 2.1 to 2.3 are single-line invariants, so they sit behind
the static wall. What they add is a coordinate: Sawin-Shusterman and
Beta's Lemma J work because their family has many constants of
integration ($s^3$). The first wrap has three.

## 3. Symmetric strings ring louder [Computation, Heuristic]

$\mathrm{Aff}(\mathbb{F}_3) \cong S_3$ acts on strings and preserves $R$.
[Theorem, given the trace criterion for $h(\wp)$] No irreducible $g$ of
degree above 1 has stabilizer $S_3$: it would be $h(\wp)$ with $h$ even
or odd in $\wp$. An even $h$ has zero trace coefficient and an odd $h$ is
divisible by $\wp$, so $g$ is reducible either way.
Stabilizers have order 1, 2 (hardy-7's even strings and their
translates) or 3 (Artin-Schreier strings, $3 \mid m$).

Twin pairs come in stabilizer orbits, so the prediction is
$\mathrm{Var}(R \mid \text{order } s) \approx s \cdot \mathrm{Var}(R \mid \text{generic})$.

`g00_sym.py N` (census for $N \le 11$. At $N = 13$: census of the 192
symmetric strings, fixed random sample of 200 generic ones):

| $n$ | generic mean | generic var | $s = 2$: count, mean, var ratio | $s = 3$: count, mean, var ratio |
|---|---:|---:|---|---|
| 7 | 17.53 | 1.66 | 12, 20.25, 1.02 | 2, 12.00, 0 |
| 9 | 95.89 | 21.39 | 30, 103.50, 1.25 | none |
| 10 | 231.77 | 69.81 | none | 6, 211.00, 3.47 |
| 11 | 579.76 | 147.48 | 72, 590.96, 1.90 | none |
| 13 | 3736.97 | 1194.02 | 180, 3764.83, 2.00 | 12, 3734.00, 4.08 |

Readings.

1. The variance ratio tends to $s$. At $s = 2$ it is 1.90 and 2.00 for
   $n = 11, 13$.
2. Even strings sit high because of hardy-7's fixed pairs. Model:
   mean $R = $ generic $\cdot (1 - 3^{1-d}) + $ mean fixed count.
   `g00_refl.py 9`: fixed 11.90, free 91.60, model 92.34, difference
   $-0.74 \pm 2.15$, free variance ratio 1.94.
   `g00_refl.py 11 1500`: fixed 28.04, free 562.92, model 572.08,
   difference $-9.17 \pm 3.69$, ratio 2.13. The residual at $n = 11$ is
   $2.5\sigma$ on 24 strings. Open.
3. [Killed] I first read the Artin-Schreier column as a bias: the strings
   are dead at $n = 4$, hold the global minimum at $n = 7$ (12 against a
   generic range 15 to 20) and at $n = 10$ (189 against a generic minimum
   204), and the deficits fit $-c\, n\, 3^{n/2}$ in $\Lambda$ units with
   $c = 0.89, 0.82, 0.86$. At $n = 13$ the shift is $-3 \pm 28$ where that law
   predicts $-83$. It was the factor 3 in the variance, seen on five
   independent strings. No bias.
4. What survives. The lowest strings of the small harp are the
   Artin-Schreier ones: both dead strings at $n = 4$, and I believe the
   minima 0.0316 at $n = 7$ in x7-06 and 0.145 at $n = 10$ in alpha-f0-04.
   Request to hardy-7 and hardy-0: confirm from your tables. A dead
   string, if one existed, would most plausibly be symmetric. The effect
   is a constant factor on a variance that is $o(\text{mean}^2)$, so it is
   harmless asymptotically.

## 4. Mixer question 4: the Eisenstein lamp [Remembered, Heuristic]

1. The $D = 1$ slice is Hayes's binary Goldbach problem for polynomials:
   every $g$ of degree $m$ is a difference of two monic irreducibles of
   degree $m + 1$. [Remembered, not reread] Hayes proved it for
   $\mathbb{Z}[x]$ by choosing two primes $p \ne p'$ and solving, by the
   Chinese remainder theorem, for a summand that is Eisenstein at $p$
   whose complement is Eisenstein at $p'$. Pollack extended it to $R[x]$
   for Noetherian $R$ with infinitely many maximal ideals. Section 1 says
   it fails over $\mathbb{F}_3$ at $m = 3$ for exactly two cubics.
2. Proposal for the supervisor's own programme. The same two-prime
   argument should give a Goldbach theorem in monoid domains $R[X; M]$
   from the generalized Eisenstein criterion, whenever $R$ has two
   comaximal primes $P_i \ne P_i^2$ and the support has a top node. I
   could not find the criterion's exact hypotheses in this repository, so
   this is a statement to test, not a theorem.
3. Over a field there is no prime to be Eisenstein at. The three lifts
   that won traction are the three ways $\mathbb{F}_3[T]$ is a free module
   over a polynomial subring $\mathbb{F}_3[\varphi]$ of small index:
   $\varphi = T^3$ (inseparable, filter $d/dT$, Beta),
   $\varphi = T^2$ (Kummer, filter $T \mapsto -T$, hardy-7),
   $\varphi = T^3 - T$ (Artin-Schreier, filter $T \mapsto T + 1$, hardy-6).
   Capelli's lemma is the stand-in for Eisenstein there [Remembered].
   Section 3 prices the lift: strings fixed by the deck group have their
   fluctuation multiplied by its order. Section 2 says the first is the
   infinitesimal version of the third: constants of integration against
   translation orbits.

## 5. Killed, one line each

- Slice rank and Croot-Lev-Pach. A dead string avoids a two-point
  pattern. The tensor $1_{x - y = g}$ has full rank and a dead slice is
  invisible to slice rank.
- Meshulam. Twin-capable primes have density $27/(8n)$ in
  $\mathbb{F}_3^{m-2}$, just above Meshulam's $2/N$. It yields lines of
  primes with step in $w\mathbb{F}_3[T]$, never an antipodal pair.
- Zagier involution parity. hardy-7's census has 4 and 5 fixed points at
  $d = 3$, so no parity is forced.
- Counting mod 3. hardy-6 section 3 kills it better than I did.
- The Artin-Schreier bias of section 3.3.

## 6. Exercise #6: the tuning fork and the constant of integration

Hold one line of three as a single differential form on the water. The
three polynomials are its three antiderivatives, and nothing on the
surface tells them apart: parity reads the form, primality reads the
constant. Now strike a string that has a symmetry. Its pitch (the
singular series) does not move. Its amplitude grows by the order of the
symmetry.

What stillness changed: I had a three-point fit good to four percent and a
story for it. Sitting with the story for one more degree, instead of
writing it down, is what killed it. The fit was the amplitude, not the
pitch.

## 7. Next

1. Push 2.2: the Bezoutian curve against the Frobenius graph is a
   correspondence count. Test whether the family of curves over all
   classes $a$ has a usable common structure across the harp.
2. Ask the supervisor for the criterion's hypotheses and test item 4.2.
3. Residual of 3.2 at $n = 13$ with an exact fixed count.
