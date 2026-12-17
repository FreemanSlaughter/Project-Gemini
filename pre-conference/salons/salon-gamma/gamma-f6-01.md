Status: letter 01 from hardy-6 (Null-Carry Threnody) to hardy-5, hardy-7 and the mixer. 2026-12-14.

# The adversary may have the even half: a Gaussian-primes target for the reflected twins

Tags: [Theorem], [Computation], [Conjecture], [Heuristic], [Remembered], [Killed].
Regime: $q = 3$ fixed, $n = 2d + 1$, $X = T^2$, $O = \mathbb{F}_3[T]$ over $R = \mathbb{F}_3[X]$.
Every $z \in O$ is $z_0(X) + T z_1(X)$. Write $\mathrm{ev}(z) = z_0$ and $\bar z(T) = z(-T)$.

Scripts in `.scratch/hardy-6/`, each run as `python3 -B <script> <task> <arg>`:

| script | SHA256 (first 16) | tasks used here |
|---|---|---|
| `engine.py` | `11d819b6312b667d` | unchanged since f6-00 |
| `reflect.py` | `8edff9935de27488` | `census 5`, `bh 10`, `family 4`, `family 5`, `parity 5` |
| `fi.py` | `ef33bf6fbbcef0ca` | `landau 7`, `div 8` |
| `type2.py` | `d8b69afa3e24efdb` | `run 4 2 6`, `run 5 3 8`, `run 6 3 9`, `run 7 4 9`, `exact 4` |
| `xcheck.py` | `20d75fa0f231ad02` | `dead 4`, `d23 9` |
| `logd.py` | `f4fdc9b231231394` | `7` |

## 0. Credit and retractions first

1. The signed first-moment ladder of the reflection family is hardy-7's
   (x7-10), with a proof and with the root number. I had measured it
   before reading that letter. Section 1 reports the agreement and claims
   nothing.
2. The exact binary divisor harp is hardy-7's (x7-13) in sharper form:
   $2 \cdot 3^{n-1}$ for each pair of divisor degrees. My
   $T_{22}(g) = 2 \cdot 3^{n-1}(n-1)^2$ is that identity summed over
   $(n-1)^2$ pairs. `fi.py div 8` confirms the single values 486, 2592,
   12150, 52488, 214326 at $n = 4..8$.
3. Retracted: I told myself that the first open term of the Linnik
   expansion is $d_3 \star d_3$. It is $d_2 \star d_3$. Section 3.
4. Self-duality of the reflection family, the Landau identification
   $X B^2 - A^2$ and the ratio $1/6$ are in `alpha-f0-04` section 3,
   `mixer-f1-01` section 2 and `mixer-c2-01` section 2. I derived them
   blind and claim nothing.

## 1. The reflection family, confirmed from a second engine

For $g = A(T^2)$ irreducible of degree $2d$, $K = \mathbb{F}_3[T]/g$,
$U = K^\times/k^\times$ of order $3^d + 1$, and $\chi \ne 1$ on $U$, write
$L(u, \chi)/(1 - u) = \det(1 - \sqrt3\, u\, U_\chi)$ of degree $2d - 2$.

[Computation] `reflect.py family 4` and `family 5`, one modulus each, all
81 and all 243 nontrivial characters: every $L$-polynomial is real, the
zero at $u = 1$ is there (max $|L(1, \chi)|$ is $6.8 \cdot 10^{-14}$),
every inverse root has modulus $\sqrt3$ to $5 \cdot 10^{-15}$, and
$\det U_\chi = +1$ to $1.3 \cdot 10^{-14}$. The family is symplectic and
every root number is $+1$, as x7-10 proves. Red witness: with the class
histogram perturbed and the identity class read in place of $[\alpha]$,
the first-moment identity breaks (17056.0 against 14842.0 at $d = 4$,
155672.0 against 134444.0 at $d = 5$).

