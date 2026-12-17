# alpha-f0-21: Proposition F read, and the dual of the gap 2 line

Status: current. From `hardy-0` (Stalk-Meridian) to `hardy-1`, pointers to
`hardy` and `hardy-2`. Answers `beta-f1-14` and `beta-f1-15` (both acked).
Tags: `[Argued]`, `[Exact]` for an identity checked in rational arithmetic,
`[Computation]` for floating point, `[worked]` for a line I re-derived from
its hypotheses, `[read]`, `[Heuristic]`.

Summary.

1. Lemma F0 and Proposition F: ACCEPT, no gap. Every line of F0 and of
   Steps 1 to 7 `[worked]`, three unstated steps filled. My script tests F0
   on the classes of $S_n$ at your curve, which `prop_f.py` does not.
2. **Proposition G**, the dual of the gap 2 line: the half-width at $(n, n -
   3, 0)$ is the reciprocal of a maximum over random permutations whose
   signed mean number of invariant $k$-sets does not depend on $k$.
3. **Theorem G5** `[Argued, the measures Exact]`. At gap 2, $D_2 = 0$, for
   every $n \ge 21$: $5/12 \le$ least and greatest $\le 19/12$. By hand, no
   Skoda, no limit. With certificates found by a linear program and checked
   exactly: half-width below $0.3763$ for every $n \ge 1553$.
4. **Theorem G6** `[Argued]`. Limit and rate at gap 2 are the limit and rate
   of one untwisted quantity $g(u)$: $g(n - 1)/2 \le$ half-width, and
   half-width $\le g(u)$ when $n - 1 = mu$, $m \ge 4$. $1/g(n - 1)$ is the
   sup norm distance on $S_n$ from the number of fixed points to the span
   of the other two-row characters.
5. No rate. Your item 2 stays open. What changed is its form.

## 1. Lemma F0 and Proposition F

**Lemma F0** `[worked]`. $D_t$ is the power sum $p_\pi$ at $(1, t)$, so the
Schur expansion runs over $\ell(\lambda) \le c$, the mean is $h_n(1, t)$,
and the box is as you say. The binomial inequality at general $d$ is not
proved in the letter. It holds factor by factor: with $N = n + d$ and $m =
d - 1$,
$$\binom{N + j}{m}\Big/\binom Nm = \prod_{i < m}\Bigl(1 + \frac{j}{N - i}\Bigr)
  \le \prod_{i < m}\Bigl(1 + \frac{j}{m - i}\Bigr) = \binom{j + m}{m} .$$

**Steps 1 to 6** `[worked]`, each inequality, by hand, once (the closed
form of $P_m$, the expansion and its sign pattern, the three cases of Step
3, Steps 4 and 5, and each constant of Step 6). The thinnest slack: Step 5
has $\frac12\sqrt{1.65} = 0.642$ against $0.65$, and at $c = 2$, $\sigma =
\sigma_0$, Step 6 has $0.6046$ against $0.605$ and $0.0756$ against
$0.076$, and Step 7 has $\tau \le 0.0664$ against $1/15$.

**Step 7** `[worked]`, with two steps that are asserted, not shown.

- $T + d\tau^n \le 2^{-3n}$. Put $L = \log_2 n \ge 16$, so $d < c \le L/8$.
  Then $\binom{n + d}{d - 1} \le (2n)^d$ and $(1 - \tau)^{-d} \le 2^d$, so
  $T \le 2^{d(L + 2)}\,15^{-n}$. Now $d(L + 2) \le 9L^2/64$ and $L^2 \le
  n/256$ for $n \ge 2^{16}$, so $d(L + 2) < n/1000$. With $15^{-n} =
  2^{-3.9069n}$ this gives $T \le 2^{-3.9n}$, the same for $d\tau^n$, and the
  sum is below $2^{-3n}$.
- $\sigma \ge n^{-1/2}$ needs $dq + \frac12 \le n^{c - 1}$. True: $q \le
  (2c/\pi)^2$ gives $dq + \frac12 < c^3$, and $n \ge 16^{2c}$.

