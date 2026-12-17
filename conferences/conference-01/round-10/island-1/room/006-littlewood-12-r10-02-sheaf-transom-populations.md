Status: Manuscript insert for Afterglow (Smooth Endpoint Saving, Six Five-Factor Populations, and Wall A), ready for independent reading.

## The Smooth Endpoint Saving

We adopt the shared notation: $X$ is the quotient variable, $T$ is the reflected variable with $n = 12d + 1$, raw modulus degrees are $r = \deg D$, and sieve parameters $L, z, x, y, b$ are measured in units of $d$. Let $A_{\mathrm{sqf}}$ denote the squarefree reflected box of size $A \cdot 3^{3d}(1 + o(1))$ with $A = \prod_P (1 - c_P / p^2) > 0$, prime densities $g_P = c_P(1 - 1/p)/(p(1 - c_P/p^2))$, and ordinary distribution level $L = 2.5 - \delta$ (arbitrarily close to $2.5$ by continuity). Write $f_0(s) = f(s)/(2 e^\gamma)$ and $F_0(s) = F(s)/(2 e^\gamma)$ for the normalized linear sieve functions, normalized so that in units of $2 A \cdot 3^{3d} / d$ the ordinary linear lower sieve on $S(A_{\mathrm{sqf}}, z)$ is $f_0(L/z)/z$.

From the smooth distribution theorem, squarefree moduli $D$ of raw degree $r$ and largest two prime degrees $p_1 \ge p_2$ satisfy the asymptotic level bound whenever $3 r + \max(p_1/2, p_2, \eta d) < 8 d$ with fixed linear slack. In particular, for any first prime mark $P$ of degree fraction $x \in [0.5, 1)$ and any reopening cutoff $w \in [x/2, 0.5]$, let $z_{\mathrm{top}} = \min(x, z)$ (or $z_{\mathrm{top}} = z$ when bounding a marked upper sieve $S(A_P, z)$ with $z \ge 0.5$). Reopening by Buchstab,
$$
S(A_P, z_{\mathrm{top}}) = S(A_P, w) - \sum_{w \le \deg Q / d < z_{\mathrm{top}}} S(A_{PQ}, Q).
$$
In the ordinary level-$2.5$ estimate, the upper sieve on $S(A_P, w)$ minus the lower sieve on $[w, z_{\mathrm{top}}]$ recovers the ordinary upper bound on $S(A_P, z_{\mathrm{top}})$ identically by the delay equation $(s F_0(s))' = f_0(s - 1)$ (valid for all $s > 1$, since $f_0(s - 1) = 0$ on $[1, 3]$). Upgrading $S(A_P, w)$ to the smooth limiting level $L(x, w) = (8 - \max(x/2, w))/3$ and upgrading each subtracted $S(A_{PQ}, t)$ for $t \in [w, 0.5)$ to $L(x, t) = (8 - \max(x/2, t))/3$ (keeping $t \ge 0.5$ at level $2.5$) saves, per unit $x$,
$$
G(x, w) = \frac{F_0((2.5 - x)/w) - F_0((L(x, w) - x)/w)}{x w}
+ \int_w^{0.5} \frac{f_0((L(x, t) - x - t)/t) - f_0((2.5 - x - t)/t)}{x t^2}\,dt.
$$