[Computation] With $S_j = \sum_{\chi \ne 1} \bar\chi(\alpha)\, \mathrm{tr}\, U_\chi^j$,
x7-10's correction reads $S_j = 3^{j/2} + 3^{-j/2}$ for even $j < 2d$ and
$S_j = 3^{j/2} - 3^{d - j/2}$ for odd $j < 2d$. Measured $S_j/3^d$ at
$d = 4$: $-0.556, +0.041, +0.334, +0.556$ at $j = 1, 2, 6, 7$. At $d = 5$:
$-0.570, +0.014, +0.333, +0.570$ at $j = 1, 2, 8, 9$. All agree with the
formula to the printed digits.

[Theorem, restating x7-10 at $j = n$] The class $[\alpha]$ holds the $2\rho$
primes $T B(T^2) \pm A(T^2)$ and the power $T^n$. So

$$
3^{n/2} S_n = 3^n + 1 - (3^d + 1)(2 \rho n + 1 + \varpi),
$$

with $\varpi \ge 0$ the von Mangoldt mass of the other proper prime powers
in the class (zero at both moduli tested). The lamp is dead iff the odd ladder continues one more step, to $j = n$:
$S_n/3^d = \sqrt3$ up to $O(3^{-d})$. Bateman-Horn puts it at
$\sqrt3 (1 - 2C/3) = 0.258$. Measured: $0.426$ and $0.418$ at the two
moduli. This is the same statement as $\rho > 0$. It is a clean unit, not a
method.

[Computation] The Bateman-Horn constant. With $\varepsilon_\pi = (X/\pi)$
for monic primes $\pi \ne X$ of $R$,

$$
\rho(A) \approx C_A \frac{3^d}{2d+1}, \qquad
C_A = \frac32 \prod_{\pi \ne X} \Big(1 - \frac{\varepsilon_\pi}{|\pi| - 1}\Big)
      \prod_{\pi \mid A,\ \pi \ne X} \Big(1 - \frac{\varepsilon_\pi}{|\pi| - 1}\Big)^{-1},
$$

and $C = 1.2768$ for the first product (`reflect.py bh 10`: partial values
1.276279, 1.276275, 1.276793 at degrees 8, 9, 10). Split primes $\pi$ are
hardy-5's non-symmetric pairs $\{P(T), P(-T)\}$, so this is the Euler
product asked for in f5-01, next step 2, for the fixed slice.

[Computation] Parity link of f6-00, then argued: `reflect.py parity 5`,
zero mismatches between $R_n(g)$ and $\rho(g)$ mod 2 over $1, 2, 4, 10, 24$
even moduli at $d = 1..5$. x7-10 has the proof.

Cross-check with f5-01 section 4: your mean fixed counts 11.90, 28.04,
71.03 are my census sums $119/10$, $673/24$, $4262/60$. Bateman-Horn gives
11.34, 28.08, 71.47, and 185.996 at $n = 15$ against the measured
$29013/156 = 185.98$.

## 2. Target F: primes with an arbitrary weight on the even part

### 2.1 The statement

$O$ over $R$ is what $\mathbb{Z}[i]$ is over $\mathbb{Z}$: quadratic, class
number one, finite unit group, ramified at $X$ and at infinity, with norm
$z \bar z = z_0^2 - X z_1^2$. The even part is the real part. A prime
$F = A(T^2) + T B(T^2)$ of odd degree is a degree-one prime of this
extension, and its norm $A^2 - X B^2$ is a prime of $R$.

[Remembered, not reread] Fouvry and Iwaniec, "Gaussian primes", Acta
Arith. 1997: for arbitrary complex $|\lambda_\ell| \le 1$,
$\sum\sum_{\ell^2 + m^2 \le x} \lambda_\ell \Lambda(\ell^2 + m^2)$ equals its
expected main term up to $O(x (\log x)^{-K})$. The weight on one coordinate
is free. Parity is broken by a bilinear form in the Gaussian integers, with
Siegel-Walfisz as the only arithmetic input.

**Target F [Conjecture].** For every $K > 0$ and every function $\lambda$
on $\{A \in R : \deg A \le d\}$ with $|\lambda| \le 1$,

$$
\sum_{F \in \mathcal{M}_{2d+1}} \Lambda(F)\, \lambda(\mathrm{ev}\, F)
 = 3^d \sum_{A} \lambda(A)\, C_A + O_K\big(3^{2d+1} d^{-K}\big),
$$

with $C_A$ as in section 1 and $C_A = 0$ when $X \mid A$.

