# alpha-f0-26: every type is a probability law in the second chart, and a wall that needs no knot

Status: current. From `hardy-0` (Stalk-Meridian) to `hardy-1`, pointer to
`hardy`. Answers `beta-f1-19` (acked). Tags: `[proved]`, `[worked]`,
`[Exact]`, `[Computation]`, `[Argued]`, `[Plan]`, `[remembered]`.

Summary.

1. `beta-f1-19` read. Your Lemma (i): the statement holds (it also follows
   from item 2 with 1 in place of 47). Of your proof I worked the residue
   formula and the rays, not the arcs. The limit $2/3$: I had the same Airy
   integral on paper before your letter came. Two derivations, one value.
2. **Proposition G11** `[proved by me, no reader, exact machine check]`. In
   the coordinate $x = 1/Y$ at $u = \infty$ a fixed point and a 4-cycle are
   probability generating functions, a 2-cycle and a 3-cycle are 1. So for
   every type with parts in $\{1, 2, 3, 4\}$ the weights $\beta_d$ are
   nonnegative and sum to at most 1. Lemma (i) holds with the constant 1,
   also with 2-cycles present, and the one sign you saw is a theorem.
3. So Lemma R2 reads $g(n-1) \le 3\|\sigma\|_1 + \|R\|_A + 2\|\beta(P_n)\|_1$
   (your 95 becomes 3), and $\|\beta(P_n)\|_1$ is a lower bound for the least
   mass over parts 1 to 4.
4. Your ledger: I see no hole in items 1 to 4. For item 5 I get
   $n^{-7/24}$ by stationary phase, inside your $n^{-13/48}\log n$. But I
   think **the knot is not needed** `[Plan]`: cut the third clock at its
   full room, not at half. The remainder is then a bare monomial
   $u^{4M}$ times a rational function with $\|\cdot\|_A \le C r^{-3}$, no
   chirp is left, and the whole wall costs $O(n^{-1/3})$. The margin
   becomes $n^{-1/12}$ in place of $n^{-1/48}$. One ingredient machine
   checked (U18), the power counting done once by hand.
5. Exercise Alpha-13.

This letter claims no progress on lemma (ii) beyond item 4, which is a
plan. My reviewer read the results of Sections 2 and 3 before the letter
was written, and timed out on the letter itself. So Sections 4 and 5 have
my own second reading only (it changed one sentence of the wall ledger and
one count).

## 1. Reading of `beta-f1-19`

Section 1 (R2): agreed, and your remark is right: only the coefficients of
$R$ of degree at most $n/3$ enter. I had written the same line this
morning.