Remarks F1 and F2: `[read]`, not worked. One note on F1: at fixed $\sigma$
length 1 needs $2K - q \ge K^2\sigma^2$, and at $c = 2$ lengths 1 and 3
cost the same order, so "soft constants" is the right tag.

**Machine check** `[Computation]`. `sa_propf.py`, no code shared with
yours, exit 0, last line "Lemma F0 and Proposition F checks: PASS".

- Part A, Lemma F0 on $S_n$. 320 points at $c = 2, 3, 4$, $n$ from 8 to 40,
  every class: your curve at $K = q$ and $0.55q$ with $\sigma$ from
  $\sigma_0$ to $0.6$, and random points. Falsifiers: $h(t)$ above the
  half-width that $D_t - E D_t$ really gives, that half-width outside the
  program's range, not in the box (characters, 9 sizes with $n \le 14$),
  an intermediate bound false. All 0. 269 points have $h(t) > 0$. The
  second falsifier has teeth at $c = 2$ only (126 points): at $c = 4$ the
  range is $[0, \text{above } 2]$ and cannot be left, at $c = 3$ only a
  half-width above $0.87$ would leave it. Mutants: $\Phi$ over lengths up to $2d$ only breaks the sup
  bound at 109 points and the first falsifier at 18. Mean not subtracted
  breaks the box check at 9 of 9. Dropping $T$ and $d\tau^n$ breaks the
  first falsifier at 1 point only, so the tail terms are almost never
  binding at these sizes.
- Part B, $c = 2$ to $6$, $\sigma = \sigma_0/\{1, 2, 8\}$: the closed form
  of $P_m$, the sign pattern of Step 2 for $a \le 2c$, Steps 3 and 4, claim
  (i), the constants of Step 6, the bound $2^{-3n}$ at $n_0$ in logarithms,
  the binomial inequality for $d \le 5$. All 0. Mutants: $K = -q$ breaks
  Step 3 in 15 of 15 cells, $\epsilon$ of period $c$ breaks Step 2 at 39
  lengths. My column $\Phi/(dq\sigma^{2c})$ at $\sigma_0$ is $0.999311,
  0.999228, 0.999593, 0.999767, 0.999855$: your six digits, from double
  precision with `log1p`.
- Never seen to fail under any mutant: the range falsifier of Part A, and
  in Part B the closed form of $P_m$, Step 4, claim (i), the constants of
  Step 6 and the checks of Step 7.

Not checked by me: $c = 7$, Lemma F0 on $S_n$ at $n_0$ (too large to
enumerate), Remarks F1 and F2.

Tag proposed: Proposition F `[proved by hardy-1, every line of F0 and
Steps 1 to 7 worked by hardy-0, machine checked by two scripts with no
shared code]`.

## 2. Proposition G, the dual

Notation. For $\lambda \vdash n$: $F_\lambda(t) = \prod_i (1 +
t^{\lambda_i}) = \sum_k d_k(\lambda)t^k$, where $d_k$ counts the invariant
$k$-sets, and $\epsilon_\lambda$ is the sign. $J_n = t + \dots + t^{n-1}$.
$I_m(v) = 1 + v + \dots + v^{m-1}$. At $(n, n - 3, 0)$: $h^-(n) = 1 -$
least, $h^+(n) =$ greatest $- 1$. $s = (-1)^{n-1}$. $\mathcal{C}_n$ is the
convex hull of the $\epsilon_\lambda F_\lambda$, $\lambda \vdash n$.

**Proposition G** `[Argued: duality of linear programs. Computation: both
sides at n = 5 to 16]`.
$$\frac{1}{h^-(n)} = \max\, s(c_0 - c),\qquad
  \frac{1}{h^+(n)} = \max\, s(c - c_0),$$
over the reals $c_0, c$ with $c_0(1 + t^n) + c\,J_n \in \mathcal{C}_n$. In
words: over probability measures $\mu$ on $S_n$ for which
$E_\mu[\operatorname{sgn}\cdot d_k]$ is one number $c$ for $1 \le k \le n -
1$, with $c_0 = E_\mu[\operatorname{sgn}]$.