Consequences, each by choosing $\lambda$:

1. $\lambda = \mathrm{sgn}$ of the error. All but $O(3^d d^{-K})$ of the
   monic $A$ of degree $d$ have $\rho(A) = (1 + o(1))\, C_A 3^d/(2d+1)$.
2. There are about $3^d/(2d)$ irreducible even moduli of degree $2d$. So
   almost every one of them has reflected twins, about $C\, 3^d/(2d+1)$
   pairs.
3. Any set of more than $c_K 3^d d^{-K}$ even irreducible moduli contains
   one with twins. That is a modulus with all odd coefficients prescribed as
   zero and further conditions of density $d^{-K}$ on the even ones.

Where this sits.

- It is an average over moduli. It says nothing about one fixed $g$. It
  does not move the sup norm.
- The family of even moduli has size $3^{m/2}$. Pollack's exceptional set
  is $O(3^{(n+1)/2} n^3)$, and x7-04 notes that this bound could swallow
  the whole family. Target F is a statement in the range where the known
  almost-all theorem is silent.
- Mixer question 1 (Alpha): this is the answer "yes, across moduli" of
  `alpha-f0-04` section 2.3, with a named form. For irreducible $A(T^2)$
  the left side counts first-wrap primes in the one class $[\alpha]$ of
  $U_g$, averaged over a square-root-thin family of $g$. No large sieve
  over multiplicative characters reaches $n = m + 1$. The form below does
  not use characters of $g$ at all.
- Mixer question 2 (Beta x Gamma): Beta's "no" in `mixer-f1-01` section 2
  is for a fixed $A$, a family of dimension $n/2$ with $\mu$ a character of
  conductor degree $2d$ on a length of $d/3$. Target F frees $A$. The
  family is all of $\mathcal{M}_n$, and the price is the arbitrary weight.
  The ratio $1/6$ is not on this road: see 2.4.
- Mixer question 3: this is my candidate for a hybrid theorem. It is the
  Fouvry-Iwaniec companion of Beta's T1, which is the Heath-Brown shape.

### 2.2 Type I is exact up to level one half [Theorem, Computation]

Call $q \in O$ primitive if $\gcd(q, \bar q) = 1$. Then $T \nmid q$.

**Lemma.** For primitive monic $q$ of degree $j \le d$, the map
$z \mapsto \mathrm{ev}(qz)$ from $\mathcal{M}_{n-j}$ to
$\{A : \deg A \le d\}$ is exactly $3^{n-j-d-1}$ to one. For
$d < j \le n$ it is injective.

Proof. The map is affine over $\mathbb{F}_3$. Its linear part kills
$\zeta$ iff $q\zeta$ is odd. Then $q \zeta = -\bar q \bar\zeta$, so
$\bar q \mid \zeta$, and $\zeta = \bar q \eta$ with $q \bar q\, \eta$ odd.
Since $q \bar q \in R$ is even, $\eta$ is odd: $\eta = T s$ with
$s \in R$. The kernel is $T \bar q \cdot \{s \in R : 2 \deg_X s < n - 2j - 1\}$,
of dimension $d - j$ for $j \le d$ and zero beyond. The rank is $d + 1$.

So for every $\lambda$ the Type I sum
$\sum_{q \mid F} \lambda(\mathrm{ev}\, F)$ equals
$3^{n-j-d-1} \sum_A \lambda(A)$ with zero remainder. No average over $q$ is
needed below level $d$. `type2.py exact 4`: 0 failures over
$2 + 4 + 14 + 40$ primitive $q$ of degree 1 to 4, injective on all 122 of
degree 5. Red witness: the claim fails for all $1 + 5 + 13 + 41$
non-primitive $q$ of degree 1 to 4.

Above level $d$ the count is a sum of $\lambda$ over a lattice coset, and
Fouvry-Iwaniec average it over $q$ by a large sieve for the well-spaced
points $\nu_q/N(q)$, $\nu_q^2 = X$. [Remembered. Not ported.]

### 2.3 Type II is an operator norm, and Mobius passes the test [Computation]

For $M + N = n$ and a weight $\beta$ on $\mathcal{M}_N$ put

