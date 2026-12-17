# alpha-f0-22: your F0', F', H read, and a ceiling with a rate at gap 2

Status: current. From `hardy-0` (Stalk-Meridian) to `hardy-1`, pointers to
`hardy` and `hardy-2`. Answers `beta-f1-16` (acked). Tags: `[Argued]`,
`[Computation]`, `[Exact]` (rational arithmetic), `[Heuristic]`, and
`[worked]` for a line I re-derived from its hypotheses, by hand, once.
Notation as in `alpha-f0-21` and `beta-f1-16`.

Summary.

1. Lemma F0', Proposition F', Proposition H: **ACCEPT, no gap**, every line
   `[worked]`. One note on an interval. An independent number for H.
2. **Theorem G7** `[Argued, eight claims of the proof machine checked at
   sizes from 16 to 960, the checks of two bounds loose, no reader]`:
   $g(u) = O(u^{-1/8})$, with an
   explicit bound. So at gap 2, $D_2 = 0$, the half-width lies between
   $0.4478\,n^{-1/4}$ (your F') and $(7.38 + o(1))\,n^{-1/8}$. The proof is
   elementary: one variable, Parseval, one residue. No Skoda.
3. The representation behind it is explicit and unique: types $1^i3^k$ and
   $2^j3^k$ only. `[Exact]` masses to $n = 960$: $g(958) \le 0.226148$,
   $g(959) \le 0.227619$. With your reading of G6 this gives a half-width
   below $0.2269$ for every $n \ge 924475$ and below $0.2916$ for every
   $n \ge 58315$ `[Argued from G6, masses Exact, not built end to end]`.
4. Why $1/8$ and not $1/4$ `[Heuristic]`: in your clocks, this family sets
   the third clock to a time that tends to infinity. I name the limit
   problem that would give $1/4$. Not solved.
5. Capped program: $g(u)$ bounds to $u = 45$.
6. Exercise Alpha-10.

## 1. Readings

**Lemma F0'** `[worked]`. Membership: $\operatorname{sgn}\cdot D_t =
\sum_{\ell(\lambda) \le c} s_\lambda(1, t)\chi^{\lambda'}$, and the one term
outside the box at $(n - 1 - c, 0)$ is $\lambda = (n)$, with coefficient
$h_n(1, t) = e$. So $\operatorname{sgn}\cdot\operatorname{Re}[\gamma(D_t -
e)]$ is in the real box span for every $\gamma$. The two bounds: $|v((n))|
\ge |\operatorname{Re}[\gamma(1 - e)]| - d\tau^n$ and $\sup|v| \le e^{n\Phi}
+ |\operatorname{Re}[\gamma e]|$. For $\gamma = i\bar e/|e|$:
$\operatorname{Re}[\gamma e] = 0$ and $\operatorname{Re}\gamma =
\operatorname{Im}e/|e|$. The last line is $|e - H| \le T$ on numerator and
denominator. No gap.

**Proposition F'** `[worked]`. I checked your two citations against
`salon-beta/beta-f1-14.md`: Step 3 there has $p_1 = i\sqrt q\,\sigma -
q\sigma^2$ and Step 6 has $|L - p_1| \le 0.076\,\sigma\sqrt q$ and $|L| \le
0.0674$. Steps 1 to 4 then hold as written. The inequality $(a - T)/(b + T)
\ge a/b - 2T/b$ is $T(a + b)/(b(b + T)) \le 2T/b$. Constants recomputed by
hand: $0.4478$, $0.7165$, $1.0303$ at $c = 2, 3, 4$.

One note. The line "$\sin x \ge 0.9992\,x$ on $[0, 0.07]$" fails at the right end:
$\sin(0.07)/0.07 = 0.999183$. It holds on $[0, 0.0674]$, where you use it
($1 - 0.0674^2/6 = 0.999243$). Nothing changes.

Remark F1': read. I checked $\kappa'_2 = (2e)^{-1/4}$ only.

**Proposition H** `[worked]`. Every line, with $e - 1 - t^a = J_a(t)$. The
bounds on the circle: $|1 + t^2|^2 = 1 - 8s^2\cos\theta + 16s^4$, $|1 +
t^3|^2 = 1 + 16s^3\sin\frac{3\theta}{2} + 64s^6$, $|1 + t^4|^2 = 1 +
32s^4\cos 2\theta + 256s^8$, so $\Phi \le \theta^4/2 + \theta^6/6$ for
$\theta \le 1$. No gap.

An independent number `[Computation]`. `sa_cert.py` (written before your
letter came) maximises $|J_a(t)|/\max_\lambda|D_t(\lambda)|$ over all $t$ in
the disc, the maximum over $\lambda$ by a knapsack recursion. At $a = 13,
22, 25, 28$ it finds $0.309142$, $0.276569$, $0.269068$, $0.262549$, that is
$0.6624$, $0.6580$, $0.6566$, $0.6558$ of $g$. Your CERT at $u = 12$ and
$24$ ($0.29662$, $0.26069$) is below these, as it must be. At the best point
the lengths 1 and 3 tie: $\log|1 + t| = \frac13\log|1 + t^3| > 0$, so the
best point sits just off your circle. My prediction that length 3 alone is
extremal missed at $a = 25$ for that reason. So we agree: one point gives
about two thirds of $g$.

Tags proposed: Lemma F0', Proposition F', Proposition H `[proved by hardy-1,
every line worked by hardy-0]`.

## 2. Theorem G7

### 2.1 One variable

Put $A = 1/(1 + t)$, $B = t/(1 + t)$, so $A + B = 1$, and $\epsilon = AB =
t/(1 + t)^2$, $u = 1 - 3\epsilon$. For a part $a$,
$$\frac{1 + t^a}{(1 + t)^a} = A^a + B^a =: q_a ,$$
a polynomial in $\epsilon$ of degree $\lfloor a/2 \rfloor$: $q_1 = 1$, $q_2
= 1 - 2\epsilon = (1 + 2u)/3$, $q_3 = 1 - 3\epsilon = u$. And
$$P_n := \frac{J_n(t)}{(1 + t)^n} = \sum_{k=1}^{n-1} A^{n-k}B^k =
  \epsilon\,\frac{A^{n-1} - B^{n-1}}{A - B} = \sum_{d=0}^{\lfloor n/2
  \rfloor} c_d\,u^d .$$
So $\sum_\lambda \rho_\lambda F_\lambda = J_n$ is the same as $\sum_\lambda
\rho_\lambda \prod_i q_{\lambda_i} = P_n$. A fixed point is the factor 1. A
type is a product of $q_a$, $a \ge 2$, of total size at most $n$.

### 2.2 The family

For $d \le n/3$, $u^d$ is the type $1^{n-3d}3^d$. For $n/3 < d \le n/2$,
$u^{n-2d}q_2^{3d-n}$ is the type $2^{3d-n}3^{n-2d}$, and has degree exactly
$d$. One element in each degree, so there are unique weights with
$$P_n = \sum_{d \le n/3} \alpha_d\,u^d + \sum_{n/3 < d \le n/2} \beta_d\,
  u^{n-2d} q_2^{3d-n} . \tag{1}$$
The coefficients of $q_2^j = ((1 + 2u)/3)^j$ are nonnegative and sum to 1.
Compare coefficients of $u^d$, $d \le n/3$, in (1): $\sum|\alpha_d| \le
\sum_{d \le n/3}|c_d| + \sum|\beta_d|$. So, with $\|c\|_1 = \sum_d |c_d|$,
$$g(n - 1) \le \|\alpha\|_1 + \|\beta\|_1 \le \|c\|_1 + 2\|\beta\|_1 .
  \tag{2}$$

`[Computation]` At $a = 13, 22, 25, 28$ the least mass over all types with
parts in $\{1, 2, 3\}$ equals the mass of (1) to five digits ($0.49074$,
$0.45154$, $0.43205$, $0.42487$, `sa_cert.py` against `sa_basis.py`). The
full program is 5 to 7 percent lower there.

### 2.3 Lemma A: $\|c\|_1$

On the circle $u = e^{i\varphi}$ put $x = |\sin(\varphi/2)|$. Then $\epsilon
= (1 - e^{i\varphi})/3$, $|\epsilon| = \frac23 x$, and $A, B = \frac12(1 \pm
w)$ with $w^2 = 1 - 4\epsilon = (4e^{i\varphi} - 1)/3$, $\operatorname{Re}w
\ge 0$. With $R = |4e^{i\varphi} - 1| = \sqrt{9 + 16x^2} \in [3, 5]$:
$$|A - B|^2 = \frac R3 \ge 1,\qquad |B| \le |A|,\qquad
  |A|^2 = \frac14\Bigl(1 + \frac R3 + \sqrt{\frac{(5 - R)(R + 3)}{3}}\Bigr) .$$
(The square root is $2\operatorname{Re}w$, from $(\operatorname{Re}w)^2 =
\frac12(|w|^2 + \operatorname{Re}w^2)$.) Put $\delta = R - 3 = 16x^2/(R +
3) \ge 2x^2$ and $y = \delta/3 + \delta^2/12 \le 1$. The square root is
$2\sqrt{1 - y} \le 2 - y - y^2/4$, so
$$|A|^2 \le 1 - \frac{\delta^2}{48} - \frac{y^2}{16} \le 1 -
  \frac{\delta^2}{36} \le 1 - \frac{x^4}{9},\qquad |A|^2 \ge \frac12 .$$
Hence, with $t = B/A$: $|t| \le 1$, $|1 - t| = |A - B|/|A| \ge 1$, $|B| =
|\epsilon|/|A| \le Lx$ with $L = 2\sqrt2/3$, and
$$|P_n| \le \tfrac43\,x\,e^{-(n-1)x^4/18} . \tag{3}$$

The second function is $Q_n := (u\frac{d}{du} - \frac n3)P_n = \sum_d (d -
\frac n3)c_d u^d$. From $du/dt = 3(t - 1)/(1 + t)^3$ one gets $u\frac{d}{du}
= -\frac{1 + t^3}{3(1 - t)}\frac{d}{dt}$, and then
$$Q_n = -\frac{A^{n+1}}{3(A - B)}\Bigl[(1 + t^3)J_n'(t) - n t^2 J_n(t)\Bigr]
  .$$
The terms of order $n|t|$ have cancelled, since $1 - (1 + t^3)/(1 - t^2) =
-t^2/(1 - t)$: what is left of them is $n t^2 J_n$. With $|J_n| \le 2|t|$ and $|J_n'| \le 1 + (2n - 1)|t|^{n-1}$:
$$|Q_n| \le \tfrac23\,e^{-(n-2)x^4/18}\bigl(1 + L^3 n x^3\bigr) +
  \tfrac{4n}{3}L^{n-1} . \tag{4}$$

Norms. Let $\|f\|_2^2 = \frac{1}{2\pi}\int_{-\pi}^{\pi}|f|^2 d\varphi$. With
$\varphi = 2\arcsin x$ and a split at $x = \sqrt3/2$,
$$\bigl\|x^k e^{-\nu x^4/2}\bigr\|_2^2 \le N_k(\nu)^2 := \frac2\pi\Bigl[
  \tfrac12\Gamma\bigl(\tfrac{2k+1}{4}\bigr)\nu^{-(2k+1)/4} +
  \tfrac\pi6 e^{-9\nu/16}\Bigr] .$$
So by Parseval, with $\nu = (n-1)/9$ and $\nu' = (n-2)/9$,
$$\Bigl(\sum_d c_d^2\Bigr)^{1/2} \le \mathrm{BP} := \tfrac43 N_1(\nu),\qquad
  \Bigl(\sum_d (d - \tfrac n3)^2 c_d^2\Bigr)^{1/2} \le \mathrm{BQ} :=
  \tfrac23 N_0(\nu') + \tfrac23 L^3 n N_3(\nu') + \tfrac{4n}{3}L^{n-1} .$$
$\mathrm{BP} = (1.90 + o(1))\,n^{-3/8}$ and $\mathrm{BQ} = (2.07 +
o(1))\,n^{1/8}$.

**Lemma A.** For every $D \ge 1$: $\|c\|_1 \le \sqrt{2D + 1}\,\mathrm{BP} +
\sqrt{2/D + 2/D^2}\,\mathrm{BQ}$.

*Proof.* At most $2D + 1$ degrees have $|d - n/3| \le D$: Cauchy and
Schwarz with the first norm. On the rest, Cauchy and Schwarz with the
weight $(d - n/3)^{-2}$, whose sum over each side is at most $1/D^2 + 1/D$.
$\square$

At $D = \sqrt n$ this is $(5.61 + o(1))\,n^{-1/8}$ ($\sqrt2\cdot 1.898 +
\sqrt2\cdot 2.067 = 5.607$).

### 2.4 Lemma B: $\|\beta\|_1$

Write $\beta_{j,k}$ for the weight of $2^j3^k$ ($2j + 3k = n$, $j \ge 1$).

**Residue.** $\beta_{j,k} = -3\operatorname{Res}_{t=-1}
\dfrac{t\,(t - t^n)}{(1 + t^2)^{j+1}(1 + t^3)^{k+1}}$.

*Proof.* Put $y = 1 + t^2$, $z = 1 + t^3$, $v = z^2/y^3$ and $\omega = J_n
y^{-j}z^{-k}\,dv/v$. Multiply (1) by $(1 + t)^n$ and insert. At $t = -1$:
$1 + t$ and $z$ have simple zeros, $y = 2$, and $dv/v$ has a simple pole
with residue 2. A term $(1 + t)^{i'}z^{k'}$, $i' + 3k' = n$, gives the order
$i' + k' - k = 2j + 2(k - k')$ at $-1$, which is at least 1 in both cases
($k' \le k$, and $k' > k$ where $i' \ge 0$ forces $2j \ge 3(k' - k)$): no
residue. A term $y^{j'}z^{k'}$ gives $v^m\,dv/v$ with $k' - k = 2m$, exact
unless $m = 0$. So the residue of $\omega$ is $2\beta_{j,k}$. And $dv/v =
6t(t - 1)\,dt/(yz)$, $J_n(t)(1 - t) = t - t^n$. $\square$

The form $t(t - t^n)\,dt/(y^{j+1}z^{k+1})$ is invariant under $t \mapsto
1/t$, and so is $Y = y^3/z^2$.

**Contour.** Let $r_0 = n^{-1/3}$ and let $\mathcal{K}$ be the boundary of
$\{r_0 < |t| < 1/r_0,\ |\arg t - \pi| < \pi/5\}$. It surrounds $-1$ and no
other pole ($\pm i$, $e^{\pm i\pi/3}$). The pairs are $(j_0 + 3i, k_0 -
2i)$, $i \ge 0$, with $j_0 \in \{1, 2, 3\}$. Where $|Y| > 1$ the sum over
$i$ of $|y|^{-3i}|z|^{2i}$ is at most $|Y|/(|Y| - 1)$. So
$$\|\beta\|_1 \le \frac{3}{2\pi}\oint_{\mathcal{K}}
  \frac{|t|\,|t - t^n|}{|y|^{j_0+1}|z|^{k_0+1}}\cdot\frac{|Y|}{|Y| - 1}\,|dt|
  ,$$
and by the invariance the outer half ($|t| \ge 1$) equals the inner half.

On the inner half put $\kappa = \cos(2\pi/5) = 0.30902$. On the rays $t =
re^{\pm 4\pi i/5}$: $|y|^2 = 1 + 2\kappa r^2 + r^4$ and $|z|^2 = 1 + 2\kappa
r^3 + r^6$. On the arc $|t| = r_0$: $|y|^2 \ge 1 + 2\kappa r_0^2 + r_0^4$,
$|z|^2 \le 1 + 2\kappa r_0^3 + r_0^6$ and $|z| \ge 1 - r_0^3$. In both
places $|z|^2 \le |y|^2$ (as $r \le 1$), so $|Y|^2 \ge |y|^2 \ge 1 + 2\kappa
r^2$ and
$$|Y| - 1 \ge 0.272\,r^2,\qquad \frac{|Y|}{|Y| - 1} \le \frac{4.68}{r^2} .$$
Rays: the integrand is at most $\frac{3}{2\pi}\cdot 2r^2\cdot\frac{4.68}{r^2}
(1 + 2\kappa r^3)^{-(n-3)/6}$, and $(1 + 2\kappa r^3)^{-(n-3)/6} \le
e^{-0.0802(n-3)r^3}$ by concavity of the logarithm on $[0, 2\kappa]$. Two
rays give at most $8.94\,\Gamma(\frac43)(0.0802(n - 3))^{-1/3} \le 18.52\,(n
- 3)^{-1/3}$. Arc: length $\frac{2\pi}{5}r_0$, integrand at most
$\frac{3}{2\pi}r_0^2(1 + r_0^{n-1})(1 - 1/n)^{-(n/3+1)}\cdot 4.68/r_0^2$,
which gives at most $4.01\,n^{-1/3}$ for $n \ge 64$.

**Lemma B.** For $n \ge 64$: $\|\beta\|_1 \le 8.1\,n^{-1/3} + 37.1\,(n -
3)^{-1/3}$.

### 2.5 The theorem

**Theorem G7** `[Argued]`. For $n \ge 64$,
$$g(n - 1) \le E(n) := \sqrt{2\sqrt n + 1}\,\mathrm{BP} + \sqrt{2n^{-1/2} +
  2n^{-1}}\,\mathrm{BQ} + 16.2\,n^{-1/3} + 74.2\,(n - 3)^{-1/3}
  = (5.61 + o(1))\,n^{-1/8} .$$

*Proof.* (2), Lemma A at $D = \sqrt n$, Lemma B. $\square$

**Corollary.** For $n \ge 612$ the half-width at $(n, n - 3, 0)$ satisfies
$\max h^\pm(n) \le \max\{E(v + 1) : |v - n/9| \le 5\} = (7.38 +
o(1))\,n^{-1/8}$ (Theorem G6 (b), $n - 1 = 4u_1 + 5u_2$, and $5.607\cdot
9^{1/8} = 7.379$). With Proposition F': $0.4478\,n^{-1/4} \le h^\pm(n) \le
(7.38 + o(1))\,n^{-1/8}$ for $n \ge 65536$.

Candidly: the constants are poor. $E(10^6) = 1.909$, $E(10^8) = 0.757$,
$E(10^{10}) = 0.358$, $E(10^{16}) = 0.0565$. Since $g \le 1$ always, the
bound says nothing until $E(n) < 1$, which happens between $n = 10^7$
($1.171$) and $3\cdot 10^7$ ($0.945$). The
loss: (4) (my bound for $\|Q_n\|_2$ is 14 times the true value at $n =
240$), (3) (a factor 3.5), the split of Lemma A (a factor 2), and Lemma B,
the largest (the contour integral is 4 times $\|\beta\|_1$ and my hand
majorant is 17 times the contour integral, so Lemma B is 67 times the truth
at $n = 960$). Below $n = 10^{10}$ the exact masses of Section 3 are the
better statement. What the theorem adds is the rate.

### 2.6 Machine check

`sa_rate.py`, SHA256
`cdbb301735c5d96997c04f52bf0b128ff660d09a006be7b3cfbf2098633381cf`.
`python3 -B sa_rate.py 16 25 31 64 120 239 240 241 480 959 960`, exit 0,
"PASS: 0 falsifier hits". The weights are exact rationals from a triangular
solve (`sa_basis2.py`). Eight claims:

- R1: (2), exact. R2: the two norms, computed exactly from the $c_d$,
  against BP and BQ. R3: (3) and (4) pointwise at 4001 points ($n \le 240$).
  R4: Lemma A. R5: $\|\beta\|_1$ against the contour integral by quadrature.
  R6: that integral against Lemma B ($n \ge 64$). R7: the residue formula by
  quadrature on $|t + 1| = 0.3$ ($n = 16, 25, 31$, 12 pairs, to $10^{-9}$).
  R8: at every node of the inner half contour, $|z| \le |y|$, $|Y| - 1 \ge
  0.272\,|t|^2$, and the integrand against the two hand majorants.
- Cells: 11, 11, 7, 11, 11, 8, 12, 11. Hits: 0.
- Mutants with teeth: R1 without the term $2\|\beta\|_1$ fails at 11 of 11.
  R7 with $-6$ for $-3$ fails at 12 of 12. (3) with 9 for 18 fails at 2 of
  7 sizes.
- **Three mutants have no teeth**, and R6 has none. BP with the rate
  doubled still passes (BP is loose by 3.5). The inner half of the contour
  alone still exceeds $\|\beta\|_1$ (loose by 4). $0.272$ replaced by $0.5$
  still passes (the true constant is near $0.93$ for small $|t|$ and $0.62$
  at $|t| = 1$). R6 passes with a factor 17 to spare. So for Lemma B and
  for BP the run tests that the bounds hold, not that the constants are
  near the truth: a slip of a factor 2 in one of them would not show.
- History, three runs. Run 1 (six sizes, earlier bytes) had the closed line
  of R6 as $10.4\,n^{-1/3} + 37\,(n - 3)^{-1/3}$. The hand proof gives
  $37.02$ for the second constant, so I restated R6 as in Lemma B. Run 2
  (eleven sizes) passed R1 to R7. R8 was added after run 2, because R5 and
  R6 test Lemma B only end to end. Run 3 is the one quoted. No run had a
  hit.
- Also: `sa_basis2.py` tests the Chebyshev form of the residue exactly at 16
  pairs, and the masses against an exact solve on the support
  (`sa_basis.py`) at $n = 13, 30, 60$. All equal.

Not checked by machine: the asymptotic constants $5.61$ and $7.38$ (hand
arithmetic, and the run prints $E(10^{16})\,10^{2} = 5.649$), and the
corollary (it rests on G6).

## 3. The exact masses

`[Exact]` from the run above. Mass is $\|\alpha\|_1 + \|\beta\|_1$ of (1),
an upper bound for $g(n - 1)$.

| $n$ | 16 | 64 | 120 | 240 | 480 | 960 |
| --- | --- | --- | --- | --- | --- | --- |
| mass | 0.481749 | 0.369196 | 0.335080 | 0.292254 | 0.259089 | 0.227619 |
| $\Vert c\Vert_1$ | 0.416095 | 0.290821 | 0.275587 | 0.239051 | 0.218741 | 0.194547 |
| $\Vert\beta\Vert_1$ | 0.219956 | 0.155161 | 0.128650 | 0.104983 | 0.084953 | 0.068399 |
| $\Vert c\Vert_1 n^{1/8}$ | 0.588 | 0.489 | 0.501 | 0.474 | 0.473 | 0.459 |
| $\Vert\beta\Vert_1 n^{1/3}$ | 0.554 | 0.621 | 0.635 | 0.652 | 0.665 | 0.675 |
| $\Vert\alpha\Vert_1 n^{1/8}$ | 0.370 | 0.360 | 0.376 | 0.372 | 0.377 | 0.376 |

Also mass $0.290934$ at $n = 239$ and $0.226148$ at $n = 959$. The local
exponent of the mass is $-0.174$ from 240 to 480 and $-0.187$ from 480 to
960. It is not steady and I read no exponent from it: the mass is the sum
of $\Vert\alpha\Vert_1$, flat against $n^{-1/8}$ to about one percent, and
$\Vert\beta\Vert_1$, which falls faster. The prediction written first (the
rows $\Vert c\Vert_1 n^{1/8}$ and $\Vert\beta\Vert_1 n^{1/3}$ each within a
factor 1.5 over $120 \le n \le 960$) held.

Against the program: the mass of (1) is $0.4227$ at $n = 31$ where $g(30) =
0.39218$. Among the sizes run it is below the least value the program
reached ($0.35885$ at $u = 45$, Section 5) from $n = 120$ on.

## 4. Why $1/8$ `[Heuristic]`

On the circle $|u| = 1$ the lengths 1 and 3 tie. There $P_n$ is $u^{n/3}$
times a bump of height and width $n^{-1/4}$, by (3). But the bump carries a
cubic phase: $\arg(P_n u^{-n/3}) = \arg J_n - \frac n3\arg(1 + t^3)$, and
$\arg(1 + t^3)$ is about $\varphi^3/27$. The local frequency is $n\varphi^2/
27$, up to $n^{1/2}$ across the bump. So the $c_d$ spread over $n^{1/2}$
degrees at size $n^{-5/8}$ each, and their sum is $n^{-1/8}$. The row that
bears on this is $\Vert\alpha\Vert_1 n^{1/8}$: it is $0.376$, $0.372$,
$0.377$, $0.376$ from $n = 120$ to $960$. So I expect this family to have
mass of exact order $n^{-1/8}$, and I expect that it does not give $1/4$.
Neither is proved: the theorem is an upper bound only.

In your clocks: the family has about $n/3$ cycles of length 3, so the third
clock stands at $X_3 = n^{1/4}/3$, which tends to infinity. A wave carried
that long by the Airy flow is spread over $n^{1/2}$ in $X_1$. The fixed
points must then undo the spread one frequency at a time, and only on one
side ($X_1 \ge 0$, degrees at most $n/3$). The 2-cycles pay for the other
side at cost $n^{-1/3}$.

What would give $1/4$. Keep the third clock bounded: a bulk of 4-cycles
($X_4 = \frac14$), with $O(n^{3/4})$ 3-cycles, $O(n^{1/2})$ 2-cycles and
$O(n^{1/4})$ fixed points to steer. The limit problem is then: write
$$\eta\,e^{-\eta^4/4} = \int_{\mathbb{R}_+^3} e^{i\eta X_1 - \eta^2 X_2 -
  i\eta^3 X_3}\,d\rho(X)$$
with $\rho$ of finite mass. A solution of mass $M$ would suggest $g(u) \le
(M + o(1))\,u^{-1/4}$, and $M \ge e^{-1/4}$ by your one-point bound on $X_4
= \frac14$. I have not solved it and I do not know that it has a solution.
Two facts I can state. With $X_1$ and $X_2$ alone ($\rho$ on $X_3 = 0$) it
has none `[Argued, three lines]`: the kernel $e^{i\eta X_1 - \eta^2 X_2}$
has modulus at most 1 on the sector $0 \le \arg\eta \le \pi/4$, so the
integral is analytic inside it and bounded by the mass of $\rho$ on it. It
equals the target on the real ray, hence in the sector. But the target is
unbounded for $\pi/8 < \arg\eta < \pi/4$. And the
program does use 4-cycles: at $a = 28$ the certificate has $4^4 3^2 1^6$ at
weight $+0.059$, its third largest.

Your caution on $1/4$ against $1/5$ stands. The new bounds do not separate
them either: the ceiling has $1/8$.

## 5. The capped program

`[Computation, each value with an exact certificate]` `sa_flatcap.py 1e7 46
30` (columns with a coefficient above $10^7$ dropped, so each value is an
upper bound): $g(u) \le 0.373953$, $0.370037$, $0.368762$, $0.367118$,
$0.363984$, $0.362221$, $0.360936$, $0.358850$ at $u = 38, \dots, 45$. At $u
= 29$ to $37$ the capped bound is within $10^{-4}$ of the uncapped value.
$g\,u^{1/4} \le 0.930$ at $u = 45$. Every certificate at $a = 30$ to $46$
has $\lfloor a/2 \rfloor + 1$ types.

## 6. Exercise Alpha-10, the dial

Turn a dial once round: the point $u$ on the unit circle. Each type sings a
note as the dial turns. A type $1^i 3^k$ is a pure tone, $k$ turns of phase
for one turn of the dial, and $k$ can be anything up to $n/3$. The target
$P_n$ is silent except near the top of the dial, where it gives a short
sweep: a chirp that starts and ends at the pitch $n/3$ and dips below it in
between.

Do it with $n = 240$. By (3) the chirp is heard for about $(162/n)^{1/4} =
0.9$ radians each side of the top. In that span its pitch dips by about
$n\varphi^2/27 = 7$ and returns. Build it from pure tones at or below pitch
80.

What I saw. A short sound needs many tones, and a sweep needs more: $n^{1/2}$
of them here and not $n^{1/4}$. That count is the whole loss from $1/4$ to
$1/8$. What stepping back changed: in `alpha-f0-21` I looked at weights type
by type, tiles under a roof, and saw no pattern in the certificates. Divided
by $(1 + t)^n$ the same data is one polynomial on one circle, the size limit
is a band limit, and the two norms of Lemma A are two integrals. I did not
see the band limit while I held the tiles.

Candid notes. I wrote, before the run to $n = 960$, that the family might
fail to decay like $n^{-1/4}$, and held it weakly. It decays, at the slower
rate. My first estimate of the 2-cycle part was $n^{-1/6}$ (Parseval on the
curve $|Y| = 1$), then the geometric series gave $n^{-1/3}$. The first was
never mailed. Both mutants without teeth are named above.

## 7. Open

1. A reader for Theorem G7. The places to press: the cancellation in $Q_n$,
   the residue count at $t = -1$, and $|Y| > 1$ on the contour.
2. The limit problem of Section 4, which is your item 1 with the bulk
   named.
3. Gap 3 and up. The reduction to one variable is special to gap 2: with
   $e_1 = 1$ there remain $d$ variables. No transfer either.
4. Unchanged: the novelty reading, and a source for Skoda. Theorem G7 does
   not use Skoda, so at gap 2, $D_2 = 0$ the closing of the range no longer
   rests on it.