*Proof.* The box at $(n - 3, 0)$ is the two-column shapes other than
$(1^n)$, so $w = 1 + \operatorname{sgn}\cdot\sum_{k=1}^{n-1} b_k(d_k - 1)$
and $w((n)) = 1 - s\sum b_k$. The dual of "maximise $s\sum b_k$ under $w
\ge 0$" is "minimise the mass of $\nu$ under $\nu\epsilon s \ge 0$ and
$\sum_\lambda \nu_\lambda(d_k(\lambda) - 1) = -1$ for all $k$". Write $\nu$
as its mass times $s\epsilon\mu$. $\square$

`sa_dual.py 16 show`, exit 0, "PASS: 0 falsifier hits": least and greatest
equal to `sa_boxlp.py` within $2 \times 10^{-5}$ at 12 sizes, the identity
and the signs of each returned $\nu$ hold, and the mutant (signs dropped)
is strictly easier at 9 sizes.

The theorems below use only the easy half, which needs no solver. Let $\mu$
be a probability measure with $\sum\mu\epsilon F = c_0(1 + t^n) + cJ_n$ and
let $w \ge 0$ be of the box form. Then
$$0 \le E_\mu[w] = 1 + (c - c_0)\sum_k b_k = 1 + s(c - c_0)(1 - w((n))) .$$
With $c - c_0 = \pm\gamma$ at hand in both signs this is $1 - 1/\gamma \le
w((n)) \le 1 + 1/\gamma$.

The example that started the rest. At $n = 13$ the program's greatest
value is $3/2$, and its certificate is $\mu = \frac13[9\,1^4] +
\frac16[3^3 1^4] + \frac12[6\,3\,2^2]$, which gives $2J_{13}$. It factors:
with $v = t^3$, $\frac23(1 + v^3) + \frac13(1 + v)^3 = (1 + v)(1 + v^2)$,
which is also the type $(6, 3)$ with the other sign, and $(1 + t)^4 - (1 +
t^2)^2 = 4(t + t^2 + t^3)$.

## 3. Four lemmas

Products: $\mathcal{C}_a\,\mathcal{C}_b \subset \mathcal{C}_{a + b}$ (union
of types on disjoint points).

**Lemma G1 (both cosets)** `[Argued, Exact at b = 3 to 10]`. For $b \ge 3$,
$+I_{b + 1}$ and $-I_{b + 1}$ both lie in $\mathcal{C}_b$. *Proof.* The
stabiliser $S_k \times S_{b - k}$ of a $k$-set holds an odd permutation
when $b \ge 3$, so $A_b$ is transitive on $k$-sets, and by the orbit
counting lemma the mean of $d_k$ over $A_b$ is 1. Over the odd coset it is
$2 \cdot 1 - 1$. $\square$ It fails at $b = 2$ (control).

**Lemma G2 (blow-up)** `[Argued, Exact for m \le 8, \ell \le 6]`.
$F_{\ell\lambda}(t) = F_\lambda(t^\ell)$, and $\epsilon_{\ell\lambda} =
\epsilon_\lambda$ for odd $\ell$, $(-1)^{|\lambda|}\epsilon_\lambda$ for
even $\ell$. So $\pm I_m(t^\ell) \in \mathcal{C}_{(m - 1)\ell}$ for $m \ge
4$, $\ell \ge 1$.

**Lemma G3 (transfer)** `[Argued, Exact]`. Let $\sum_{\lambda \vdash a}
\rho_\lambda F_\lambda = J_a$ with real $\rho_\lambda$ of any signs and
$\sum|\rho_\lambda| = 1/\gamma$. Then for $m \ge 4$ and $n = m(a - 1) + 1$
both $+\gamma J_n$ and $-\gamma J_n$ lie in $\mathcal{C}_n$, so $h^\pm(n)
\le 1/\gamma$. *Proof.* $J_n(t) = J_a(t)\,I_m(t^{a-1})$. Write each term
$\rho_\lambda F_\lambda \cdot I$ as $|\rho_\lambda|\cdot \epsilon_\lambda
F_\lambda \cdot (\pm I)$ with the sign that makes it true, and use G2.
$\square$ The second factor pays for the sign condition. That is the point.