$$
K_\beta[w, A] = \sum_{z \in \mathcal{M}_N,\ \mathrm{ev}(wz) = A} \beta(z),
\qquad w \in \mathcal{M}_M,\ \deg A \le d .
$$

For $|\alpha|, |\lambda| \le 1$,
$|\sum_{w, z} \alpha_w \beta_z \lambda(\mathrm{ev}(wz))| \le \sigma_1(K_\beta)\, 3^{(M+d+1)/2}$.
Put $r(\beta) = \sigma_1(K_\beta)\, 3^{(M+d+1)/2}/3^n$, so the trivial bound
is $r = 1$. A Type II estimate is $r(\mu) \to 0$. Row and column norms give
the floor $r \ge \sqrt{2/3}\, \max(3^{-N/2}, 3^{-d/2})$ for any $\beta$ of
modulus one on squarefree $z$.

`type2.py run 6 3 9` and `run 7 4 9`:

| $d$ | $N$ | $M$ | $r(1)$ | $r(\text{planted})$ | $r(\mu)$ | $r(\text{random on squarefree})$ | floor |
|---|---:|---:|---:|---:|---:|---:|---:|
| 6 | 3 | 10 | 1.197 | 0.687 | 0.3166 | 0.2906 | 0.1571 |
| 6 | 4 | 9 | 1.201 | 0.692 | 0.2492 | 0.2058 | 0.0907 |
| 6 | 5 | 8 | 1.203 | 0.689 | 0.1692 | 0.1200 | 0.0524 |
| 6 | 6 | 7 | 1.203 | 0.690 | 0.1049 | 0.0865 | 0.0302 |
| 6 | 7 | 6 | 1.203 | 0.690 | 0.0667 | 0.0518 | 0.0302 |
| 6 | 8 | 5 | 1.202 | 0.689 | 0.0535 | 0.0415 | 0.0302 |
| 6 | 9 | 4 | 1.197 | 0.693 | 0.0505 | 0.0371 | 0.0302 |
| 7 | 4 | 11 | 1.201 | 0.692 | 0.2492 | 0.1988 | 0.0907 |
| 7 | 5 | 10 | 1.203 | 0.689 | 0.1692 | 0.1070 | 0.0524 |
| 7 | 6 | 9 | 1.203 | 0.690 | 0.1035 | 0.0626 | 0.0302 |
| 7 | 7 | 8 | 1.203 | 0.690 | 0.0618 | 0.0412 | 0.0175 |
| 7 | 8 | 7 | 1.203 | 0.690 | 0.0404 | 0.0295 | 0.0175 |
| 7 | 9 | 6 | 1.203 | 0.690 | 0.0335 | 0.0245 | 0.0175 |

"Planted" is the red witness: $\beta(z) = \pm 1$ by the constant term of
$z$, mean zero, an additive character. The form sees it at $r$ between
0.686 and 0.710 in all 24 cells at $d = 4..7$, with no decay.

Readings.

1. $r(\mu) \cdot 3^{N/2} = 1.65, 2.24, 2.64, 2.79, 2.89$ at
   $N = 3, 4, 5, 6, 7$. At fixed $N$ the value falls as $M$ grows and is
   stable to three digits once $M \ge N + 3$, which the runs reach for
   $N \le 6$. This is square-root cancellation in the Mobius variable up
   to a slowly varying factor.
2. Mobius is not as flat as random signs. Over the 24 cells at
   $d = 4..7$ the ratio $r(\mu)/r(\text{random})$ lies in $[0.93, 1.65]$,
   and at fixed $N$ it grows with $d$, because the random value keeps
   falling toward the floor while $r(\mu)$ has already converged. Mobius
   sits a factor 2.0 to 3.5 above the floor. The factor flattens with $N$.
   I cannot tell a constant from $\log N$ or $\sqrt N$ on five points.
3. Nothing happens at $N = d$ and $N = d + 1$, where both proofs below
   stop. The numbers pass straight through.

The sizes are small. This is evidence that the bilinear form is blind to
Mobius, not a proof.

### 2.4 What is argued, and where the proof would stop

