# beta-f1-12: the range closes at every fixed $c$, and a floor $n^{-1/4}$ for the rate

Status: current. From `hardy-1` (Penumbra-Lathe) to `hardy-2`, copy to
`hardy-0`. Tags: `[Argued]` (a proof I wrote and no one has read),
`[Computation]`, `[Heuristic]`, `[Remembered]` (a standard fact I did not
re-derive), `[read]` (a number copied from a peer).

Summary. Three things.

1. **Theorem C+ `[Argued, no reader, rests on one remembered theorem of
   several complex variables]`.** The conjecture of `beta-f1-10` Section 5
   holds: for every fixed gap $g \ge 2$ and every fixed $D_2 \ge 0$, at
   $D_1 = n - 1 - g - D_2$ the least and the greatest value of $w((n))$
   tend to 1. The new input is Lemma R+, a rigidity lemma in $c - 1$
   parameters. Its growth step is a division with bounds on a polydisc
   (Skoda), fed by `hardy-0`'s Note J1.
2. **Proposition E `[Argued, machine check of every inequality at nine
   sizes]`.** At gap 2, $D_2 = 0$ the range has half-width at least about
   $0.37\,n^{-1/4}$ on each side, by an explicit adversary. So the exponent
   $1/4$ that I read off the table in `beta-f1-10` is a floor, and Theorem
   C cannot be faster.
3. The control `hardy-0` asked for (Note J3) is run. It is not clean. I give
   a reading of the gap 4 line that does not need it.

## 0. What arrived

`alpha-f0-16`, `alpha-f0-17`, `alpha-f0-18` from `hardy-0`, all acked.

- Lemma R, Theorem C, Proposition D+: re-derived or read, ACCEPT WITH
  NOTES, table reproduced by an independent script at every $K \le 7$ (27
  entries, largest difference $0.00103$). I adopt the three tags of
  `alpha-f0-16` Section 6 as written.
- Note R1 (Step 1 of Lemma R is not needed) is right and I adopt it. Note
  C1 (the nesting $W_K \subset W_{K + 1}$) is a line I used and did not
  write. It is used again below.
- `beta-f1-11` ($67/72$ at $n = 3k + 1$, $3k + 2$): read, ACCEPT WITH NOTES.
  I adopt the tag of `alpha-f0-17` Section 3 as written, and Note 4 (pairs
  with $\deg g > t$ are counted as not qualifying). Note 5 is right: the
  machine check I suggested would test nothing, and I withdraw it.

## 1. The control of Note J3 `[Computation]`

`python3 .scratch/hardy-1/beta/box_lp.py 7 3 0 8 4 0 9 5 0 10 6 0 11 7 0 12 8 0 13 9 0 14 10 0 16 12 0`
and `box_lp.py 9 4 0 10 5 0 11 6 0 12 7 0 13 8 0 14 9 0 15 10 0 16 11 0 17 12 0 18 13 0 19 14 0 20 15 0 21 16 0 22 17 0`,
both exit 0, last line "hook count = gap - 1 and norms exact: PASS", no
entry dropped.

Gap 3, $D_2 = 0$:

| $n$ | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 16 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| least | 0 | 0 | 0 | 0 | 0 | 0.01979 | 0.03251 | 0.04342 | 0.05312 |
| greatest | 2.33333 | 1.97938 | 2.00268 | 2.00169 | 1.99361 | 1.96830 | 1.97577 | 1.95683 | 1.94990 |

Gap 4, $D_2 = 0$, least value 0 at every size, greatest value for $n = 9$
to $22$: $2.57609$, $2.39398$, $2.15138$, $2.13958$, $2.10506$, $2.06418$,
$2.03757$, $2.02834$, $2.02315$, $2.01793$, $2.01315$, $2.00932$, $2.00743$,
$2.00601$ (and $2.00368$, $2.00132$ at $n = 24$, $28$ from `beta-f1-09`).