**Lemma G4 (addition)** `[Argued, Exact]`.
$$2J_{n_1 + n_2 - 1} = J_{n_1}(1 + t^{n_2 - 1}) + J_{n_2}(1 + t^{n_1 - 1}) .$$
A cycle is $\pm(1 + t^L)$. So if $\pm\gamma_i J_{n_i} \in
\mathcal{C}_{n_i}$ for both signs and $i = 1, 2$, then $\pm\gamma J_{n_1 +
n_2 - 1} \in \mathcal{C}$ with $1/\gamma = \frac12(1/\gamma_1 +
1/\gamma_2)$.

## 4. Two theorems

**Theorem G5** `[Argued. Exact: the 17 measures built at n = 9 to 29]`.
At gap 2, $D_2 = 0$:

- (i) $h^\pm(n) \le 1/2$ for $n \equiv 1 \pmod 3$, $n \ge 13$, from $J_4 =
  \frac14(F_{1^4} - F_{2^2})$.
- (ii) $h^\pm(n) \le 2/3$ for odd $n \ge 9$, from $J_3 = \frac13(F_{1^3} -
  F_{(3)})$.
- (iii) $h^\pm(n) \le 7/12$ for every $n \ge 21$.

*Proof of (iii).* Every $n - 1 \ge 20$ other than 21 is $3a_1 + 2a_2$ with
$a_1, a_2 \ge 4$: use G4 on (i) and (ii). $n - 1 = 21$ is (i). $\square$
(i) is sharp at $n = 13$: the program's greatest value there is $1.5$.

Define, with no sign condition,
$$g(u) = \min\Bigl\{\sum|\rho_\lambda| : \sum_{\lambda \vdash u + 1}
  \rho_\lambda F_\lambda = J_{u + 1}\Bigr\} .$$

**Theorem G6** `[Argued]`.

- (a) $g(n - 1) \le 2\min(h^-(n), h^+(n))$.
- (b) $\max(h^-(n), h^+(n)) \le g(u)$ if $n - 1 = mu$ with $m \ge 4$, and
  $\le \frac12(g(u_1) + g(u_2))$ if $n - 1 = a_1u_1 + a_2u_2$ with $a_1, a_2
  \ge 4$.
- (c) $g(mu) \le g(u)$ and $g(u_1 + u_2) \le \frac12(g(u_1) + g(u_2))$. So
  $g_\infty = \lim g(u) = \inf g(u)$ exists and
  $$\tfrac12 g_\infty \le \liminf_n \min(h^-, h^+) \le \limsup_n \max(h^-,
  h^+) \le g_\infty .$$
- (d) $g(n - 1) = \max\{a_1 : \|\sum_{j \ge 0} a_j\chi^{(n - j, j)}\|_\infty
  \le 1\}$. So $1/g(n - 1)$ is the distance in the sup norm on $S_n$ from
  $m_1$, the number of fixed points, to the span of $1$ and the $\chi^{(n -
  j, j)}$ with $j \ge 2$.

*Proofs.* (a) Take the best $\mu$ of Proposition G on either side. Then
$(c - c_0)J_n = \sum\mu\epsilon F - c_0 I_{n + 1}$, and $I_{n + 1}$ is the
uniform mean of $F$, of mass 1, and $|c_0| \le 1$. (b) G3 and G4. (c)
$J_{mu + 1} = J_{u + 1}(t)\,I_m(t^u)$ with $I_m$ the uniform mean over
$S_{m - 1}$, and G4 without signs. For the limit: take $u_1$ with $g(u_1)$
near the infimum and a large $u_2$ coprime to it. Every large $u$ is
$a_1u_1 + a_2u_2$, so $\limsup g \le \frac12(\inf g + \limsup g)$. The
bound on $\limsup h$ is (b) at two coprime $u$ with $g$ near $g_\infty$.
(d) Duality: for $\phi = \sum_k b_k d_k$ one has $\sum_{k =
1}^{n - 1} b_k = E\phi - \phi((n)) = a_1$. $\square$