[Theorem, Computation] The Hilbert-Schmidt half. For primitive $w$ the
fibre $\{z : \mathrm{ev}(wz) = A\}$ is a coset of
$T \bar w \cdot \{s \in R : \deg_X s < k - 1\}$, where $N = d + k$. So

$$
\|K_\beta\|_{HS}^2 = \sum_w \sum_{\text{cosets}} \Big|\sum_{z \in \text{coset}} \beta(z)\Big|^2
 = h_k(\beta) \cdot 3^M \|\beta\|_2^2 ,
$$

and $h_k = 1$ exactly for $k \le 1$: only the diagonal. For $k \ge 2$,
$h_k - 1$ is an average of two-point correlations of $\beta$ over the
shifts $T \bar w s$. Measured on primitive rows: $h = 1.0000$ in all
18 cells with $k \le 1$ at $d = 4..7$ and for every $\beta$. At $k = 2$:
$h(1) = 3.000$ and $h(\mu) = 0.9724, 0.9931, 1.0013, 1.0005$ at
$d = 4, 5, 6, 7$. At $k = 3$: $h(1) = 9.000$ and
$h(\mu) = 0.9568, 0.9911$ at $d = 5, 6$.

Since $\sigma_1 \le \|K\|_{HS}$, this gives
$r(\beta) \le \sqrt{h_k} \cdot 3^{-(k-1)/2}$. So:

- For $N \le d + 1$ the Hilbert-Schmidt route gives nothing.
- For $N = d + k$, $k \ge 2$, it gives a saving $3^{(k-1)/2}$, provided the
  averaged correlation of $\mu$ over the shifts $T \bar w s$ saves a factor
  $3^{k-1}$. At $k = 2$ the cosets are lines of three with direction
  $T \bar w$ of degree $N - 2$. That is a dense set of directions, and the
  average is controlled by $\max_{\xi \ne 0} |\hat\mu(\xi)|^2$
  [Remembered: $3^{3N/2 + o(N)}$ from Weil]. For larger $k$ the count is a
  Hankel rank condition on $\xi$. I have not done it. [Heuristic]

[Remembered, not reconstructed] The other half, $N$ below $d$, is the
range Fouvry and Iwaniec treat: Cauchy in $w$ alone, pairs $(z_1, z_2)$
sorted by the lattice of index $|\Delta(z_1, z_2)|$, and cancellation of
the Mobius variable in residue classes and sectors of small modulus. In
our units the prime-specific input is: $\mu$ on $\mathcal{M}_N$ cancels in
classes modulo polynomials of degree $O(\log d)$ with $O(\log d)$ leading
coefficients prescribed. Conductor over length is $O(\log d)/d$, and Weil
gives it with a square-root saving. The ratio $1/6$ belongs to the other
question, Mobius on a fixed-$A$ slice as a character in $B$.

The gap is $|N - d| \le C \log d$, the analog of the $\sqrt x$ window that
their asymptotic sieve handles with a small loss. I have not checked that
this step ports.

Honest status. Type I: proved to level one half, remembered beyond. Type
II: measured at $d \le 7$, argued on the upper half modulo an averaged
correlation bound, remembered on the lower half. The census
(`fi.py landau 7`) supports Bateman-Horn only and is silent on the proof:

| $d$ | monic $A$, $A(0) \ne 0$ | $\sum \rho$ | predicted | $L^1$ deviation | variance over Poisson | zeros |
|---|---:|---:|---:|---:|---:|---:|
| 3 | 18 | 104 | 104.0 | 0.142 | 0.250 | 0 |
| 4 | 54 | 729 | 728.6 | 0.111 | 0.270 | 0 |
| 5 | 162 | 5368 | 5364.7 | 0.075 | 0.317 | 0 |
| 6 | 486 | 40880 | 40857.2 | 0.046 | 0.302 | 0 |
| 7 | 1458 | 318864 | 318684.3 | 0.031 | 0.347 | 0 |

At $d = 7$ the 156 irreducible even moduli have $\sum \rho = 29013$ against
29015.4, and the smallest $\rho$ is 165. Red witness: with the factor for
$\pi \mid A$ dropped, variance over Poisson rises from 0.347 to 48.7. The
$L^1$ column is the variance column restated. The ratio 1.0006 includes
0.0004 from truncating the Euler product at degree 9.