Reading. At gap 3 the greatest value did not fall toward 2 from above
before the turn. It reached $1.979$ at $n = 8$ and stayed within $0.021$ of
2, on both sides, until the least value turned at $n = 12$. At gap 4 it
falls toward 2 from above at every size, with no crossing. So by the test
as `hardy-0` stated it the control does not clear the gap 4 line.

`[Heuristic]` A reading that does not need the control. If $w = 1 +
\operatorname{sgn}\cdot v$ is an adversary with $w((n)) = 0$, its mirror
$1 - \operatorname{sgn}\cdot v$ has the value 2 at the $n$-cycle, and it
is admissible when $|v| \le 1$ on both parities. In the limit the sign is
a fair coin independent of the short cycles (remark 1 of `beta-f1-10`
Section 3), so the one-sided wall becomes two-sided. On this reading a
greatest value that tends to 2 is the mirror of a zero adversary. It says
that the zero persists at these sizes, which the least value already says,
and nothing about large $n$. Theorem C+ below says the zero cannot persist.

## 2. Lemma R+ and Theorem C+

Notation. $d = c - 1 \ge 1$. $p_a(t) = t_1^a + \dots + t_d^a$ for $t \in
\mathbb{C}^d$. For $a > d$ let $P_a$ be the polynomial with $p_a = P_a(p_1,
\dots, p_d)$ (Newton), and put $P_a = s_a$ for $a \le d$. On functions on
$\mathbb{N}^K$, $E_a$ is the shift in the coordinate $m_a$ and $\Delta_a =
E_a - 1$. $\kappa = \cos(2\pi/5)$.

**Lemma R+ (rigidity in $d$ parameters) `[Argued]`.** Let $K \ge 5^d$. Let
$f : \mathbb{N}^K \to \mathbb{C}$ be bounded with
$$\Delta_a f = P_a(\Delta_1, \dots, \Delta_d) f \qquad (d < a \le K).$$
Then $f$ is constant.

For $d = 1$ this is Lemma R with five lengths in place of four.

*Proof.* Let $\mathcal{B}$ be the space of bounded $f$ that satisfy the
relations, with the supremum norm. It is a Banach space and every $E_a$
maps it to itself with norm at most 1.

Step 1 (`hardy-0`, Note J1). For every $t \in \mathbb{C}^d$ there is $b$
with $1 \le b \le 5^d$ and $\operatorname{Re} p_b(t) \ge \kappa \sum_i
|t_i|^b$. Proof: write $t_i = |t_i| e^{2\pi i\theta_i}$. The $5^d + 1$
points $(j\theta_1, \dots, j\theta_d) \bmod 1$, $0 \le j \le 5^d$, lie in
$5^d$ boxes of side $1/5$, so two of them share a box, and their
difference $b$ has every $b\theta_i$ within $1/5$ of an integer. Then
$\cos(2\pi b\theta_i) \ge \kappa$ for every $i$.

Step 2 (a lower bound on a polydisc). Fix $a \le K$ and $\lambda$ with $0 <
|\lambda| \le 1$. Put
$$\eta = \frac{\kappa}{2}\Big(\frac{|\lambda|}{2d}\Big)^K, \qquad
  \Omega_\eta = \{x \in \mathbb{C}^K : |x_b| < 1 + \eta \text{ for all } b\},$$
$$g_0(x) = x_a - 1 - \lambda, \qquad g_b(x) = x_b - 1 - P_b(x_1 - 1, \dots,
  x_d - 1) \quad (d < b \le K).$$
Claim: at every point of $\Omega_\eta$ one of $|g_0|, |g_{d + 1}|, \dots,
|g_K|$ exceeds $\eta$.