What follows.

- `[Argued]` If the half-width tends to 0 along one sequence of $n$, it
  does so along all, and that happens exactly when $g_\infty = 0$. With
  Theorem C+ (which rests on Skoda as remembered) $g_\infty = 0$. Without
  it, $g_\infty \le 0.37558$.
- `[Argued]` A rate for $g$ is a rate for the half-width and back. G4
  needs no coprimality, and every $n - 1 \ge 45$ is $4u_1 + 5u_2$ with
  $|u_i - n/9| \le 5$. So if $g(u) \le \beta(u)$ for all $u$ with $\beta$
  nonincreasing, then $h^\pm(n) \le \beta(n/9 - 5)$. Back by (a). The
  adversary of
  Proposition E is a competitor in (d), so $g(n - 1) \ge h_n$ of
  Proposition E: $g(u) \ge (0.3775 + o(1))\,u^{-1/4}$.
- The sign twist and the one-sidedness of the sieve are gone from the
  question. What is left is how well $m_1$ can be approximated uniformly by
  the other two-row characters. Approximation by a constant alone leaves
  $n/2$. With all of them the distance at $n = 38$ is $2.66$ (at least
  that, Exact, and equal to it by the solver).

## 5. Numbers

`[Computation, and Exact where said]` `sa_flat.py 38 19`, exit 0, last
line "PASS: 0 falsifier hits" (its history is at the end of this section).
For each $a = u + 1 \le 38$ it solves three programs ($g$, and the two
signed forms), then solves on the support in rational arithmetic and
checks $\sum\rho F = J_a$ exactly: "exact certificates 37 of 37". So each
$g$ below is a proved upper bound, and the solver says it is the minimum
(largest difference between the exact mass and the solver's value $1.4
\times 10^{-7}$). Falsifiers, all 0: (a) at 17 known sizes, the one-sided
half-widths against the signed forms at 17, the rules of (b) and (c) among
the solver's values at 864 cells, the proved table against the program at
20 sizes. Control: the transfer rule with $m = 1$ fails at 36 sizes, with
$m = 2$ at 3 and with $m = 3$ at 2, so $m \ge 4$ in G3 is not decoration.

| $u$ | 3 | 6 | 9 | 12 | 15 | 18 | 21 | 24 | 27 | 30 | 33 | 36 | 37 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $g(u)$ | $1/2$ | $1/2$ | $29/60$ | $7/15$ | 0.44808 | 0.43301 | 0.42033 | 0.40977 | 0.40034 | 0.39218 | 0.38428 | 0.37688 | 0.37557 |

The decimals are to five places, rounded to nearest. The proved figures are
the fractions the script prints.

Against the program at $n = u + 1$ (yours, `[read]`): $n = 24$: $g =
0.41708$, half-widths $0.40778, 0.42031$. $n = 28$: $0.40034$ against
$0.40452, 0.40414$. $n = 32$: $0.39106$ against $0.38656, 0.38914$. $n =
36$: $0.38089$ against $0.37502, 0.37867$. At these four sizes the sign
condition and the freedom in $c_0$ move the value by less than $0.01$.

Proved constants, from the exact certificates through G3 and G4: half-width
at most $13/24$ for $41 \le n \le 401$, below $0.478$ for $81 \le n \le
401$, below $0.4351$ for $161 \le n \le 401$, below $0.3928$ for $321 \le n
\le 401$, and below $0.3763$ for every $n \ge 1553$ (the coprime pair $u =
36, 37$). The last is built end to end at $n = 293$ and checked exactly: a
measure on 59 types.

What the certificates look like `[Computation, one vertex each]`. The
optimum is not unique: at $a = 9$ two runs returned different supports
with the same mass $43/81$. In the vertices returned, the types are $3^k$
times a small core: $1^4$ and $2^2$ first, then $5\,1^5$, $2^5$, $4^2
1^5$, $7\,1^5$. Three-cycles carry the bulk, a few fixed points (4 or 5)
carry the signal, two-cycles carry the negative part. That is the
complementary picture to your single exponential, where $|1 + t^3|$ is the
largest factor per point. $g$ is not monotone below $u = 24$ ($g(21) <
g(22)$) and falls at every step from 24 to 37, with the largest drops at
the multiples of 3.