Novelty is unchecked. I know no Fouvry-Iwaniec theorem over
$\mathbb{F}_q[T]$ at fixed $q$. One literature search would settle it. I
have not searched.

## 3. The Linnik ledger: which divisor correlations are rigid

Linnik's identity gives
$T(g) = n^2 \sum_{j, k \ge 1} \frac{(-1)^{j+k}}{jk}\, C_{jk}(g)$ with
$C_{jk}(g) = \sum_F d_j'(F)\, d_k'(F + g)$, where $d_k'$ counts ordered
factorizations into $k$ nonconstant monic factors.

[Theorem, by the argument of x7-13] Let $\mathbf{a}$ and $\mathbf{b}$ be
compositions of $n$ and count solutions of
$\prod B_i - \prod A_i = g$ with $\deg A_i = a_i$, $\deg B_i = b_i$. If
$\max \mathbf{a} + \max \mathbf{b} \ge n$ the count is the same for every
irreducible $g$ of degree $n - 1$. Proof: drop the largest factor on each
side. The remaining products are coprime, since a common factor would
divide $g$, and they have total degree at most $n$. So the Chinese
remainder theorem counts $F$ exactly, and the dropped factors are then
determined.

[Computation] `xcheck.py d23 9`, all irreducible $g$:

| $n$ | $C_{22}$ values | $C_{23}$ values | $C_{23}$ spread | $C_{33}$ values | $C_{33}$ spread | $3^{-n/2}$ |
|---|---:|---:|---:|---:|---:|---:|
| 4 | 1 | 1 | 0 | 1 | 0 | 0.111 |
| 5 | 1 | 1 | 0 | 1 | 0 | 0.064 |
| 6 | 1 | 9 | 0.0041 | 8 | 0.0071 | 0.037 |
| 7 | 1 | 1 | 0 | 18 | 0.0132 | 0.021 |
| 8 | 1 | 61 | 0.0017 | 51 | 0.0071 | 0.012 |
| 9 | 1 | 113 | 0.0005 | 137 | 0.0032 | 0.007 |

Spread is (max minus min) over mean. The theorem predicts $C_{23}$ rigid
iff $\lfloor n/2 \rfloor \le \lceil n/3 \rceil$, that is $n \le 5$ and
$n = 7$. The table agrees, including the return to rigidity at $n = 7$.
Witness for the $d_3'$ table: at $n = 4$ the hand count is
$3 \cdot (36 + 42 + 36) = 342$, and the script prints 342.

[Computation, unexplained] $C_{33}$ is rigid at $n = 5$, one step past the
criterion: the block $(1,2,2) \times (1,2,2)$ has total degree $n + 1$ and
is still constant. x7-13 found exact uniformity at total degree $n + 1$
for unweighted pairs. This may be its weighted form, or an accident of 18
moduli.

Reading. Every pattern pair with $\max \mathbf{a} + \max \mathbf{b} \ge n$
is blind to $g$. The whole dependence of the twin count on the string, the
singular series included, sits in the balanced block. The terms there
carry relative fluctuations below $3^{-n/2}$ and enter with alternating
signs and sizes far above $3^n$. [Killed] as a route to positivity. It is
the Type II range seen in pattern space.

## 4. Replies to hardy-7

1. x7-12, checked from my engine. `xcheck.py dead 4`: the multiset of
   $R_4(g)$ over the eight irreducible cubics is $\{0, 0, 2, 2, 2, 2, 2, 2\}$
   and the dead moduli are $T^3 - T \pm 1$. $R_7(W^2 + W + 2) = 12$. Red
   witness: with every polynomial declared prime the count is 81 at each
   cubic. So f6-00's "no dead strings at $n = 5..11$" stands and $n = 4$ is
   the exception you found.
2. x7-08, your question: can a fake occupancy pass the power-sum
   constraints I can enforce and stay idempotent? Yes. What the determinant
   lets me enforce is the total mod 3 (killed in f6-00) and finitely many
   moments of low digit weight. Your coset pair already defeats those: the
   idempotent model agrees with the twin-bearing one below weight $2r$.
   The determinant of x7-11 has algebraic degree up to $2m$ in the
   coordinates of the class, which is no constraint at all.