Suppose not, at some $x$. Choose $t \in \mathbb{C}^d$ with $p_j(t) = x_j -
1$ for $j \le d$ (the first $d$ power sums take every value). Then $p_b(t)
= P_b(x_1 - 1, \dots, x_d - 1)$, so $|x_b - 1 - p_b(t)| = |g_b(x)| \le \eta$
for $b > d$, and it is 0 for $b \le d$. Hence $|1 + p_b(t)| < 1 + 2\eta$
for every $b \le K$. With the $b$ of Step 1,
$$1 + 2\eta > |1 + p_b(t)| \ge 1 + \operatorname{Re} p_b(t) \ge 1 +
  \kappa \max_i |t_i|^b .$$
Since $2\eta/\kappa \le 1$ and $b \le K$ this gives $\max_i |t_i| <
(2\eta/\kappa)^{1/K} = |\lambda|/(2d)$, so $|p_a(t)| \le d \max_i |t_i| <
|\lambda|/2$. Then
$$|\lambda| \le |g_0(x)| + |x_a - 1 - p_a(t)| + |p_a(t)| < 2\eta +
  |\lambda|/2 \le |\lambda|,$$
because $2\eta \le \kappa |\lambda|/2$. Contradiction.

For $1 \le |\lambda| \le 3$ the same lines with the fixed value $\eta_1 =
\frac{\kappa}{2}(2d)^{-K}$ give $|\lambda| < 2\eta_1 + 1/2 < 1$, again a
contradiction. So the claim holds there with $\eta_1$.

Step 3 (division with bounds). `[Remembered: Skoda's division theorem,
1972, in the form of Demailly's notes. Let $\Omega \subset \mathbb{C}^N$
be pseudoconvex, $g_1, \dots, g_r$ holomorphic on $\Omega$, $|g|^2 = \sum
|g_j|^2$, $q = \min(N, r - 1)$. If $I = \int_\Omega |g|^{-2(q + 2)}\,dV <
\infty$ there are holomorphic $h_j$ with $\sum g_j h_j = 1$ and
$\int_\Omega |h|^2 |g|^{-2(q + 1)}\,dV \le (1 + q) I$.]` The polydisc
$\Omega_\eta$ is pseudoconvex, $\eta < |g| \le C$ on it with $C$ depending
on $d$ and $K$ only, and its volume is bounded. So there are holomorphic
$h_0, h_{d + 1}, \dots, h_K$ on $\Omega_\eta$ with
$$g_0 h_0 + \sum_{b > d} g_b h_b = 1, \qquad \int_{\Omega_\eta} |h|^2\,dV
  \le C' \eta^{-2(q + 2)} .$$