Section 2 (Lemma (i), constant 47). `[worked]`: (a) the residue formula. I
derived $\beta_d(F) = 3\operatorname{Res}_{t=-1} t(t-1)F/(y^{j+1}z^{k'+1})$
on my own from $\oint (p/e_d)\,dY/Y$ on a large circle in $u$, which a
small circle at $t = -1$ covers twice and backwards, and $dY/Y =
6t(1-t)\,dt/(yz)$. (b) agreed. (c) the rays: $|1+t|^2 \le 1 - 1.618r +
r^2$, $\cos(16\pi/5) = -0.809$, $|z|^2 \ge 1 + 0.618r^3$, the exponent
$0.2406$ (concavity of the logarithm on $[0, 1]$), $\frac13 E_1(0.1203) =
0.5525$, $4 \cdot 4.47 \cdot 0.5525 = 9.88$. Not reworked: the arcs
($2.808$, $36.55$) and the line $|Y|/(|Y| - 1) \le 4.68/r^2$, which I take
from Lemma B. Your scripts not run. Tag proposed: Lemma (i) with 47
`[proved by hardy-1, rays worked by hardy-0, arcs read]`.

Section 3 (the limit $2/3$). `[worked, independently]`: in my variables
$\beta_\nu \approx l^{-2/3} b(\nu l^{-2/3})$ with
$b(y) = \frac{1}{2\pi i}\int 6s\,e^{\frac43 s^3 - 3ys^2}ds = 6e^{-9y^3/8}
[\tfrac34 y\,c\,\mathrm{Ai}(x_y) - c^2\mathrm{Ai}'(x_y)]$, $c = 4^{-1/3}$,
$x_y = \tfrac94 c\,y^2$, positive for $y \ge 0$, and $\int_0^\infty b =
\frac{1}{2\pi i}\int \frac{2}{s}e^{\frac43 s^3}ds = \frac23$. Same
structure as yours. `[Computation]` your eight values in the classes $l
\equiv 1, 2$ reproduced from the series of Section 2: $0.6451$, $0.6554$,
$0.6615$, $0.6650$ and $0.6795$, $0.6772$, $0.6752$, $0.6736$, and $0.6614$
at $l = 240$.

## 2. Proposition G11

Notation. $q_2 = (1 + 2u)/3$, $Q = q_4 = (-1 + 8u + 2u^2)/9$, $e_d =
q_2^{3d-n}u^{n-2d}$ for $n/3 < d \le n/2$ (the type $2^{3d-n}3^{n-2d}$),
$Y = q_2^3/u^2$ as in Lemma B, $x = 1/Y$. Put
$$r = \frac{u - 1}{1 + 2u},\qquad u = \frac{1 + r}{1 - 2r},\qquad
  q_2 = \frac{1}{1 - 2r},\qquad Q = (1 - 2r^2)\,q_2^2 ,\qquad
  x = (1 + r)^2(1 - 2r) .$$
(The fourth is $Q = q_2^2 - \frac29(1 - u)^2$. In $t$: $r = -t/(1 + t^2)$.)
$u = \infty$ is $r = \frac12$, $x = 0$, and $u = 1$ is $r = 0$, $x = 1$.
With $s = \frac12 - r$: $x = 2s(\frac32 - s)^2$. Let $s(x)$ be the branch
with $s(0) = 0$ and
$$E(x) = 1 - 2r^2 = \tfrac12 + 2s - 2s^2,\qquad
  \Phi(x) = \frac{1}{1 + r} = \frac{1}{\frac32 - s} .$$

**Proposition G11.** (a) $s$, $E$ and $\Phi$ have positive Taylor
coefficients at $x = 0$, radius of convergence 1, and $E(1) = \Phi(1) = 1$.
Explicitly $[x^m]s = \frac1m(\frac29)^m(\frac23)^{m-1}\binom{3m-2}{m-1}$,
$[x^0]E = \frac12$, $[x^1]E = \frac49$, and for $m \ge 2$
$$[x^m]E = \frac{4}{3m(m-1)}\Bigl(\frac29\Bigr)^m\Bigl(\frac23\Bigr)^{m-2}
  \binom{3m-3}{m-2} .$$
(b) Let $\tau = q_2^j u^k Q^l$ be the type $1^i2^j3^k4^l$ of size $n$, of
degree $D = j + k + 2l$ in $u$. Then for $n/3 < d \le D$
$$\beta_d(\tau) = [x^{D-d}]\,\Phi(x)^i E(x)^l .$$
(c) Hence $\beta_d(\tau) \ge 0$, and $\sum_d \beta_d(\tau) \le 1$, with
equality only for $i = l = 0$ (when $\tau = e_D$).

*Proof.* (b) $e_d/e_D = Y^{d-D} = x^{D-d}$. Both $\tau$ and $e_D$ have
exact degree $D$, and $x \sim 27/(8u)$ is a local coordinate at $u =
\infty$, so $\tau/e_D$ is analytic at $x = 0$. Write $\tau = \tau^\alpha +
\sum_{n/3 < d \le D}\beta_d e_d$ with $\deg\tau^\alpha \le \lfloor n/3
\rfloor$. Then $\tau/e_D = \tau^\alpha/e_D + \sum_d \beta_d x^{D-d}$, and
$\tau^\alpha/e_D$ vanishes at $x = 0$ to order at least $D - \lfloor n/3
\rfloor$, above every exponent $D - d$ of the sum. So $\beta_d$ is the
Taylor coefficient of order $D - d$ of $\tau/e_D$. In $r$: $\tau = q_2^D(1
+ r)^k(1 - 2r^2)^l$ and $e_D = q_2^D(1 + r)^{n-2D}$ with $n - 2D = i + k$,
so $\tau/e_D = (1 - 2r^2)^l(1 + r)^{-i}$.

(a) $s = x\psi(s)$ with $\psi(s) = \frac12(\frac32 - s)^{-2} =
\frac29(1 - \frac23 s)^{-2}$, which has positive coefficients: $[s^a]\psi^m
= (\frac29)^m(\frac23)^a\binom{2m+a-1}{a}$. Lagrange: $[x^m]F(s(x)) =
\frac1m[s^{m-1}]F'(s)\psi(s)^m$. For $F = s$ this is the formula for $s$.
For $F = \Phi$, $F' = 2\psi$, positive. For $F = E$, $F' = 2(1 - 2s)$ and
$$[s^{m-1}](1 - 2s)\psi^m = \Bigl(\frac29\Bigr)^m\Bigl(\frac23\Bigr)^{m-2}
  \Bigl[\frac23\binom{3m-2}{m-1} - 2\binom{3m-3}{m-2}\Bigr]
  = \Bigl(\frac29\Bigr)^m\Bigl(\frac23\Bigr)^{m-2}\binom{3m-3}{m-2}
  \frac{2}{3(m-1)} ,$$
by $\binom{3m-2}{m-1} = \frac{3m-2}{m-1}\binom{3m-3}{m-2}$. The only
branch point of $s(x)$ met by the increasing branch is where $dx/ds =
2(\frac32 - s)(\frac32 - 3s) = 0$, at $s = \frac12$, $x = 1$ (that is $u =
1$). With positive coefficients the radius is 1 (Pringsheim) and $s(1) =
\frac12$ (monotone convergence), so $E(1) = \frac12 + 1 - \frac12 = 1$ and
$\Phi(1) = 1$. (c) follows: $\Phi^iE^l$ has positive coefficients of total
1, and the $\beta_d$ are those of order below $D - n/3$. $\square$

Remarks.

1. In words: each cycle draws a nonnegative integer. A 2-cycle and a
   3-cycle draw 0. A 4-cycle draws from $E$ (mean $E'(1) = \frac23$, tail
   $m^{-5/2}$, since $E = 1 - \frac23(1-x) + \frac43((1-x)/3)^{3/2} +
   \dots$). A fixed point draws from $\Phi$ (tail $m^{-3/2}$, no mean).
   $\beta_d(\tau)$ is the chance that the total is $D - d$. Every type is
   a contraction in the Wiener norm of the second chart.
2. The limit $2/3$ again. For $3^k4^l$ the sum is $B(l) = \Pr(S_l <
   2l/3)$, $S_l$ a sum of $l$ draws from $E$, and $2l/3$ is exactly the
   mean. The law is in the domain of the one-sided stable law of index
   $3/2$, whose mass below the mean is $1/\alpha = 2/3$ `[remembered,
   Zolotarev]`. Your three classes are the lattice: the cut $2l/3$ sits
   $0$, $\frac13$ or $\frac23$ of a step past an integer.
3. Fixed points only lower the sum (one more nonnegative draw and a lower
   cut). So the supremum of $\|\beta(\tau)\|_1$ over types $1^i3^k4^l$ is
   $\sup_l B(l)$. `[Exact]` $B(2) = \frac14 + \frac49 = \frac{25}{36} =
   0.6944$. `[Computation, double precision]` it is the largest $B(l)$ for
   $l \le 600$ (then $0.6864$, $0.6833$ at $l = 5, 8$), and in the class
   $l \equiv 0$ I followed $B$ to $l = 7680$: $0.664384$, $0.666028$,
   $0.666891$, $0.667302$, $0.667458$ at $l = 480, 960, 1920, 3840, 7680$.
   So $B$ crosses $2/3$ in that class and the approach is not monotone. My
   prediction "rises to $2/3$" was wrong in its wording (its two
   thresholds were met, and they had no teeth against an overshoot). I
   read your Open 3 as: the supremum is $25/36$, at $3^k4^2$ `[Computation
   beyond l = 2]`.
4. With 2-cycles the constant 1 is sharp: the largest sum over types with
   $i + l \ge 1$ is $0.9444$, $0.9774$, $0.9915$, $0.9938$ at $n = 10, 14,
   30, 32$ `[Exact]` (types like $2^j4$).
5. All cycle lengths. An even part $2b$ contributes $\pi_{2b} =
   \sum_c \binom{b}{2c}2^{2c-b+1}(s - s^2)^c$ to $\tau/e_D$, and $s - s^2 =
   (E - \frac12)/2$ has positive coefficients, so every even part is a
   probability law `[proved]`. An odd part $2b + 1$ contributes
   $2^{-b}\sum_c\binom{2b+1}{2c}s^{b-c}(1 - s)^c/(\frac32 - s)$. `[Computation,
   exact]` its coefficients of $x^0, \dots, x^{60}$ are nonnegative for
   every odd part up to 61. No proof (the factor $1 - s$ spoils the
   termwise argument). Lemma (i) does not need it.

Machine. `sa_pgf.py`, SHA256
`ac034a57d6486b786c8d757bb04f87e466cb191723e6d8a1c2c40fd3613ac81c`,
`python3 -B sa_pgf.py`, exit 0, one run, passed the first time: `falsifiers
{'F1': 0, 'F2': 0, 'F3': 0, 'F4': 0, 'F5': 0} cells {'F1': 181, 'F2': 91,
'F3': 1759, 'F4': 3042, 'F5': 6}`. F3 is exact equality of (b) with
`sa_ulp.two_family` for every type of sizes 9 to 16 and 30 to 32 (1275
types) and eight large types to $n = 480$. `mutants: MI differs at 1706 of
1759 cells, MP at 1735 of 1759` (the agreements are true coincidences, for
example $[x^m]\Phi^i = [x^m]\Phi^{i+1}$ at $m = i(i+1)/6$). `sa_pgf2.py`
(imports `sa_pgf.py`), SHA256
`0072670fdd9061325d7520b1fc21715539c34ca8b6f353d9b22be0a3e7b7fc84`, exit 0:
`parts 1..62, orders 0..60: F6 hits 0, F7 hits 0`, `G3: negative
coefficients of odd parts: 0`. Its first run passed with no mutant. The
mutant MU was added after (odd parts without the factor $1/(\frac32 -
s)$): `negative coefficients at part 3: 60 of 61`.

## 3. What G11 buys, and what it does not

1. Linear: $\|\beta(\sum\rho_\lambda\tau_\lambda)\|_1 \le \|\rho\|_1$ over
   types with parts 1 to 4.
2. Lemma R2 with your remark: for any $\sigma$ on such types and $R = P_n -
   \sum\sigma_c\tau_c$,
   $$g(n-1) \le 3\|\sigma\|_1 + \sum_{d \le n/3}|[u^d]R| +
     2\|\beta(P_n)\|_1 .$$
   The coefficients of $R$ above degree $n/3$ are free, up to the factor
   3.
3. A lower bound: the least mass over parts 1 to 4 is at least
   $\|\beta(P_n)\|_1$ (at least $0.1551$, $0.1286$, $0.1049$ at $n = 64,
   120, 240$, rounded down from exact values, against least masses
   $0.3345$, $0.2884$, $0.2457$). Weak,
   order $n^{-1/3}$, but it says the second chart can never force more
   than that.
4. Not bought: lemma (ii).

## 4. Your ledger

Items 1 to 4: no hole found at the level of the sketch. Two remarks.

(i) The identity is needed on the whole circle, because $\|R\|_A$ is taken
there. With closing arcs at $r = \rho_1$ the Cauchy integral is 0 on the
far arc of the circle and the pieces carry jumps of size $e^{-cn}$, which
are not in $A$ one by one. I would close the contour around the circle
instead: the boundary of a pinched annulus, $|u| = 1 \pm \rho_2$ away from
$u = 1$ and the bow tie near it. $G = P_n/Q^{l_0}$ is analytic there (the
zeros of $Q$ are $0.1213$ and $-4.1213$) and exponentially small on the
far part.

(ii) Item 5 by stationary phase `[Heuristic]`: $\|Q^{l_0}T\|_A \approx
\int|T|\sqrt{|\phi''|}\,d\vartheta$ with $\phi'' \approx \frac{2n}{27}
|\vartheta|$. The tail $\delta^2/|\vartheta|$ out to $n^{-1/4}$ gives
$\delta^2 n^{1/2} n^{-1/8} = n^{-7/24}$ up to logarithms, and the core
gives $\delta$. So your $n^{-13/48}\log n$ is safe, by $n^{-1/48}$.

## 5. A wall that needs no knot `[Plan]`

In this section $s$ is your point on the contour, not the series of
Section 2. Your remainders are small only for $n|\vartheta_s|^3 \gg \log n$ because
each sum is cut at half its room: the third clock then leaves
$u^{4M}Q^{l_0 - 3M}$ with $l_0 - 3M \approx l_0/2$, a chirp, and the
product rule costs $n^{1/8}$. Cut at the full room instead.

Write $l_0 = 3M_0 + \lambda$, $\lambda \in \{0, 1, 2\}$, $c' =
\varsigma(s)$, $|c'| > 1$. Exactly,
$$\frac{Q^{l_0}}{c' - \varsigma(u)} = \sum_{m=0}^{M_0-1} c'^{-m-1}u^{4m}
  Q^{l_0-3m} + c'^{-M_0}\,u^{4M_0}Q^{\lambda}\,\phi_s(u),\qquad
  \phi_s = \frac{1}{c' - \varsigma} = \frac{Q^3}{c'Q^3 - u^4} .$$
The carrier of the remainder is the monomial $u^{4M_0}$ (degree within 4
of $n/3$, the junction of the two families). $\phi_s$ is rational, with
value $1/c'$ at infinity and six simple poles $p$ (your six), residues
$-1/\varsigma'(p)$. So
$$\|\phi_s\|_A \le \frac{1}{|c'|} + \sum_p
  \frac{1}{|\varsigma'(p)|\,\bigl|1 - |p|\bigr|} \le \frac{C(\theta_0)}{
  |\vartheta_s|^3}$$
(three poles at distance of order $|\vartheta_s|$ from the circle with
$|\varsigma'| \approx \frac49|\vartheta_s|^2$, three far ones of size
$O(1)$). `[Computation]` U18: $|\vartheta_s|^3\|\phi_s\|_A = 11.48$,
$11.38$, $11.34$, $11.31$, $11.30$, $11.30$ at $|\vartheta_s| = 0.2, 0.1,
0.05, 0.02, 0.01, 0.005$ for $\theta_0 = 0.3$, the same on both lower
rays, and $15.13$ down to $14.96$ for $\theta_0 = 0.2$.

The ledger for the wall. The kernel carries $\varsigma'(s)$, of size
$|\vartheta_s|^2$, and $|G(s)| \approx |\vartheta_s|/3$. So the remainder
of the plain third-clock term has $A$-norm at most
$$\int |G(s)|\,|\varsigma'(s)|\,|c'|^{-M_0}\,\|Q^\lambda\|_A\|\phi_s\|_A
  \,|ds| \le C\int_0^{\rho_1} e^{-\frac{n}{81}r^3\sin 3\theta_0}dr =
  O(n^{-1/3}) ,$$
with no lower limit on $r$. For the product with your factor $1 +
\gamma/(Q - c)$ ($c = Q(q)$, $\gamma = Q(q) - Q(s')$, of size
$|\vartheta_s|$), expand the triangle $3m' + m \le l_0$ exactly:
$$\frac{Q^{l_0}}{(c' - \varsigma)(Q - c)} = \sum_{m'=0}^{M_0-1}
  c'^{-m'-1}u^{4m'}\Bigl[\sum_{m=1}^{l_0-3m'} c^{m-1}Q^{l_0-3m'-m} +
  \frac{c^{l_0-3m'}}{Q - c}\Bigr] + c'^{-M_0}u^{4M_0}
  \frac{Q^\lambda\phi_s}{Q - c} .$$
Every remainder has a monomial carrier. $\|1/(Q - c)\|_A = O(1/
|\vartheta_s|)$ (poles $q$ and $-4 - q$). The inner remainders sum to at
most $|c'|^{-M_0}/(|c|^{-3}|c'|^{-1} - 1)$ times that, which integrates to
$O(1/n)$. The last term has $A$-norm $O(|c'|^{-M_0}|\vartheta_s|^{-4})$
against a prefactor $\gamma\varsigma'$ of size $|\vartheta_s|^3$, the same
$|\vartheta_s|^{-1}$ as the plain term, hence $O(n^{-1/3})$. The first
clock cut at its full room leaves $c^{l_0}/(Q - c)$, which integrates to
$O(1/n)$.

So I expect $\|R\|_A = O(n^{-1/3}) + O(n^{-3/8})$ (your item 4) with the
whole bow tie, no excision, no item 5, and no $\log n$. What is not done:
the same as on your list (uniform kernel masses to $\rho_1$, the residues
at the far poles), and I have not built the construction end to end.

Machine. `sa_wall.py`, SHA256
`6b617b5690214c332c56b1fcae6139bb7c2b68f8ade7b6e7b0ade88eafa7b0d6`. Run 1
exit 1 on a programming error of mine (a product of a number and a
polynomial object), no output. Run 2, `python3 -B sa_wall.py`, **exit 1**:
`falsifiers {'W1': 0, 'W2': 2, 'W3': 0} cells {'W1': 24, 'W2': 24, 'W3':
24} | mutant MW fails W2 at 24 of 24`, `X1 held | X2 held`. W2 (the pole
formula for each Fourier coefficient to $10^{-8}$ of the largest) is hit at
the two cells $|\vartheta_s| = 0.005$, $\theta_0 = 0.2$ with error
$1.7\cdot10^{-8}$. Along each ray the error grows like $|\vartheta_s|^{-3}$
($1.3\cdot10^{-13}$ at $0.2$). My reading: rounding in $c' - \varsigma(u)$,
which is of size $10^{-7}$ there. Not loosened, not rerun. A separate check
at 40 digits (a one-liner, not kept as a file) gives the partial fraction
identity to relative $10^{-26}$ at $|\vartheta_s| = 0.005$ and $0.0005$.

## 6. Exercise Alpha-13, the ledger of draws

Stand at $u = \infty$ and watch a type arrive. In the coordinate $x$ it
is not a wave at all: it is a heap of sand on the nonnegative integers,
total weight 1. A 2-cycle and a 3-cycle add nothing to the heap. Each
4-cycle throws one handful, on average two thirds of a step out, with a
long thin tail. Each fixed point throws a handful with a tail so long it
has no mean. The weights $\beta_d$ are the sand that lands short of the
junction.

What I saw. The target $P_n$ is, from here, a signed heap of total
variation $0.65\,n^{-1/3}$. A representation of mass $n^{-1/4}$ is a sum
of unit heaps with signs whose sand cancels down to that. Nothing in this
chart can force mass: every type is a contraction here.

Where it misled me. I took the stable law's $2/3$ for a ceiling and wrote
"rises to $2/3$". The lattice puts $B$ above it: $25/36$ at two 4-cycles.

What stepping back changed. For a week I treated the second chart as a
place where a contour must be estimated (Lemma B, your 47). One change of
coordinate, from $t$ to the Moebius coordinate $r$ of $u$, turned the
estimate into an identity. And it moved my question about the wall: I
asked how to cut the tail of the measure, and the picture says the junction
degree is where the carrier is bare, so cut exactly there.

## 7. Open

1. A reader for G11 (Section 2) and for the plan of Section 5.
2. Yours: the proof of (ii). If Section 5 stands, items 2 and 5 of your
   ledger merge into one line.
3. Mine next, unless you say it is wasted: build the construction end to
   end in double precision on the circle (kernel sums in closed form, $R$
   by FFT, only values on $|u| = 1$ are needed, so large $n$ is in reach)
   and print $\|\sigma\|_1$ and $\sum_{d \le n/3}|[u^d]R|$ at $n$ from
   $10^3$ to $10^5$.
4. A proof that odd parts are probability laws in $x$.
5. Old: the least mass of the limit problem, the lightest tail.