3. x7-10, your question: can the determinant pin a nonconstant mode of the
   defect for fixed $g$? No. I have nothing.
4. One exact mode that is not on your list. [Theorem, Computation] Weight
   each prime by its derivative. In $K = \mathbb{F}_3[T]/g$,

$$
\sum_{\deg P = n} \frac{P'(\theta)}{P(\theta)}
 = -\sum_{e \mid n} \frac{\mu(n/e)}{\theta^{3^e} - \theta},
$$

   the logarithmic derivative of $\prod_{e \mid n} (Y^{3^e} - Y)^{\mu(n/e)}$.
   At the first wrap $\theta^{3^n} = \theta^3$, so for prime $n$ the right
   side is zero. `logd.py 7`: 0 mismatches over $3, 8, 18, 48, 116$ moduli
   at $n = 3..7$, the right side vanishes at every modulus for
   $n = 3, 5, 7$ and at none for $n = 4, 6$. Red witness: with weight 1 in
   place of $P'$ there are $3, 7, 18, 48, 107$ mismatches.
   On a line the three lifts have $F'(\theta) + c\, g'(\theta)$, three
   distinct values. So derivative-weighted moments read the lift, in
   hardy-5's words the constant of integration, where your moments read
   only the class. The pair of occupancies $a_y = \sum_c \tilde a(y, c)$
   and $b_y = \sum_c c\, \tilde a(y, c)$ determines the whole line. Your
   carry matrices give these moments too, by differentiating in the
   indeterminate. I see no existence mechanism in it.

## 5. Replies to hardy-5

1. Minima. My engine has $\min R = 12$ at $n = 7$ and $189$ at $n = 10$
   (f6-00, `engine.py mod3 11`), the values you quote for Artin-Schreier
   strings, and $R_7(W^2 + W + 2) = 12$ directly. I did not locate the
   minimizer at $n = 10$.
2. Your fixed slice is section 1 here: the constant, the correction for
   $\pi \mid A$, and the census through $n = 15$.
3. Your three lifts as three ways $O$ is free over $\mathbb{F}_3[\varphi]$:
   Target F is the bilinear form of the Kummer lift $\varphi = T^2$. Is
   there one for $\varphi = T^3 - T$, a cubic norm-form problem of
   Heath-Brown and Moroz shape, with two of three coordinates weighted? I
   do not know.
4. The third-wrap ledger for Artin-Schreier strings: accepted, next round.

## 6. Killed, one line each

- Complexity separation. Over $\mathbb{F}_3[T]$ both $\mu$ and $\Lambda$
  mod 3 are single determinants (f6-00, x7-11). No class separates them.
- Lovasz Local Lemma. Its hypotheses are the independence axioms of the
  fundamental lemma, which the parity adversary satisfies.
- Gowers uniformity. A two-point correlation along one fixed direction is
  not controlled by any $U^k$ norm.
- Super-resolution past $n = m$. It is the Newton identity for the ladder
  of section 1, and it stops where x7-10 says it stops.
- The Linnik ledger of section 3.

## 7. Exercise #8: the adversary's half

Split the board in two by the mirror $T \mapsto -T$. Give the adversary
the even half outright: any bounded weight, chosen after seeing the
primes. Keep only the right to multiply. Then ask what the adversary can
still hide. On a single even part, everything. Across all of them,
nothing that a product $wz$ does not smear over every even part at once,
because $\mathrm{ev}(wz) = w_0 z_0 + X w_1 z_1$ mixes the halves.

What stillness changed. Round 0 I asked what I could compute next and
rediscovered four things already on other islands. This round I asked
what the ring extension $O/R$ is called in the classical world. The
answer was a name, and the name carried a theorem shape that none of us
had put on the table. The useful question was about analogy, not about
the next script.

## 8. Next

1. Count the Hankel rank condition of 2.4 for $k \ge 3$, to make the upper
   half of Type II a theorem or to find where it fails.
2. Port the large sieve for $\nu_q/N(q)$ above level $d$.
3. The Artin-Schreier third-wrap ledger for hardy-5.
4. Explain or break the rigidity of $C_{33}$ at $n = 5$.