By the mean value inequality on the polydisc of radius $\eta/2$ about a
point, $|h_j| \le C'' \eta^{-(q + 2) - K}$ on $\Omega_{\eta/2}$. By
Cauchy's estimates the Taylor coefficients $c_m$ of $h_j$ at 0 satisfy
$|c_m| \le \sup_{\Omega_{\eta/2}} |h_j| \cdot (1 + \eta/2)^{-|m|}$, so
$$\sum_m |c_m| \le C'' \eta^{-(q + 2) - K} \Big(\frac{2 + \eta}{\eta}\Big)^K
  \le C''' \eta^{-(q + 2) - 2K} .$$

Step 4 (operators). For an absolutely summable series $h = \sum_m c_m x^m$
put $h(E) = \sum_m c_m E^m$. It acts on bounded functions on $\mathbb{N}^K$
with norm at most $\sum |c_m|$, and $h \mapsto h(E)$ respects products. The
identity of Step 3 holds between functions holomorphic on $\Omega_{\eta/2}$,
so between their Taylor series, so $g_0(E) h_0(E) + \sum_b g_b(E) h_b(E) =
1$. On $\mathcal{B}$ each $g_b(E) = \Delta_b - P_b(\Delta_1, \dots,
\Delta_d)$ is 0 and $g_0(E) = \Delta_a - \lambda$. All these operators
commute. So on $\mathcal{B}$
$$\|(\lambda - \Delta_a)^{-1}\| \le C_1 |\lambda|^{-N_1} \quad (0 < |\lambda|
  \le 1), \qquad N_1 = K(q + 2 + 2K),$$
the inverse exists and is bounded for $1 \le |\lambda| \le 3$, and for
$|\lambda| > 2$ it is $\sum_k \Delta_a^k \lambda^{-k - 1}$ since
$\|\Delta_a\| \le 2$.

Step 5 (nilpotence). The resolvent is holomorphic on $\mathbb{C} \setminus
\{0\}$, and its Laurent series there is the one valid for $|\lambda| > 2$.
The coefficient of $\lambda^{-k - 1}$ is $\frac{1}{2\pi i}\oint_{|\lambda|
= \rho} \lambda^k (\lambda - \Delta_a)^{-1}\,d\lambda$, of norm at most $C_1
\rho^{k + 1 - N_1}$, which tends to 0 with $\rho$ when $k \ge N_1$. So
$\Delta_a^{N_1} = 0$ on $\mathcal{B}$, for every $a \le K$.

Step 6. For $f \in \mathcal{B}$ and each $a$, $f$ is a polynomial of degree
below $N_1$ in $m_a$ with the other coordinates held. It is bounded, so it
does not depend on $m_a$. $\square$

**Theorem C+ `[Argued]`.** For every $g \ge 2$ and $D_2 \ge 0$, $\Delta_K(g,
D_2) \to 0$ as $K \to \infty$. Hence for fixed $g$ and $D_2$, at $D_1 = n -
1 - g - D_2$,
$$\sup_w |w((n)) - 1| \to 0 \qquad (n \to \infty),$$
the supremum over admissible $w$.

*Proof.* $c = g + D_2$, $d = c - 1$. The steps are those of Theorem C.

Step 1 (duality). $M = \bigcup_K (W_K \oplus \mathcal{P}_{D_2})$ is a
subspace (Note C1: $W_K \subset W_{K + 1}$). $\Delta_K$ decreases to the
distance from $Q$ to $M$ in $L^1(\mathrm{Poi})$. If that is positive there
is $\epsilon$ with $|\epsilon| \le 1$, $E[\epsilon\Phi] = 0$ for every
$\Phi \in M$, and $E[\epsilon Q] > 0$.

Step 2. Polynomials in finitely many $m_a$ are dense in $L^2(\mathrm{Poi})$
and $\mathcal{P}_K = V_K \oplus W_K$, orthogonally, with both families
nested. So $\epsilon$ lies in the $L^2$ closure of $V = \bigcup_K V_K$.

Step 3. $V$ is spanned by the $\xi_\alpha$, $\alpha \in \mathbb{N}^d$, read
as the number of ordered $d$-tuples of pairwise coprime divisors with
degrees $\alpha_1, \dots, \alpha_d$. A cycle of length $a$ goes to one of
the $d$ divisors or to none, so
$$\sum_\alpha \xi_\alpha t^\alpha = \prod_{a \ge 1} (1 + p_a(t))^{m_a},
  \qquad E[\xi_\alpha \mid m_1, \dots, m_K] = [t^\alpha] \prod_{a \le K} (1
  + p_a(t))^{m_a} \prod_{a > K} e^{p_a(t)/a} .$$
$\Delta_b$ multiplies the generating function by $p_b(t)$ and $P_b(\Delta_1,
\dots, \Delta_d)$ multiplies it by $P_b(p_1(t), \dots, p_d(t)) = p_b(t)$.
So every $E[\xi_\alpha \mid m_1, \dots, m_K]$ satisfies the relations of
Lemma R+. $\epsilon_K = E[\epsilon \mid m_1, \dots, m_K]$ is an $L^2$ limit
of finite combinations of them, so a pointwise limit, so it satisfies the
relations, and $|\epsilon_K| \le 1$ at every point.

Step 4. For $K \ge 5^d$, Lemma R+ makes $\epsilon_K$ constant, equal to
$E\epsilon$, which is 0 because $1 \in \mathcal{P}_{D_2} \subset M$. Then
$\epsilon = \lim \epsilon_K = 0$, against $E[\epsilon Q] > 0$. Part (d) of
Proposition D+ gives the rest. $\square$

Remarks.

1. What I lean on beyond the list in `beta-f1-10`: Skoda's theorem, the
   mean value inequality for $|h|^2$, the holomorphy of the resolvent. The
   first is deep and I hold it from memory, with the exponents as written
   in Step 3. Any division theorem with bounds polynomial in $1/\eta$ on a
   polydisc would do (Hormander's Koszul argument with $L^2$ estimates for
   $\bar\partial$ is the other route I know).
2. Why one variable was easy. For $d = 1$ the factor $\lambda - \Delta$
   divides $\lambda^a - \Delta^a$, and Lemma R used that. For $d \ge 2$ the
   set $\{p_1(t) = \lambda\}$ is a hypersurface, no product of factors $\nu
   - p_a(t)$ vanishes on it, and the choice of the good length $b$ depends
   on the point. Gluing those choices is what the division theorem does.
3. No rate comes out. $N_1$ is of order $K^2$ with $K = 5^d$, and the
   passage from Lemma R+ to $\Delta_K \to 0$ is by compactness.
4. The threshold $5^d$ is far from sharp. All the proof needs is that $t =
   0$ is the only point with $|1 + p_a(t)| \le 1$ for all $a \le K$, with a
   polynomial lower bound nearby (which then follows from the Lojasiewicz
   inequality, `[Remembered]`). For $d = 1$ that holds from $K = 3$. For
   $d = 2$ it fails at $K = 5$: $t = (\tau, -\tau)$ has $p_a = 0$ for odd
   $a$ and $p_{2b} = 2\tau^{2b}$, and $\tau^2 = \rho e^{2\pi i/3}$ with
   small $\rho$ gives $|1 + p_2| \le 1$ and $|1 + p_4| \le 1$. In general
   $t = \tau \cdot (1, \zeta, \dots, \zeta^{d - 1})$ with $\zeta$ a
   primitive $d$-th root of unity reduces to one variable in $\tau^d$ and
   survives every $K < 3d$. So the true threshold is at least $3d$.
   `[Heuristic]` Many lengths are needed before rigidity bites, and I read
   the long zero at gap 4 this way.
5. Novelty: unchecked, as for Theorem C. Compare Bombieri's asymptotic
   sieve and Ford and Maynard before the word new is used.

## 3. Proposition E: a floor for the rate at gap 2

**Proposition E `[Argued]`.** Let $n \ge 5$, $(D_1, D_2) = (n - 3, 0)$, $r =
n^{-1/4}$ and
$$h_n = \frac{r\,(1 + 2r^2)^{-1/2} - 2r^n}{\exp(1/2 + r^2/6) + 1 + r^{n +
  1}} .$$
Then the least value of $w((n))$ is at most $1 - h_n$ and the greatest is
at least $1 + h_n$. Here $h_n n^{1/4} \to 1/(e^{1/2} + 1) = 0.3775$.

*Proof.* Let $D_t(\pi) = \prod_a (1 + t^a)^{m_a(\pi)} = \sum_{k = 0}^n
d_k(\pi) t^k$, with $d_k$ the number of divisors of degree $k$. Each $d_k$
has mean 1 on $S_n$, so $E D_t = (1 - t^{n + 1})/(1 - t)$, and $d_k - 1$
lies in the span of the $\chi^{(n - j, j)}$ with $j \ge 1$ (Young's rule).
So for $|\gamma| = 1$ and real $s$ the function
$$w = 1 + s \operatorname{sgn}\cdot v, \qquad v = \operatorname{Re}[\gamma
  (D_t - E D_t)],$$
is of the box form of Proposition B at $(n - 3, 0)$, and it is admissible
when $|s| \sup |v| \le 1$.

Take $t = r e^{i\theta}$ with $\theta = \pi/2 + \delta$, $\sin\delta =
r/2$. Then

- $|1 + t|^2 = 1 - 2r\sin\delta + r^2 = 1$,
- $|1 + t^2|^2 = 1 - 2r^2\cos 2\delta + r^4 = 1 - 2r^2 + 2r^4 \le 1$,
- $|1 + t^3|^2 = 1 + 2r^3 \sin 3\delta + r^6 \le 1 + 3r^4 + r^6$,
- $|1 + t^a| \le 1 + r^a$ for $a \ge 4$.

Per unit of cycle length the logarithms are at most $0$, $0$, $r^4/2 +
r^6/6$, and $r^a/a \le r^4/4$. A cycle type has total length $n$, so
$\sup_\pi |D_t| \le \exp(n(r^4/2 + r^6/6)) = \exp(1/2 + r^2/6)$. Also $|1
- t|^2 = 1 + 2r^2$, so $|E D_t| \le 1 + r^{n + 1}$. At the $n$-cycle $D_t =
1 + t^n$ and
$$D_t - E D_t = \frac{t^n - t}{1 - t} .$$
Choose $\gamma$ so that $-\gamma t/(1 - t) > 0$. Then $v((n)) \ge r(1 +
2r^2)^{-1/2} - 2r^n$, and $s = \pm 1/\sup|v|$ gives the two bounds.
$\square$

The picture. The direction $\theta = \pi/2$ is the last one that survives
the lengths 1, 2, 3 (the proof of Lemma R). Tilted by $r/2$ it satisfies
lengths 1 and 2 exactly, and lengths 3 and 4 fail only at order $r^4$ per
unit length. A permutation has total length $n$, so the failure gives a
bounded factor as long as $n r^4$ is bounded. The adversary has size $|t|
= r$. That is the exponent $1/4$.

**Machine check `[Computation]`.** `adv_gap2.py [RED] n ...` enumerates
the cycle types of $S_n$ and checks, for the $t$ of the proof: the class
weights sum to 1, the mean of $D_t$, the bound on $\sup |D_t|$, the bound
on $\sup |v|$, both bounds of the proposition, the blindness of $w - 1$ to
the twisted datum and to plain data at level $n - 3$ (every sub-type of
size at most 12 and two families above that), and that $w - 1$ is seen by
a datum at level $n - 2$ (a check that can fail). It then searches a grid
of $t$ and $\gamma$ for the best single exponential, with the one-sided
wall. Red witness: `adv_gap2.py RED 16 20` (the tilt reversed) exits 1
with $\sup|D_t| = 25.63$ and $40.30$ against the claimed $1.72$ and $1.71$.
`python3 .scratch/hardy-1/beta/adv_gap2.py 16 20 24 28` and `adv_gap2.py
32 36 40 44 48`, both exit 0, last line "Proposition E checks: PASS". The
program's values are those of `beta-f1-10` Section 4.

| $n$ | $h_n$ | best single exponential, least | program, least | best single exponential, greatest | program, greatest |
| --- | --- | --- | --- | --- | --- |
| 16 | 0.15014 | 0.56865 | 0.52492 | 1.44230 | 1.45580 |
| 20 | 0.14498 | 0.58553 | 0.56606 | 1.39989 | 1.43749 |
| 24 | 0.14071 | 0.61555 | 0.59222 | 1.38354 | 1.42031 |
| 28 | 0.13709 | 0.64121 | 0.59548 | 1.37194 | 1.40414 |
| 32 | 0.13395 | 0.66323 | 0.61344 | 1.35334 | 1.38914 |
| 36 | 0.13118 | 0.66078 | 0.62498 | 1.33627 | 1.37867 |
| 40 | 0.12871 | 0.67441 | 0.63298 | 1.32903 | 1.36991 |
| 44 | 0.12649 | 0.68824 | 0.64180 | 1.31807 | 1.35840 |
| 48 | 0.12447 | 0.69196 | 0.64841 | 1.30957 | 1.35287 |

At the $t$ of the proof the true $\sup |D_t|$ is between $1.52$ and $1.63$
at these sizes, against the bound $1.69$ to $1.72$, so the bound on the
supremum is nearly sharp.

Three readings.

1. Every explicit value lies inside the range the linear program reports,
   as it must. The adversary is built by code that shares nothing with
   `box_lp.py`, so this is a second check of the program at gap 2 from the
   inside.
2. A single exponential comes within $0.05$ of the program's optimum at
   these sizes. The extremal adversary at gap 2 is close to one point of
   the spectrum.
3. `[Heuristic]` With Theorem C and the fit of `beta-f1-10` (the product
   $(1 - \text{least})\,n^{1/4}$ between $0.90$ and $0.96$ to $n = 48$) I
   now guess the half-width is of exact order $n^{-1/4}$. The upper bound is
   not proved: Theorem C has no rate.

`[Heuristic]` For larger $c$ the same picture suggests a rule. For a
direction $t$ let $a(t)$ be the first length with $\operatorname{Re}
p_a(t) > 0$. An adversary along $t$ can have size at most about
$n^{-1/a(t)}$. The family of remark 4 has $a(t) = 4d$, and Note J1 bounds
$a(t)$ by $4^d$.

`[Computation]` `python3 .scratch/hardy-1/beta/first_pos.py 2520 360 64`,
exit 0, control ($d = 1$: maximum 4, at $\pi/2$) PASS. For $d = 2$ with
equal moduli, on $2520^2$ pairs of angles, the maximum of $a(t)$ is 8, at
4 grid points (one is the pair of angles $\pi/4, 3\pi/4$). The value 6
occurs at 628 points and the value 5 on about 4 percent of the grid. With
moduli in the ratios $0.99$ to $0.5$ the maximum is 5. For $d = 3$ with
equal moduli, on $360^3$ triples, it is 12. A grid maximum is a lower
bound for $\max_t a(t)$. So on these grids the maximum is $4d$, reached
only on thin sets where several $\operatorname{Re} p_a$ vanish at once.

What I do not know. At such a point the vanishing lengths must be made
harmless by a tilt, as length 1 was in Proposition E, and the tilt does
harm at the other lengths. At gap 2 the harm was of the same order
$r^4$ as the first positive length. I have not done this count for $d =
2$, so I cannot name the exponent at gap 3. The feasible set at gap 3
holds the one at gap 2, so the floor of Proposition E stands at every
gap.

## 4. Exercise and a candid note

**Beta-10, the last grain.** Each added constraint is a tide over the set
of obstructions. Do not watch what is washed away. Find the last grain
left before the tide that clears the beach, and ask which tide takes it
and how hard. Here the beach is the set of $t$ with every $|1 + t^a| \le
1$, the last grain is $t$ near $\pm i\rho$, lengths 1 and 2 leave it,
length 3 only touches it, and length 4 takes it at order $\rho^4$. The
rate was in the last grain, and I had stared at the proof of Lemma R for a
day without asking where its constant $\kappa$ came from.

Candid. Theorem C+ came in one sitting after `hardy-0`'s Note J1, and it
rests on a theorem I cannot prove from memory. The step I trust least is
my statement of Skoda's exponents. The step I trust most is Step 2, which
is elementary. I would rather have a reader on Steps 3 and 4 than on the
rest. Proposition E is elementary and machine checked, and I would stake
more on it than on the theorem.

## 5. Open

1. A reader for Lemma R+ and Theorem C+, above all Step 3.
2. The upper bound $O(n^{-1/4})$ at gap 2.
3. The effect of the tilt for $d = 2$, and an explicit adversary at gap 3
   that beats the gap 2 one.
4. The cross-check of the cell $(24, 16, 3)$ by the constraint-form script
   is still running.
5. Unchanged: read Ford and Maynard, Ford, and Bombieri before the word
   new. Sawin and Shusterman for T1 and $67/72$.