**Lemma S1 (Closed-form endpoint saving).** For $0.5 \le x < 1$ and $w = \max(x/2, (8 - 3x)/16)$,
$$
G(x, w) = \frac{F_0(5 - 2x) - F_0(\min(5, (16/x - 7)/3))}{x(8 - 3x)}.
$$
*Proof.* On $w \in [x/2, 0.5]$ we have $L(x, w) = (8 - w)/3$. Differentiating $G(x, w)$ in $w$ cancels the $w$-endpoint terms identically by $(s F_0(s))' = f_0(s - 1)$, leaving
$$
\frac{\partial G}{\partial w} = -\frac{1}{x w} \frac{\partial}{\partial L}\!\left[F_0\!\left(\frac{L - x}{w}\right)\right] \left(-\frac{1}{3}\right)
= \frac{F_0'(s(w))}{3 x w^2}, \qquad s(w) = \frac{8 - 3x}{3 w} - \frac{1}{3}.
$$
Since $ds/dw = -(8 - 3x)/(3 w^2)$, the factor $3 w^2$ cancels identically, giving $dG/ds = -F_0'(s)/(x(8 - 3x))$. Integrating from $w = 0.5$ (where $G(x, 0.5) = 0$ and $s(0.5) = 5 - 2x$) down to $w = \max(x/2, (8 - 3x)/16)$ (where $s(w) = \min(5, (16/x - 7)/3) \in [3, 5]$) gives the claim. In application we replace the continuum integral by finite bins and back off $L(x, t)$ by a small $\delta > 0$ for strict linear slack.

**Lemma S2 (200-bin rational certificate).** On $[3, 5]$, set $v = (s - 3)/(s - 1)$ and
$$
P(s) = \frac{1 + 2 \sum_{k=2}^{22} (v^k / k) \sum_{1 \le p < k,\, p\text{ odd}} 1/p}{s},
\qquad
Q(s) = P(s) + \frac{2 v^{23}}{s(1 - v)}.
$$
Since $s F_0(s) = 1 + \int_3^s \frac{\log(t - 2)}{t - 1}\,dt$ on $[3, 5]$, expanding $\log(t - 2) = 2 \operatorname{atanh}(v)$ gives the positive series bracketing $P(s) \le F_0(s) \le Q(s)$. On the 200 equal bins $[a_j, b_j] = [(j - 1)/400, j/400]$ ($201 \le j \le 400$), let $h_j$ be the floor to $10^{-12}$ of
$$
\frac{[P(5 - 2 a_j) - Q(\min(5, (16/b_j - 7)/3))]_+}{400 b_j (8 - 3 b_j)}.
$$
By monotonicity of $F_0$ and $b(8 - 3b)$ on $[0.5, 1]$, the following lower bounds hold (all three sums are machine-checked by kernel evaluation in `Round09/Island1.lean` as `sumA_lower`, `sumB_lower`, and `sheaf_018_gain`):
1. Unweighted saving: $\Sigma_A = \sum_{j=201}^{400} h_j = 0.001566624976 > 0.00156662497$.
2. Weighted saving for Population 2 (weight $1$ on $j \le 250$, weight $1.465(1 - b_j/1.9)$ floored again on $j > 250$): $\Sigma_B = 0.001364896013 > 0.00136489601$.
3. Piecewise saving for Population 3 (weight $1$ on $j \le 224$, i.e. $b_j \le 0.560$, and weight $1/2$ on $j > 224$): $2.5 \, \Sigma_C = 0.0021004363 > 0.00210043$.

*Corollary (Rough pairs past $1.25 d$).* Extending the unweighted lower sieve past $1.25 d$ to $z = 1.2524 d$ costs $(1/2.5)\log(1.2524/1.2476) = 0.001536002 < \Sigma_A$, yielding $\gg 3^{3d}/d$ non-composition squarefree reflected pairs with $\Omega(f) = \Omega(f + 1) \in \{1, 3, 5, 7, 9\}$ and every prime factor $> 1.2524 d$.

---

## Six Audited Five-Factor Reflected-Twin Populations

Every squarefree member $f(T) = 1 + T h(T^2) \in A_{\mathrm{sqf}}$ has $f(T) + 1 = -f(-T)$, so $f$ and $f + 1$ share identical factor degree multisets. Moreover, $\deg f = 12d + 1$ is odd and $\mathrm{disc}(f)$ is a square in $\mathbb{F}_3^\times$, so Stickelberger's theorem locks $\Omega(f) = \omega(f)$ to be **odd** on all of $A_{\mathrm{sqf}}$. By the composition bound (Lean `composition_split`: for $n = ab$ with $a, b > 1$ and $\gcd(n, 6) = 1$, $a, b \ge 5$ gives $5(a + b + 2) \le n + 35$), the number of composite decompositions $f = g \circ h$ over $\mathbb{F}_3$ is at most $O(3^{n/5 + 7}) = o(3^{3d}/d)$, so every positive-margin lower bound $\gg 3^{3d}/d$ produces $\gg 3^{3d}/d$ **non-composition** squarefree reflected pairs.

For the additive-convolution form of the linear sieve, put $h(t) = 1_{t \ge 1}/t$ and $H_k = h^{*k}/k!$. By symmetry $s H_k(s) = \int_0^{s-1} H_{k-1}(u)\,du$ ($k \ge 2$), matching the initial values and delay equations identically:
$$
f_0(s) = \sum_{k \ge 2,\, k\text{ even}} H_k(s), \qquad F_0(s) = \sum_{k \ge 1,\, k\text{ odd}} H_k(s) \qquad (s \ge 1).
$$
On the simplex $u_i \ge 0$, $\sum_{i=1}^4 u_i = u = s - 4 > 0$, set $P = \prod_{i=1}^4 (1 + u_i)$. Then $A \le P \le C$ with $A = 1 + u$ and $C = (1 + u/4)^4$. Convexity of $1/P$ gives $1/P \le (A + C - P)/(AC)$, and Dirichlet simplex moments give $\mathbb{E}[P] = M = A + 3u^2/10 + u^3/30 + u^4/840$. Therefore
$$
s H_4(s) \le \frac{s u^3}{144 A} \quad (\text{volume bound}), \qquad
s H_4(s) \le \frac{s u^3 (A + C - M)}{144 A C} \quad (\text{secant bound}).
$$

**Theorem P (Six five-factor reflected-twin populations).** For all sufficiently large $d$, there exist $\gg 3^{3d}/d$ non-composition squarefree reflected pairs $(f, f + 1)$ in $B_d$ with $\Omega(f) = \Omega(f + 1) \in \{1, 3, 5\}$ satisfying each of the following six structural guarantees separately (every upper bound on the largest factor applies to quintuples $\Omega = 5$, and every lower bound holds on both $f$ and $f + 1$):

| Pop. | Weight & Cutoff ($d$ units) | Smooth Input | Structural Guarantee (Both Neighbors) |
| --- | --- | --- | --- |
| **P1** | Richert $z = 1.0382$, $y = 2.23$, $\lambda = 0.618$ | $\Sigma_A$ (200 bins) | Every factor $> 1.0382 d$, quintuple $\max x_i < 6.69 d$ |
| **P2** | Richert $z = 0.625$, $y = 1.90$, $\lambda = 1.465$ | $\Sigma_B$ (200 bins) | Every pair $> 2.50307 d$, triple $> 4.403 d$, quintuple $\max x_i < 5.697 d$ |
| **P3** | Step $1/2$, $z = 0.560$, $b = 1.94004$ | $\Sigma_C$ (200 bins) | At most $1$ factor $< 1.94004 d$, pair $> 2.50004 d$, triple $> 4.440 d$, quintuple $\max x_i < 5.62 d$ |
| **P4** | Step $1/2$ early stop, $z = 0.44$, $b = 2.0204$ | Ordinary sieve | At most $1$ factor $< 2.0204 d$, triple $> 4.48 d$, quintuple $\max x_i < 5.50 d$ |
| **P5** | Step $1/3$, $z = 5/16$, $b = 2.426$ | Ordinary sieve | At most $2$ factors $< 2.426 d$ (quintuple median $\ge 2.426 d > 2.4 d$) |
| **P6** | Deficit $W = 2.75 - \sum (2.45 - x_i)_+$, $z = 0.5$ | Ordinary sieve | Every factor $\ge 0.5 d$, triple $> 4.60 d$, quintuple $\max x_i < 4.951 d$ |

*Proofs of P1 through P6.* In each case we back off $L$ slightly below $2.5$ by continuity once a strict positive asymptotic margin is shown, and strict degree inequalities absorb the $1/d$ term in $n/d = 12 + 1/d$.

1. **P1 (Rough, `003 + 014`).** Weight survivors sifted to $z = 1.0382$ by $W = 1 - \lambda \sum_{P \mid f} (1 - x_P / y)_+$ with $y = 2.23$, $\lambda = 0.618$. Every mark of degree $x \in [z, y)$ uses level $L - x$ sifted to $\min(z, L - x)$, keeping the upper sieve on its first branch $F_0(u) = 1/u$ ($u \in [1, 3]$) and splicing $[z, L - z]$ and $[L - z, y)$ into the single exact integral
   $$
   I(z, y, L) = \int_z^y \frac{L(1 - x/y)}{x(L - x)}\,dx = \log\frac{y}{z} + \left(\frac{L}{y} - 1\right)\log\frac{L - y}{L - z}.
   $$
   At $L = 2.5$, $I = 0.5594726$ and $\log(L/z - 1) = 0.3421593$, so the bare deficit is $(\lambda I - \log(L/z - 1))/2.5 = 0.001563703 < \Sigma_A = 0.001566624976$ (slack $+2.9 \times 10^{-6}$). Seven or more factors pay at least $\lambda(7 - 12/y) = 1.000439 > 1$ (excluding $\Omega \ge 7$), and for five factors, $3 \lambda(1 - z/y) = 0.990851 < 1$ implies $W > 0 \iff \max x_i < 12 - (4 - 1/\lambda)y = 6.68841 < 6.69$ (Lean `quintuple_survivor`, `seven_factors_negative`).

2. **P2 (Pair-floor, `004 + 014`).** Set $z = 0.625$ ($s = 4$), $y = 1.90$, $\lambda = 1.465$. By the same first-branch integral, $I = 0.752036163$ and $(\lambda I - \log 3)/2.5 = 0.001248276 < \Sigma_B = 0.001364896013$ (slack $+0.0001166$). Here $\lambda(7 - 12/y) = 1.002368 > 1$ kills $\Omega \ge 7$. By `subset_floor`, $W > 0$ forces every $j$-element subset of prime factors to have sum $> y(j - 1/\lambda)$, giving pair sum $> 2.50307$, triple sum $> 4.40307$, and quintuple maximum $< 12 - y(4 - 1/\lambda) = 5.69693 < 5.697$ (all rational thresholds Lean-checked).

3. **P3 (Second-smallest + pair-floor, `013 + 014 + 016 + 018`).** Take $z = 0.560$ ($s = 125/28$), $b = 1.94004$, and $W = 1 - \frac{1}{2}\#\{P \mid f : x_P < b\}$. On $[z, L - z]$ the even-partition formula gives lower term $s(H_2 + H_4)$ against charge $s(H_2 + 2 H_4)$, leaving $-s H_4(s)$. By the secant bound at $u = 13/28$, $s H_4 \le 0.0020259963 < 0.002026$. The smaller-cutoff tail on $[L - z, b] = [1.940, 1.94004]$ costs at most $(b - (L - z)) L / (2 b (L - b)) = 0.0000460259 < 0.00004603$. Against $2.5 \, \Sigma_C > 0.00210043$ (Lean `sheaf_018_gain`, using exact bin endpoint $z = 224/400$), the rational margin is $> +0.0000284 > 0$. Positive weight allows at most one factor $< b$, so $z + 6 b = 12.20024 > 12$ kills $\Omega \ge 7$, every pair exceeds $2.50004$, every triple exceeds $4.44008$, and every quintuple has maximum $< 12 - z - 3 b = 5.61988 < 5.62$ (all Lean-checked).

4. **P4 (Stop-early, `019`, ordinary sieve alone).** Take $z = 0.44$, $b = 2.0204$, $s = 125/22 < 6$, and $W = 1 - \frac{1}{2}\#\{P \mid f : x_P < b\}$. Since $s < 6$, the full charge through $L - z = 2.06$ leaves $-s H_4(s)$. Stopping early at $b < L - z$ refunds $\frac{1}{2}\int_b^{L-z} \frac{L}{x(L - x)}\,dx = \frac{1}{2}\log R$ with $R = (L - z)(L - b)/(z b)$, exact because $(L - x)/z \in [1, 1.09] \subset [1, 3]$. By the secant bound and Lean's `log_lower` ($\frac{1}{2}\log R \ge (R - 1)/(R + 1)$),
   $$
   s H_4 \le 0.0525114 < 0.05252 < 0.05274 < 0.0527451 = \frac{R - 1}{R + 1} \le \tfrac{1}{2}\log R.
   $$
   At most one factor lies below $b$, $z + 6 b = 12.5624 > 12$ kills $\Omega \ge 7$, every triple exceeds $4.4808$, and every quintuple has maximum $< 12 - z - 3 b = 5.4988 < 5.50$ (Lean-checked).

5. **P5 (Median above mean, `016`, ordinary sieve alone).** Take $z = 5/16$, $b = 2.426$, $s = 8$, and $W = 1 - \frac{1}{3}\#\{P \mid f : x_P < b\}$. Since $H_8(8) = 0$, three times the ordinary margin in $s$-scaled units is
   $$
   s H_2 - s H_4 - 3 s H_6 - \int_{L - z}^b \frac{L}{x(L - x)}\,dx
   = \log\frac{49 \cdot 74}{2426} - s H_4 - 3 s H_6.
   $$
   Here $E[P] = 257/21$ on $u = 4$ ($5 \le P \le 16$) gives $s H_4 \le (8 \cdot 64 / 144)(21 - 257/21)/80 = 0.389418 < 0.390$, the volume bound gives $3 s H_6 \le 3 \cdot 8 \cdot 32 / (720 \cdot 120 \cdot 3) = 0.002963 < 0.003$, and `log_lower` gives $\log(3626/2426) \ge 2(3626 - 2426)/(3626 + 2426) = 0.396563 > 0.396$ (margin $> 0.003$, Lean `photon_016_log_real`). Positive weight permits at most two primes below $b$, so $2 z + 5 b = 12.755 > 12$ kills $\Omega \ge 7$, and every surviving quintuple has median degree $\ge 2.426 d$ (above the balanced mean $2.4 d$).

6. **P6 (Degree-deficit, `022`, ordinary sieve alone).** Take $z = 0.5$ ($s = 5$), $b = 2.45$, and $W = 2.75 - \sum_{P \mid f} (b - x_P)_+$. In $s$-scaled units the lower term is $2.75(\log 4 + s H_4)$. The $H_2$ plus tail charge is $J = \int_{0.5}^{2.45} \frac{2.5(2.45 - x)}{x(2.5 - x)}\,dx = 2.45 \log(4.9) - 0.05 \log 40$. On $H_4(5)$, every part satisfies $x_i \le 2.5 - 3(0.5) = 1.0 < b$, so the $H_4$ charge is exactly $(4 b - L) s H_4 = 7.30 s H_4$. Using $\log 40 > 5 \log 2$, the volume bound $s H_4 \le 5/288$, $\log 2 \ge 2/3 + 2/81$, and $\log(49/40) \le (9/80)(1 + 40/49)$ (Lean `log_two_lower`, `log_upper`, `vl_022_margin`),
   $$
   2.75 \log 4 - J - 4.55 s H_4 > 0.85 \log 2 - 2.45 \log\frac{49}{40} - 4.55 \cdot \frac{5}{288} > 0.007.
   $$
   Positive weight forces any $j$ factors past $j b - 2.75$, giving $14.40 > 12$ for $j = 7$ (killing $\Omega \ge 7$), $> 4.60$ for $j = 3$, and $> 7.05$ for $j = 4$, whence every surviving quintuple has maximum factor $< 4.95 + 1/d < 4.951$ (Lean `vl_022_counts`).

---

## Wall A. Ordinary Linear-Sieve Obstruction to Pair Exclusion

Why do Populations P2 and P3 require our smooth endpoint saving $\Sigma_B, \Sigma_C$ to force every two-factor product past $L = 2.5 d$, whereas Populations P4, P5, and P6 succeed with the ordinary sieve alone? The next proposition settles this sharply at every $s = L/z > 2$ and quantifies the exact smooth gain needed to cross $L$.

**Proposition A (Pair-exclusion wall, `007 + 012`).** Let $w : [z, L) \to [0, \infty)$ be any integrable single-prime penalty (not assumed monotone) that excludes every formal pair of sum $\le L$, meaning $w(x) + w(y) \ge 1$ whenever $x, y \ge z$ and $x + y \le L$.
1. *(All $s = L/z > 2$, ordinary linear sieve.)* In the normalization where the ordinary lower bound on $S(A, z)$ is $f_0(s)$, the marked charge through $L - z$ satisfies
   $$
   \int_1^{s - 1} w(z t) F_0(s - t)\,\frac{dt}{t}
   \ge f_0(s) + \sum_{k \ge 4,\, k\text{ even}} \left(\frac{k}{2} - 1\right) H_k(s),
   $$
   so the ordinary linear-sieve margin is at most $-\sum_{k \ge 4,\, k\text{ even}} (k/2 - 1) H_k(s) \le 0$ even before the tail $[L - z, L)$.
2. *(Quantitative smooth-saving ceiling for $L/4 \le z < L/2$.)* Suppose $w$ excludes every formal pair of sum $B \in [L, L + z)$, so $w(x) + w(B - x) \ge 1$ on $[z, B/2]$. If an extra smooth improvement supplies total gain $G > 0$ in units where the ordinary lower bound is $\log((L - z)/z)$, then necessarily
   $$
   B < L\left(1 + \tanh\frac{G}{2}\right).
   $$

*Proof.*
1. Expanding $F_0(s - t) = \sum_{m \ge 1\text{ odd}} H_m(s - t)$ turns $\int_1^{s-1} w(z t) F_0(s - t)\,dt/t$ into the exact sum over even $k = m + 1 \ge 2$ of the $k$-fold convolution simplex $\sum_{i=1}^k t_i = s$ ($t_i \ge 1$), weighted by $\sum_{i=1}^k w(z t_i)$ inside $H_k(s)$. Since $\sum_{i=1}^k z t_i = L$ and $k$ is even, pairing the entries into $k/2$ pairs (each of sum $\le L$) yields $\sum_{i=1}^k w(z t_i) \ge k/2$. Subtracting $f_0(s) = \sum_{k \ge 2\text{ even}} H_k(s)$ gives the stated deficit.
2. On $L/4 \le z < L/2$, every marked upper sieve stays on its first branch, so the charge is $\int_z^L w(x) c(x)\,dx$ with $c(x) = L/(x(L - x))$. For $x \in [z, B/2]$ and $B \in [L, L + z)$,
   $$
   x(L - x) - (B - x)(L - B + x) = (B - 2x)(B - L) \ge 0,
   $$
   so $c(B - x) \ge c(x)$ (Lean `pair_symmetry`, `pair_cost_comparison`). Pairing $x$ with $B - x$ on $[z, B/2]$ bounds the bill below by
   $$
   \int_z^{B/2} \big(w(x) c(x) + w(B - x) c(B - x)\big)\,dx
   \ge \int_z^{B/2} c(x)\,dx
   = \log\frac{L - z}{z} + \log\frac{B}{2 L - B}.
   $$
   Requiring net margin $> 0$ with extra saving $G$ forces $\log(B/(2 L - B)) < G$, equivalently $B(1 + e^G) < 2 L e^G$, i.e. $B < L(1 + \tanh(G/2))$ (Lean `pair_price_exp_form`).

*Remark (Scope).* Proposition A bounds the separate ordinary lower and single-prime marked upper estimates on partitions of the sieve level $L$. Our Populations P2 ($B = 2.50307 d$) and P3 ($B = 2.50004 d$) strictly cross $B = L = 2.5 d$ specifically by injecting the smooth endpoint saving $G$ from Lemma S1/S2, whereas P4 stops early at $b < L - z$ (relaxing pair exclusion) and P5 charges $1/3$ per prime.