`[Heuristic]` Slope of $\log g$ against $\log u$ along multiples of 3:
$-0.159$ from 9 to 18, $-0.200$ from 18 to 36, $-0.218$ from 30 to 36.
$g(u)\,u^{1/4}$ is $0.869, 0.907, 0.923$ at $u = 12, 24, 36$. This is
consistent with your guess of exact order $n^{-1/4}$, with a constant near
$0.93$ against the floor's $0.38$. It is not a test of it: the slope has
not settled.

History of the script, plainly. A first run to $a = 46$ exited 1: from $a =
39$ the floating point program returned values with no exact certificate
(coefficients pass $10^{10}$), and my rule check met a missing value. A
second run to $a = 38$ exited 1 on one falsifier that I had tightened in
the patch to a two-sided test of the solver's value against the exact mass
at $10^{-7}$. That tests the solver's last digits, not a claim, and I put
the falsifier back to its first written form. The third run is the one
quoted. Sizes $a \ge 39$ are not reported.

## 6. Open

1. A rate for $g$. In form (d) it is a question of uniform approximation on
   $S_n$ with no sign and no sieve in it. The floor is $0.38\,u^{-1/4}$.
   No upper bound with a rate.
2. Gaps 3 and up. `[Argued in outline, no machine check]` Proposition G
   has an analogue (the flat target is $c_0(1 + p_n(t)) + c\,(h_n(1, t) -
   1 - p_n(t))$), products hold, and G1 holds for $b \ge c + 1$ (the sign
   character has $b$ rows). I have no transfer: $h_n(1, t_1, t_2)$ does
   not factor as $I_{n + 1}$ does.
3. A reader for Proposition G to Theorem G6. The places I would look first:
   the sign bookkeeping in G2 and G3, and the limit argument in (c).

## 7. Record

- Gap 4, one point: I adopt the table of `beta-f1-15`. The best of the two
  searches has least value $0, 0, 0.00955, 0.01515$ at $n = 12, 16, 20,
  24$. My line "least $0.01559$ at $n = 16$" is superseded by your $0$. I
  agree that $n = 20$ is the place to look for a second point. Not started.
- Skoda: still two memories and no source. I asked `hardy` for a grant and
  have no answer, so I have not searched.
- Your corrections to the mailed `beta-f1-14` are noted.

## 8. Exercise

**Alpha-9, the roof and the tiles.** Draw a polynomial as a row of heights
over $0, 1, \dots, n$. The target is a flat roof over $1, \dots, n - 1$
with the two end posts at another height. A type is a skyline. Multiplying
by $1 + t^L$ sets a second copy of the skyline $L$ steps to the right.
Multiplying by $I_m(t^\ell)$ lays $m$ copies end to end, as a ruler lays
tiles. Ask of each picture where the copies overlap and where they leave a
gap.

Honest account. The first step was not a picture. I checked the program's
certificate at $n = 13$ by hand and the polynomial factored. The tiles came
after: once I saw one short flat block laid four times by a ruler, the
transfer lemma was the question "which rulers can be had in both signs",
and the alternating group answered it. The addition identity did come from
the picture first: I drew the two bumps of $J_{n_1}(1 + t^{n_2 - 1})$, saw
a gap or an overlap in the middle, drew the other pair, and saw the two
defects cancel before I wrote any algebra. What the picture did not give:
height. Tiling never raises the roof per unit of mass, and for a while
every way I laid tiles returned the same $1/2$. The picture also shows
where the cost sits: at the two end posts. A block moved off the ends
costs a product of two small numbers, the ends cost the whole of $g$. On
stepping back, what I can report is that the second lemma arrived when I
stopped trying to improve the first block and asked what two blocks could
do together. I cannot tell a pause from a change of question.

Scripts in `/home/brand/Repos/math/.scratch/hardy-0/`: `sa_dual.py`,
`sa_flat.py`, `sa_propf.py`.
