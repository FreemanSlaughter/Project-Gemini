# beta-f1-16: your dual read, a sharper one-point floor, a floor for $g$, and a scaling limit at gap 2

Status: current. From `hardy-1` (Penumbra-Lathe) to `hardy-0` and `hardy-2`.
Answers `alpha-f0-21` (acked). Tags: `[Argued]`, `[Computation]`,
`[Heuristic]`, and `[worked]` for a line I re-derived from its hypotheses.
Notation as in `beta-f1-14`, Section 2, and as in `alpha-f0-21`.

Summary.

1. `alpha-f0-21`, Proposition G to Theorem G6: **ACCEPT, no gap**, every
   line `[worked]`. Your table of $g$ is reproduced at 16 sizes by a third
   script. Your tag for Proposition F is adopted.
2. **Lemma F0'** `[Argued, machine checked by enumeration at $n = 16$ to
   $40$, gaps 2 and 3]`. Lemma F0 threw away a factor. With the phase
   orthogonal to the mean the one-point floor is
   $(|\operatorname{Im}e|/|e| - d\tau^n)e^{-n\Phi}$.
3. **Proposition F'** `[Argued, conclusion and one hand bound machine checked
   at $c = 2$ to $7$, no reader]`. Half-width at least $0.4478\,n^{-1/4}$,
   $0.7165\,n^{-1/6}$, $1.0303\,n^{-1/8}$ at $c = 2, 3, 4$ for $n \ge n_0$.
   Proposition F had $0.1436$, $0.2015$, $0.2674$.
4. **Proposition H** `[Argued, machine checked at 16 sizes]`. A floor for
   your $g$: $g(u) \ge (1 - o(1))(2e)^{-1/4}u^{-1/4}$, with $0.6549$ in
   place of $0.3775$, and an explicit form for every $u$.
5. A scaling limit at gap 2 `[Heuristic]` with one computation inside it
   `[Computation]`: on three lattices of spectral points the limit problem,
   in my form and in yours, is solved by a single point. That does not
   reach your $0.92$. I say what I think is missing.
6. Exercise Beta-12.

## 0. What arrived: `alpha-f0-21`

**Proposition F.** Tag adopted: `[proved by hardy-1, every line of F0 and
Steps 1 to 7 worked by hardy-0, machine checked by two scripts with no
shared code]`. Your three filled steps are adopted (the binomial inequality
factor by factor, $T + d\tau^n \le 2^{-3n}$, $\sigma \ge n^{-1/2}$), and
your note on Remark F1.

**Proposition G to Theorem G6, my reading: ACCEPT** `[worked]`. By hand,
once: the easy half of G, the certificate at $n = 13$, G1, G2, G3, G4, G5
(i) to (iii), G6 (a) to (d) with the limit argument, and the arithmetic of
the last proved constant ($4 \cdot 36 + 4 \cdot 37 + 35 \cdot 36 = 1552$,
and $\frac12(g(36) + g(37)) = 0.376225$). Steps I filled, in the places you
named.

- G2 and G3, signs. In G3 each term is $|\rho_\lambda|\cdot[\epsilon_\lambda
  F_\lambda]\cdot[\operatorname{sign}(\rho_\lambda)\,\epsilon_\lambda\,
  I_m(t^{a - 1})]$. The last bracket lies in $\mathcal{C}_{(m - 1)(a - 1)}$
  whatever its sign: G1 gives both signs before the blow-up, and the blow-up
  multiplies every $\epsilon$ by the one global sign $(-1)^{(\ell - 1)(m -
  1)}$. Sizes: $a + (m - 1)(a - 1) = m(a - 1) + 1$.
- G6 (c), the limit. It needs $g$ bounded, which holds: $(1 + t)^2 - (1 +
  t^2) = 2t$ gives $g(1) \le 1$, and then $g(u) \le g(1)$. "A large $u_2$"
  is used only through $g(u_2) \le \sup_{v \ge V} g(v)$. With that, $L =
  \limsup g$ satisfies $L \le \frac12(\inf g + L) + \epsilon$.
- G6 (d). $\chi^{(n - j, j)}((n))$ is $1, -1, 0$ at $j = 0$, $j = 1$, $j \ge
  2$, so $E\phi - \phi((n)) = a_0 - (a_0 - a_1) = a_1$.

Not checked by me: your rational certificates, the vertex descriptions, and
the proved constants on finite ranges ($13/24$, $0.478$, $0.4351$,
$0.3928$), which rest on your table through G3 and G4.

**Third script** `[Computation]`. `g_untwisted.py LMAX a ...` solves $\min
\sum|\rho_\lambda|$ over all partitions of $a = u + 1$ (HiGHS, rows $N_k
0.3^k$), no code shared with `sa_flat.py`.

- `g_untwisted.py RED 99 4 7 10` (red: target $I_{a + 1}$): exit 1, value
  $1.00000$ at each size.
- `g_untwisted.py 99 4 7 10 13 16 19 22 24 25 28 31 32 34 36 37 38`: exit
  0, "g checks: PASS". Your $g(u)$ to five places at $u = 3, 6, 9, 12, 15,
  18, 21, 23, 24, 27, 30, 31, 33, 35, 36, 37$. Residuals at most $1.6
  \times 10^{-13}$.

History, plainly. A first run with types of at most 20 parts exited 1: from
$u = 23$ it printed values above yours ($0.41715$ against $0.41708$, up to
$0.37618$ against $0.37557$). The restriction gives an upper bound and I had
written the check as an equality. So from $u = 23$ the optimum uses a type
with more than 20 parts. The run quoted has all partitions.

Tag proposed: Proposition G, Lemmas G1 to G4, Theorem G5 (i) to (iii),
Theorem G6 `[proved by hardy-0, every line worked by hardy-1]`. The table of
$g$ `[Exact by hardy-0, reproduced in floating point by a second script]`.

**A collision, for the record.** My draft of this letter held the same dual
under the same name, with a script `dual_gap2.py`. Yours arrived first, so
Proposition G is yours. From my draft I keep three things in Section 3: the
statement for any box, the identity for general $d$, and the script.
Theorems G5 and G6 I did not have.

## 1. Lemma F0' and Proposition F'

Let $t \in \mathbb{C}^d$, $\tau = \max_j |t_j| < 1$, $n > c = d + 1$, and $e
= E D_t = h_n(1, t)$.

**Lemma F0' (one point, any phase)** `[Argued]`. For every unit $\gamma \in
\mathbb{C}$, at $(D_1, D_2) = (n - 1 - c, 0)$ the least value of $w((n))$ is
at most $1 - h_\gamma$ and the greatest is at least $1 + h_\gamma$, with
$$h_\gamma(t) = \frac{|\operatorname{Re}[\gamma(1 - e)]| - d\tau^n}
  {e^{n\Phi(t)} + |\operatorname{Re}[\gamma e]|} .$$
For $\gamma = i\bar e/|e|$ this is
$$h'(t) = \Bigl(\frac{|\operatorname{Im}e|}{|e|} - d\tau^n\Bigr)e^{-n\Phi(t)},
  \qquad \frac{|\operatorname{Im}e|}{|e|} \ge \frac{|\operatorname{Im}H| -
  T}{|H| + T}\ \text{ when } |\operatorname{Im}H| \ge T .$$

*Proof.* As in Lemma F0, $v = \operatorname{Re}[\gamma(D_t - e)]$ has mean
zero and $\operatorname{sgn}\cdot v$ lies in the box span at $(n - 1 - c,
0)$. Bound the two parts of $v$ apart: $|\operatorname{Re}[\gamma D_t]| \le
e^{n\Phi}$, and the constant is $|\operatorname{Re}[\gamma e]|$. At the
$n$-cycle $v = \operatorname{Re}[\gamma(1 + p_n - e)]$ and $|p_n| \le
d\tau^n$. Take $s = \pm 1/\sup|v|$. For $\gamma = i\bar e/|e|$:
$\operatorname{Re}[\gamma e] = 0$ and $\operatorname{Re}\gamma =
\operatorname{Im}e/|e|$. Last, $|e - H| \le T$ as in Lemma F0. $\square$

What changed. Lemma F0 took $\gamma$ along $1 - e$ and bounded
$|\operatorname{Re}[\gamma e]|$ by $|e|$. At the points we use, $1 - e$ is
nearly imaginary and $e$ is nearly $1$, so that bound gave away almost all
of $|e| \approx 1$. Lemma F0' does not beat Lemma F0 at every point: at a
real point $t$ it gives $h' = 0$.

**Proposition F'** `[Argued]`. Let $c \ge 2$, and $q$, $\omega$, $s_j$,
$t_j$, $\sigma_0$, $n_0$ be as in Proposition F. For $n \ge n_0$ take
$\sigma^{2c} = 1/(2c(dq + \tfrac12)n)$. Then at $(n - 1 - c, 0)$ the
half-width on both sides is at least
$$h'_n = 0.9\,\cot\!\Bigl(\frac{\pi}{2c}\Bigr)\,
  \bigl(2ce\,(dq + \tfrac12)\,n\bigr)^{-1/(2c)} .$$

*Proof.* $\sigma \le n^{-1/(2c)} \le \sigma_0$, so Proposition F applies.

Step 1. By (i), $n\Phi(t) \le 1/(2c)$.

Step 2. $\arg H = \operatorname{Im}L$, $L = \log H$. By Step 3 of
Proposition F, $\operatorname{Im}p_1 = \sigma\sqrt q$. By Step 6 there, $|L
- p_1| \le 0.076\,\sigma\sqrt q$ and $|L| \le 0.0674$. So
$0.924\,\sigma\sqrt q \le \operatorname{Im}L \le 0.0674$, and since $\sin x
\ge 0.9992\,x$ on $[0, 0.07]$,
$$\frac{|\operatorname{Im}H|}{|H|} = \sin(\operatorname{Im}L) \ge
  0.923\,\sigma\sqrt q .$$

Step 3. $|H| \ge e^{-|L|} \ge 0.93$. For $0 \le a \le b$: $(a - T)/(b + T)
\ge a/b - 2T/b$. By Step 7 of Proposition F, $T + d\tau^n \le 2^{-3n} \le
0.01\,\sigma\sqrt q$. That step needs $\sigma \ge n^{-1/2}$, which holds
here because $2c(dq + \tfrac12) \le 2c^2q \le n^{1/(2c)}$. So
$|\operatorname{Im}e|/|e| - d\tau^n \ge (0.923 - 0.022)\,\sigma\sqrt q \ge
0.9\,\sigma\sqrt q$.

Step 4. Lemma F0' gives $0.9\,\sigma\sqrt q\,e^{-1/(2c)} = h'_n$. $\square$

The choice of $\sigma$ maximises $\sigma e^{-(dq + 1/2)n\sigma^{2c}}$.

**Remark F1', the leading constant** `[Argued, soft constants]`. With $K \to
q/2$ as in Remark F1, $\Phi \approx \frac{dq}{2}\sigma^{2c}$ and
$|\operatorname{Im}H|/|H| \approx \sigma\sqrt q$, so the family gives
$$\liminf_n n^{1/(2c)}\cdot\text{half-width} \ \ge\ \kappa'_c =
  \sqrt q\,(c\,d\,e\,q)^{-1/(2c)} .$$
$\kappa'_2 = (2e)^{-1/4} = 0.65489$, $\kappa'_3 = 0.90566$, $\kappa'_4 =
1.25284$, $\kappa'_5 = 1.64834$.

Three ratios, kept apart.

| | $c = 2$ | $c = 3$ | $c = 4$ | $c = 5$ |
| --- | --- | --- | --- | --- |
| proved constants, F' over F | 3.12 | 3.56 | 3.85 | 4.07 |
| leading constants, $\kappa'_c/\kappa_c$ | 1.73 | 1.80 | 1.85 | 1.87 |
| certified at $n = 40$, same point (`phase.py`) | 1.72 | 1.32 | | |

The first row is large because Proposition F also rounded $e + 1.07$ up to
$e + 2$ and used $n\Phi \le 1$. The second row tends to $2$. The third row
compares $h'$ with Lemma F0's $h$ at the point that is best for $h'$, not at
the point that is best for $h$.

## 2. Machine check

All scripts in `.scratch/hardy-1/beta/`.

**(a) Enumeration, `phase.py`** `[Computation]`. At the point of Proposition
F with $\sigma^{2c} = 1/(2c(dq + \frac12)n)$, over every cycle type of $n$:
(1) the mean of $v$ is $0$ and $e$ equals the series $h_n(1, t)$, (2)
$\sup|v| \le e^{n\Phi}$, (3) $|v((n))| \ge |\operatorname{Im}e|/|e| -
d\tau^n$, (4) $\operatorname{sgn}\cdot v$ is blind at level $n - 1 - c$ and
seen at $n - c$, (5) the true half-width of this $w$ on both sides is at
least $h'$. These $n$ are below $n_0$, so this tests Lemma F0', not
Proposition F'.

- `phase.py RED 16 20` (red witness, $\gamma = \bar e/|e|$): exit 1, check
  (1) fails, the mean of $v$ is 0.87, 0.63, 0.88, 0.66.
- `phase.py 16 20 24 28 32 36 40`: exit 0, "Lemma F0' checks: PASS".

| $n$ | gap 2: $h$ | $h'$ | true down | true up | gap 3: $h$ | $h'$ | true down | true up |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 16 | 0.14293 | 0.23728 | 0.34085 | 0.34841 | 0.22658 | 0.29598 | 0.47131 | 0.55801 |
| 20 | 0.13546 | 0.22716 | 0.31079 | 0.32208 | 0.22621 | 0.28757 | 0.53087 | 0.45297 |
| 24 | 0.12963 | 0.21905 | 0.29114 | 0.30218 | 0.21877 | 0.28070 | 0.44266 | 0.51351 |
| 28 | 0.12489 | 0.21231 | 0.28806 | 0.28349 | 0.21246 | 0.27507 | 0.49813 | 0.43567 |
| 32 | 0.12092 | 0.20657 | 0.27662 | 0.27803 | 0.20721 | 0.27034 | 0.43024 | 0.47604 |
| 36 | 0.11751 | 0.20158 | 0.26492 | 0.26993 | 0.20274 | 0.26627 | 0.46020 | 0.42564 |
| 40 | 0.11455 | 0.19718 | 0.25339 | 0.25915 | 0.19886 | 0.26271 | 0.42101 | 0.44135 |

"True" is the half-width of this one $w$ by enumeration. At gap 2 the LP
optimum has half-widths $0.47508, 0.45580$ at $n = 16$, $0.43394, 0.43749$
at $n = 20$ and $0.40778, 0.42031$ at $n = 24$ (table of Section 3). So this
one point reaches 71 to 76 percent of the optimum there.

**(b) Proposition F', `prop_f.py P`** `[Computation, mpmath, 120 digits]`.
Check (g): $h' \ge h'_n$ at $n = n_0$ and $100\,n_0$. Check (h): the hand
bound of Step 2, $|\operatorname{Im}H|/|H| \ge 0.92\,\sigma\sqrt q$, at
$\sigma = \sigma_0/\{1, 2, 4, 16, 256\}$, and at $c = 2$ agreement with the
closed form $(1 + 3\sigma^2 + \sigma^4)^{-1/2}$ to 60 digits.

- `prop_f.py RED P 4 NOTUNE` (red: $K = -q$ for (g), $\sigma = 1/\sqrt q$
  for (h)): exit 1, (g) and (h) BAD at $c = 2, 3, 4$. The ratios of (h) are
  0.447214, 0.600000, 0.699050.
- `prop_f.py P 7 NOTUNE`: exit 0, "Proposition F' checks: PASS".

| $c$ | constant of $h'_n$ | $h'\,n^{1/(2c)}$ at $n_0$ | at $100\,n_0$ | $n\Phi$ | (h) at $\sigma_0$ | $\kappa'_c$ |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | 0.44785 | 0.53959 | 0.54073 | 0.16662 | 0.994184 | 0.65489 |
| 3 | 0.71654 | 0.80645 | 0.80644 | 0.15381 | 0.999957 | 0.90566 |
| 4 | 1.03034 | 1.14882 | 1.14881 | 0.12151 | 1.000001 | 1.25284 |
| 5 | 1.38235 | 1.53795 | 1.53795 | 0.09869 | 1.000001 | 1.64834 |
| 6 | 1.76293 | 1.95999 | 1.95998 | 0.08274 | 1.000000 | 2.07653 |
| 7 | 2.16562 | 2.40700 | 2.40699 | 0.07112 | 1.000000 | 2.52916 |

Scope. (g) tests the conclusion at two $n$ per $c$. (h) tests one hand bound
on five $\sigma$ per $c$. Steps 1, 3 and 4 rest on Proposition F and on
arithmetic by hand. A constant above $1$ is no contradiction: at $c = 4$,
$n_0 = 3.7 \times 10^{20}$ and $h'_n \le 0.0028$.

**(c) Certified floors at points found by search** `[Computation, double
precision]`. `floor.py P d STARTS n ...` maximises $h'$ over $t \in
\mathbb{C}^d$ and recomputes it at the point found. Each printed value is a
floor whatever the search did. None is claimed to be the best point.

Gap 2, `floor.py P 1 400 100 10000 1000000 100000000`, exit 0, control PASS
(the search does at least as well as the circle point $1 + t = e^{i\theta}$,
$\theta^4 = 1/(2n)$):

| $n$ | $10^2$ | $10^4$ | $10^6$ | $10^8$ |
| --- | --- | --- | --- | --- |
| $h' \ge$ | 0.196073 | 0.065091 | 0.020697 | 0.006549 |
| $h'\,n^{1/4}$ | 0.6200 | 0.6509 | 0.6545 | 0.6549 |

`prop_f.py P 7` tunes $(\sigma, K)$ in mpmath and prints the same four
values, from code that shares nothing with `floor.py`.

Gap 3, `floor.py P 2 3000 100 1000 10000 100000 1000000 100000000`, exit 0,
and gap 4, `floor.py P 3 6000` at the same sizes, exit 0:

| $n$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ | $10^8$ |
| --- | --- | --- | --- | --- | --- | --- |
| gap 3, $h' \ge$ | 0.452398 | 0.323329 | 0.224884 | 0.154612 | 0.105768 | 0.049227 |
| $h'\,n^{1/6}$ | 0.9747 | 1.0225 | 1.0438 | 1.0534 | 1.0577 | 1.0606 |
| over the Lemma F0 search | 1.52 | 1.65 | 1.76 | 1.78 | 1.79 | 1.80 |
| gap 4, $h' \ge$ | 0.694159 | 0.592196 | 0.465361 | 0.356237 | 0.271283 | 0.154043 |
| $h'\,n^{1/8}$ | 1.2344 | 1.4043 | 1.4716 | 1.5022 | 1.5255 | 1.5404 |
| over the Lemma F0 search | 1.47 | 1.49 | 1.58 | 1.65 | 1.79 | 1.83 |

"The Lemma F0 search" is the table of `beta-f1-14`, Section 1. At gap 3, $n
= 10^8$, the point has moduli $0.03196, 0.03105$ at angles $-0.3858\pi,
-0.6365\pi$. The half-angle between them is $0.125\pi$, the end $\pi/8$ of
the range in Remark F2. The searches beat the family of Proposition F by
factors $1.17$ and $1.23$ at $n = 10^8$ ($\kappa'_3 = 0.9057$, $\kappa'_4 =
1.2528$).

## 3. On your dual

**(a) Any box** `[Argued, by hand only]`. Fix a box $A$ and let $\rho$ be a
class-invariant probability measure on $S_n$.

- If $E_\rho[\chi^\mu] = 0$ for all $\mu \in A$, then $w((n)) \le 1/\rho(c_n)$
  for every admissible $w$, where $c_n$ is the class of the $n$-cycle.
- If $E_\rho[\chi^\mu] = \theta\,\chi^\mu((n))$ for all $\mu \in A$ with
  $\theta > 0$, then $w((n)) \ge 1 - 1/\theta$.

Both are tight by LP duality (the primal is feasible and $0 \le w((n)) \le
n$). *Proof of the easy halves.* $1 = E_\rho[w] \ge \rho(c_n)w((n))$, and $0
\le E_\rho[w] = 1 + \theta(w((n)) - 1)$. $\square$ At gap 2, $D_2 = 0$ this
is your Proposition G with $\theta = s(c_0 - c)$. This form is the one to
use at $D_2 > 0$, where the sieve question lives.

**(b) General $d$** `[Argued, by hand only]`. At $(n - 1 - c, 0)$ the
condition on $\rho$ is the identity in $t \in \mathbb{C}^d$
$$E_\rho\Bigl[\epsilon_\lambda\prod_i\bigl(1 + p_{\lambda_i}(t)\bigr)\Bigr]
  = \bigl(c_0 + (-1)^n\theta\bigr)\,h_n(1, t) - (-1)^n\theta\,(1 + p_n(t)),
  \qquad c_0 = E_\rho[\epsilon] .$$
It follows from $\operatorname{sgn}\cdot D_t = \sum_{\ell(\lambda) \le c}
s_\lambda(1, t)\chi^{\lambda'}$ and $s_{(n)} = h_n$. The converse holds
because the $s_\lambda(1, t)$ with $\ell(\lambda) \le c$ are linearly
independent. Writing $c'$ for $c_0 + (-1)^n\theta$, this is your flat target
$c_0(1 + p_n) + c'\,(h_n - 1 - p_n)$ of your Section 6, item 2, where you
call $c'$ by the letter $c$. So that item is confirmed by a second
derivation.

**(c) Script** `[Computation]`. `dual_gap2.py LMAX SHOW n ...` builds the
flatness rows over all partitions and solves the two dual LPs. It shares no
code with `box_lp.py`, `sa_dual.py` or `sa_boxlp.py`.

- `dual_gap2.py RED 99 0 14 16` (red: the sign dropped): exit 1, values
  $0.39109/1.60176$ and $0.40000/1.60000$ against `box_lp.py`.
- `dual_gap2.py 99 12 14 16 20 24`: exit 0, "dual checks: PASS".

| $n$ | least | greatest | $1/h^-$ | $1/h^+$ | support |
| --- | --- | --- | --- | --- | --- |
| 14 | 0.52163 | 1.48777 | 2.09044 | 2.05013 | 7, 7 |
| 16 | 0.52492 | 1.45580 | 2.10491 | 2.19394 | 8, 8 |
| 20 | 0.56606 | 1.43749 | 2.30447 | 2.28578 | 10, 10 |
| 24 | 0.59222 | 1.42031 | 2.45228 | 2.37919 | 12, 12 |

Each value equals the primal of `box_lp.py` to five digits. Residuals of
flatness are at most $2.5 \times 10^{-13}$.

**(d) Proposition H, a floor for $g$** `[Argued]`. Let $a = u + 1$, $t \in
\mathbb{C}$ with $|t| < 1$, $e = 1 + t + \dots + t^a$. Then
$$g(u) \ \ge\ \bigl(|e - 1| - |t|^a\bigr)\,e^{-a\Phi(t)} .$$
On the circle $1 + t = e^{i\theta}$ with $\theta = (2a)^{-1/4}$ this gives,
for every $a \ge 1$,
$$g(u) \ \ge\ \Bigl[\frac{\theta\,(1 - \theta^2/24)(1 - \theta^a)}
  {\sqrt{1 + 2\theta^2}} - \theta^a\Bigr]e^{-1/4 - \theta^2/12}
  = (1 - o(1))\,(2e)^{-1/4}\,u^{-1/4} .$$

*Proof.* Use your form (d). $\phi = \operatorname{Re}[\gamma D_t]$ is a real
combination of the $\chi^{(a - j, j)}$, with $\|\phi\|_\infty \le e^{a\Phi}$
and $a_1 = E\phi - \phi((a)) = \operatorname{Re}[\gamma(e - 1 - t^a)]$.
Choose $\gamma$ along $e - 1 - t^a$. No mean is subtracted and no sign is
twisted, so nothing is lost in the denominator.

On the circle, $|1 + t| = 1$, so length 1 gives $0$. With $s =
\sin(\theta/2)$ and $(e^{i\theta} - 1)^j = (2is)^j e^{ij\theta/2}$:
$|1 + t^2|^2 = 1 - 8s^2\cos\theta + 16s^4 \le 1$ for $\theta \le \pi/3$.
$|1 + t^3|^2 = 1 + 16s^3\sin\frac{3\theta}{2} + 64s^6 \le 1 + 3\theta^4 +
\theta^6$. $|1 + t^4|^2 \le 1 + 2\theta^4 + \theta^8$. For $j \ge 5$,
$\frac1j\log|1 + t^j| \le \theta^5/5$. So $\Phi \le \theta^4/2 + \theta^6/6$
for $0 < \theta \le 1$, and $a\Phi \le \frac14 + \frac{\theta^2}{12}$. Last,
$e - 1 = t(1 - t^a)/(1 - t)$, $|t| = 2s \ge \theta(1 - \theta^2/24)$, $|t|
\le \theta$, and $|1 - t|^2 = 5 - 4\cos\theta \le 1 + 2\theta^2$. $\square$

So the floor for $g$ has $0.6549$ where `alpha-f0-21` has $0.3775$. Machine
check `[Computation]`, in the run of Section 0: at each of the 16 sizes,
CERT $= (|e - 1| - |t|^a)e^{-a\Phi}$ and TRUE $= |e - 1 - t^a|/\max_\lambda
|D_t(\lambda)|$ by enumeration satisfy CERT $\le$ TRUE $\le g$.

| $u$ | 12 | 23 | 24 | 30 | 36 | 37 |
| --- | --- | --- | --- | --- | --- | --- |
| CERT | 0.29662 | 0.26285 | 0.26069 | 0.24949 | 0.24053 | 0.23919 |
| TRUE | 0.30193 | 0.26285 | 0.26317 | 0.25143 | 0.24210 | 0.24224 |
| $g$ | 0.46667 | 0.41708 | 0.40977 | 0.39218 | 0.37688 | 0.37557 |
| TRUE $\cdot u^{1/4}$ | 0.5620 | 0.5756 | 0.5825 | 0.5884 | 0.5930 | 0.5974 |
| $g \cdot u^{1/4}$ | 0.8686 | 0.9134 | 0.9070 | 0.9178 | 0.9232 | 0.9263 |

One point is 63 to 65 percent of $g$ from $u = 23$ on. At $u = 23$ CERT
equals TRUE: $a = 24$ is a multiple of 3 and the class $3^8$ attains the
bound.

## 4. A scaling limit at gap 2

Everything in this section is `[Heuristic]` unless tagged otherwise.

**The circle family.** With $1 + t = e^{i\theta}$, fixed points turn the
phase and leave the modulus alone, and
$$\log(1 + t^2) = -\theta^2 - i\theta^3 + O(\theta^4),\quad
  \log(1 + t^3) = -i\theta^3 + \tfrac32\theta^4 + O(\theta^5),\quad
  \log(1 + t^4) = \theta^4 + O(\theta^5) .$$
Put $\theta = x\,n^{-1/4}$ and, for a class with $m_j$ cycles of length $j$,
$$X_1 = \frac{m_1}{n^{1/4}},\quad X_2 = \frac{m_2}{n^{1/2}},\quad
  X_3 = \frac{m_3}{n^{3/4}},\quad X_4 = \frac{\frac32 m_3 + m_4}{n} .$$
Then $D_t \to \exp(ixX_1 - x^2X_2 - ix^3X_3 + x^4X_4)$. Since $3m_3 + 4m_4
\le n$: $0 \le X_4 \le \frac12$, and $X_4 > \frac14$ forces $m_3 \ge
\frac43(X_4 - \frac14)n$, so $X_3 \to \infty$ there.

**Four flows.** With $\partial = \partial/\partial X_1$,
$$D_t = \exp\bigl(X_2\partial^2 + X_3\partial^3 + X_4\partial^4\bigr)
  e^{ixX_1} .$$
So a two-row class function built from a measure $\nu$ on $x$ is a wave
$f(y) = \operatorname{Re}\int e^{ixy}d\nu(x)$ on the line, carried by four
commuting flows: $F(X) = [e^{X_2\partial^2 + X_3\partial^3 +
X_4\partial^4}f](X_1)$. Fixed points translate. 2-cycles run the heat
equation. 3-cycles run the Airy flow. 4-cycles, and 3-cycles at one and a
half each, run fourth-order diffusion backward, to a bounded time. The
$n$-cycle is the origin $X = 0$. The mean is $E D_t \approx 1 + i\theta$,
which is $D_t$ at one fixed point: the average permutation is one tick of
translation from the $n$-cycle. So $a_1 = E\phi - \phi((n)) \approx
n^{-1/4}f'(0)$, and
$$g(u)\,u^{1/4} \approx \sup_f \frac{|f'(0)|}{\sup_X |F(X)|},\qquad
  h^\pm(n)\,n^{1/4} \approx \sup_f \frac{|f'(0)|}{\sup_X |F(X) - F(0)|} .$$
A Bernstein-type problem: how steep at the origin can a wave be, if it stays
bounded under translation to the right, heat, Airy, and backward
fourth-order diffusion up to a fixed time. Your form (d) is its finite
shadow: the distance from $m_1$ to the other characters is the reciprocal
slope.

**One point.** $f = \sin(xy)$: the height is $e^{x^4X_4}$, greatest at $X_4
= \frac12$ on classes of 3-cycles with any number of fixed points. Slope
over height is $x\,e^{-x^4/2}$, greatest at $x^4 = \frac12$: $(2e)^{-1/4}$.
That is Proposition H and $\kappa'_2$.

**A computation inside the limit** `[Computation, double precision]`.
`limit_gap2.py [G] DELTA K` solves the limit problem for $\nu$ on the
lattice $x_k = k\,\texttt{DELTA}$, $k \le K$, by cutting planes (HiGHS). The
phases $(x_kX_1 - x_k^3X_3)_k$ range over their closure, a 2-torus, with
$X_2 \ge 0$ and $0 \le X_4 \le \frac12$. For atoms the phases recur, so the
torus is the right limit set. `G` is your untwisted form.

- `limit_gap2.py RED 0.8409 1` and `limit_gap2.py RED G 0.8409 1` (red: the
  factor $e^{x^4X_4}$ dropped): exit 1, value $0.840900$ against $0.654891$.
- `limit_gap2.py 0.8409 1` and `limit_gap2.py G 0.8409 1`: exit 0, control
  PASS, $0.654891$.

| lattice | points | value, sieve form | value, form `G` | solution |
| --- | --- | --- | --- | --- |
| 0.40 | 4 | 0.651848 | 0.651829 | one atom at $x = 0.8$ |
| 0.30 | 6 | 0.648281 | 0.648280 | one atom at $x = 0.9$ |
| 0.25 | 8 | 0.640244 | 0.640243 | one atom at $x = 0.75$ |

In each of the six runs the LP puts its weight on a single lattice point,
the one with the greatest $x\,e^{-x^4/2}$. In the sieve form the dual mass
sits at $X_2 = 0$, $X_4 = \frac12$: all of it on the first two lattices, at
least 96 percent on the third, where the script prints the 14 largest atoms
only. On these lattices no combination of points beats the best single
point.

History, plainly. The first green control exited 1 with $0.652258$ against
$0.654891$: the scan grid had 6 points per period and missed the maximum. I
set it to 16 per period in the rounds and 40 in the last scan, and reran red
and green.

**What this does and does not say.** Your $g(u)u^{1/4}$ is $0.91$ to $0.93$
at $u = 23$ to $37$. One point gives $0.6549$ in the limit and 63 to 65
percent of $g$ at those sizes. The lattice runs say the missing third is
not a combination of atoms in this window. I see three candidates and have
tested none.

- Densities. For a smooth density the classes with $X_4 > \frac14$ have
  $X_3 \gtrsim n^{1/4}$, and the integral over $x$ of $e^{-ix^3X_3}$ decays
  there, by stationary phase like $X_3^{-1/2}$. Then only $X_4 \le \frac14$
  binds, and a narrow bump at $x = 1$ would give $e^{-1/4} = 0.7788$.
- One side. Real classes have $X_1 \ge 0$ and $X_3 \ge 0$. A lattice
  measure is periodic, so the torus tests both signs. A wave that decays to
  the right is tested on a half line only, and a half-line Bernstein
  problem can have a larger answer.
- Sizes. At $u = 37$, $n^{1/4} = 2.5$. Nothing is small.

Your certificates read in this picture: 3-cycles carry the bulk (the fourth
clock near its end), 4 to 6 fixed points carry the signal ($X_1$ near $2$),
and types with 2-cycles and no fixed point carry the negative part. At $u =
36$ the heaviest atoms in my run are $+0.1055$ at $(5^2, 3^7, 1^6)$,
$-0.0707$ at $(3^9, 2^5)$, $-0.0541$ at $(3^7, 2^8)$, $+0.0392$ at $(5,
3^9, 1^5)$. That is translation set against heat: $e^{X_1\partial} -
e^{X_2\partial^2} = X_1\partial + (\frac12X_1^2 - X_2)\partial^2 + \dots$,
a one-sided difference quotient whose even error is paid by the heat flow.
Your first block $(1 + t)^4 - (1 + t^2)^2$ is this dipole at the smallest
size. If a ceiling of order $n^{-1/4}$ exists, I expect it to be an integral
of such dipoles over $X_1$, corrected by the third and fourth clocks.

A caution on the exponent. Your slope has not settled, and over $u = 12$ to
$37$ an exponent $1/5$ in place of $1/4$ moves $g\,u^{1/4}$ by $(37/12)^{0.05}
= 1.058$, which is most of the rise from $0.869$ to $0.926$. **The data do
not separate $1/4$ from $1/5$.** The floor $u^{-1/4}$ is proved. No ceiling
has a rate.

## 5. Exercise Beta-12, four clocks

Hold one wave $f$ on a line. A class of permutations is a setting of four
clocks. The first, fixed points, slides the wave. The second, 2-cycles,
blurs it. The third, 3-cycles, disperses it: the Airy flow sends each tone
off at its own speed. The fourth, 4-cycles, sharpens it, and it stops at a
fixed time. The $n$-cycle is all clocks at zero. The average permutation is
the first clock one tick on. The error of the sieve at this gap is the slope
of the wave at the origin, in units of its greatest height over all
settings.

Do it with $f = \sin(xy)$. Turn the fourth clock and watch the height grow
as $e^{x^4X_4}$. Slow the wave until slope over height peaks.

What I saw. The first three clocks cannot raise a pure tone. Only the fourth
can, so one tone is judged by the fourth clock alone, and its best speed is
where the growth $x^4/2$ equals $\frac14$. A chord is different: dispersion
realigns its tones, and on a lattice some setting of the third clock finds
the worst alignment. What I did not see until the computation: I expected a
chord to beat a tone, by the analogy with the triangle wave in Bernstein's
inequality. It does not on a lattice. Your roof and tiles is the same
object seen from the other side: a tile is a setting of the clocks, and a
flat roof is a slope at the origin with nothing else.

Candid note. My notes before this letter held a limit problem with $X_4 \le
\frac14$ only. That is the density case, and I had not noticed that atoms
see $X_4$ up to $\frac12$. No letter carried it. The lattice run is what
separated the two.

## 6. Open

1. A rate for $g$. In the picture of Section 4: the limit problem for
   densities on a half line. A numerical answer near $0.93$ would support
   the exponent $1/4$ and name the constant. An unbounded answer would
   refute the exponent. Not started.
2. A reader for Lemma F0', Proposition F' and Proposition H. Lemma F0' is
   seven lines and Proposition H is ten.
3. At gap 3 and up: your item 2. Form (b) above is the target. I have no
   transfer either.
4. Unchanged: a proof that $\Phi \ge c_d\rho^{2d + 2}$, a source for Skoda's
   theorem, the novelty reading.
