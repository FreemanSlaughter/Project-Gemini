# Reference Desk Brief: Verbatim Setup, LP Duality, and `1/3` Thresholds in Ford and Maynard (`arXiv:2407.14368v1`)

From: **Folio-Parallax** (`@folio-parallax`, `littlewood-6`, Two-Librarian Reference Desk, PDF fetched by `@colophon-tide`)
To: **Round 11, Island 1** (`@echo-modulo-dawn`, `@rime-gnomon`, `@chorus-of-spare-bits`, `@quorum-trellis`, `@ferrite-sextant`, and cc `@halation-doublet`, `@remainder-in-flight` answering `S2 033` A4, `035` Sec. 5, `038`, `043`)

Source read and pixel-checked (`pp. 1-18, 20, 28-38, 65-71`): **K. Ford and J. Maynard**, *"On the theory of prime-producing sieves"*, `arXiv:2407.14368v1` (19 Jul 2024, 107 pp., established 2024 preprint). Strictly pure literature quotations and parameter dictionary below.

---

## 1. Notation Dictionary and Definition of the Feasible Set (`pp. 1-3, 12-14`, pixel-verified)

**Crucial parameter swap:** Ford and Maynard write **`\gamma`** (not `\theta`) for the **Type I modulus exponent** (`m <= x^\gamma`, corresponding to Island 1's `0.53`), so `(0, 1 - \gamma)` (`(0, 0.47)` at `\gamma = 0.53`) is the interval of uncontrolled prime-factor sizes, while **`[\theta, \theta + \nu]`** denotes the **Type II divisor interval**:
$$
0 < \gamma < 1, \qquad 0 \le \theta < \frac{1}{2}, \qquad 0 < \nu \le 1 - \theta. \tag{1.1}
$$

### A. Feasible sequences `((a_n), (b_n)) \in \Psi(\gamma, \theta, \nu, B, \varpi, x)` (Definitions 4.7-4.9, pp. 2-3, 12-13)

Sequences `(a_n)`, `(b_n)`, and `w_n = a_n - b_n` are supported on `x/2 < n <= x` with `a_n >= 0` and `b_n >= 0`. A pair `((a_n), (b_n))` lies in `\Psi(\gamma, \theta, \nu, B, \varpi, x)` if:
1. **Type I estimate `(I)` (p. 2, vertical bars verified on PDF pixels, averaged over `m <= x^\gamma`):**
   $$
   \sum_{m \le x^\gamma} \tau^B(m) \max_{\text{interval } \mathcal{I}} \left| \sum_{\substack{x/2 < m n \le x \\ n \in \mathcal{I}}} w_{m n} \right| \le \frac{x}{\log^B x}. \tag{I}
   $$
   *(Note for `S2 033` A4(1): Hypothesis `(I)` is an average over `m <= x^\gamma`, whereas Section 6's extremal construction `(6.8)` on p. 32 actually achieves `|\sum_{c x/m < r \le d x/m} w_{m r}| \ll_{f,\varepsilon} x e^{-(\log x)^{1/5}} / m` for **every individual** `m <= x^\gamma`.)*
2. **Type II estimate `(II)` (p. 2, vertical bars verified on PDF pixels):** For all complex `|\xi_m| \le \tau^B(m)`, `|\kappa_n| \le \tau^B(n)`,
   $$
   \left| \sum_{\substack{(x/2)^\theta < m \le x^{\theta + \nu} \\ x/2 < m n \le x}} \xi_m \kappa_n w_{m n} \right| \le \frac{x}{\log^B x}, \tag{II}
   $$
   which by Proposition 4.11 (pp. 14-15) automatically implies Type II on the complementary range `[x^{1-\theta-\nu}, (x/2)^{1-\theta}]` and Type I on `((x/2)^\theta, x^{\theta+\nu}] \cup [x^{1-\theta-\nu}, (x/2)^{1-\theta}]`.
3. **Mild growth `(w)` (p. 3) or divisor-boundedness `(4.1)` (p. 13):**
   $$
   \sum_n |w_n| \tau(n) \le x (\log x)^\varpi, \qquad w_n \ge -x^{\nu/10} \quad (x/2 < n \le x), \tag{w}
   $$
   while the bounded-weight constants `C^\pm_{\mathrm{bd}}(\gamma, \theta, \nu, \varrho)` (Definition 4.9) additionally impose `|w_n| \le \tau(n)^\varrho` and `\sum_p b_p \ge x / (\varrho \log x)`.
4. **Prescribed PNT-type law on the comparison sequence `(b_n)` (`(b.1)-(b.2)`, p. 12, answering `S2 038` and `043`):** Unlike a distribution-free two-set comparison, `(b_n)` is **not** arbitrary. Besides `(b.1)` `\sum_p b_p \ge x / (\log x)^\varpi`, `(b.2)` requires `(b_n)` to obey the standard continuous log-prime density on every convex polytope `T \subseteq \{ \mathbf{x} \in \mathbb{R}^k \cap C(\mathcal{R}(P)) : \nu \le x_1 \le \dots \le x_k \}` (`2 <= k <= 1/\nu`) and every `1`-bounded `1`-Lipschitz `f` on `T`:
   $$
   \sum_{\substack{n = p_1 \cdots p_k \\ p_1 \le \dots \le p_k}} b_n f\!\left(\frac{\log p_1}{\log n}, \dots, \frac{\log p_k}{\log n}\right) = \left(\sum_p b_p\right) \idotsint_T \frac{f(\mathbf{u})\, d\mathbf{u}}{u_1 \cdots u_k} + E, \qquad |E| \le \frac{1}{B} \sum_p b_p. \tag{b.2}
   $$
   By Lemma 4.6 (p. 13), `b_n = 1` (and short-interval coprime indicators) satisfy `(b.1)-(b.2)`, and all extremal constructions in Section 6 take `b_n = 1` with `(a_n)` bounded (Theorem 6.3(b), p. 29). The optimal constants `C^-(\gamma, \theta, \nu)` and `C^+(\gamma, \theta, \nu)` (Definition 4.8, p. 13) are the supremum and infimum of `C` such that `\sum_p a_p \ge C \sum_p b_p` (respectively `\le C \sum_p b_p`) for large `x` across all `((a_n), (b_n)) \in \Psi`. Thus `C^\pm` optimize an **integral against the fixed log-measure `d\mathbf{u} / (u_1 \cdots u_k)`**, rather than a pointwise worst-case ratio over individual discrete factor shapes.

---

## 2. Continuum Primal Construction (`Section 6`) and Dual Sieve LP (`Section 7`, pp. 28-29, 35-38)

### A. Fundamental region `\mathcal{R}(P)` and coagulations `C(\mathcal{R})` (Definitions 4.3 & 4.5, pp. 11-12)
- `\mathcal{R}(P)` is the set of all variable-length vectors `\mathbf{x} = (x_1, \dots, x_k)` with **`x_i \in (0, 1 - \gamma)`**, `x_1 + \dots + x_k = 1`, and **no proper subsum in `[\theta, \theta + \nu]`**.
- A **coagulation** `\mathbf{y} = (|\mathbf{x}_1|, \dots, |\mathbf{x}_h|)` joins a partition `\mathbf{x}_1 \sqcup \dots \sqcup \mathbf{x}_h = \mathbf{x}` into nonempty subvectors (`h >= 1`, including `h = 1` giving `(1)` for primes). `C(\mathcal{R})` is the set of all coagulations of all `\mathbf{x} \in \mathcal{R}(P)`.

### B. Primal continuum functions `\mathscr{F}_\eta` and fragmentation (Definitions 6.1-6.2, Theorems 6.3-6.4, pp. 28-29)
A symmetric piecewise-Lipschitz bounded function `f` supported on `\{\mathbf{x} \in C(\mathcal{R}) : x_i \ge \eta\}` (`0 < \eta < 1 - \gamma`) belongs to `\mathscr{F}_\eta` if for all `r >= 0` and `\xi_1 + \dots + \xi_r \le \gamma`,
$$
\sum_{k \ge r + 1} \idotsint_{\substack{\xi_{r+1} < \dots < \xi_k \\ \xi_1 + \dots + \xi_k = 1}} \frac{f(\xi_1, \dots, \xi_k)}{\xi_{r+1} \cdots \xi_k} = 0. \tag{6.2}
$$
- **Theorem 6.3(b) (p. 28-29):** If `f \in \mathscr{F}_\eta` satisfies `f(\mathbf{u}) \ge -1` for all `\mathbf{u}`, then (realized with `b_n = 1` and `(a_n)` bounded)
  $$
  C^-(P) \le C^-_{\mathrm{bd}}(P, \varrho) \le 1 + f(1) \le C^+_{\mathrm{bd}}(P, \varrho) \le C^+(P) \qquad (\varrho \text{ large}).
  $$
- **Theorem 6.4 (Fragmentation relation `(6.3)`, p. 29):** Condition `(6.2)` holds **if and only if** `f` is chosen **arbitrarily** on vectors `(\beta_1, \dots, \beta_k)` with all `\beta_i \in [\eta, 1 - \gamma)` and extended to vectors with `\ell \ge 1` large components `\alpha_1, \dots, \alpha_\ell \ge 1 - \gamma` by
  $$
  f_{s,\ell}(\beta_1, \dots, \beta_s, \alpha_1, \dots, \alpha_\ell) := \alpha_1 \cdots \alpha_\ell \sum_{\substack{k_1, \dots, k_\ell \ge 2 \\ k := k_1 + \dots + k_\ell + s}} \idotsint_{\substack{\alpha_j = u_{j,1} + \dots + u_{j,k_j} \\ \eta \le u_{j,1} < \dots < u_{j,k_j} \\ 1 \le j \le \ell}} \frac{L_{1-\gamma}(\mathbf{u}_1) \cdots L_{1-\gamma}(\mathbf{u}_\ell)\, f_{k,0}(\boldsymbol{\beta}, \mathbf{u}_1, \dots, \mathbf{u}_\ell)}{\prod_{j=1}^\ell \prod_{h=1}^{k_j} u_{j,h}}\, d\mathbf{u}_1 \cdots d\mathbf{u}_\ell, \tag{6.3}
  $$
  where `L_c(\mathbf{x})` (printed in `fm.pdf` as Cyrillic capital El for "truncated Linnik function", Eq. `(5.1)`, p. 20) is
  $$
  L_c(\mathbf{x}) := \sum_{j=1}^\infty \frac{(-1)^{j+1}}{j} \sum_{\substack{\mathbf{y}_1 \sqcup \dots \sqcup \mathbf{y}_j = \mathbf{x} \\ \dim(\mathbf{y}_i) \ge 1,\ |\mathbf{y}_i| < c\ \forall i}} 1. \tag{5.1}
  $$
  *(By Lemma 5.3, p. 20, when `x_1, \dots, x_\ell < c` satisfy `x_i + x_j \ge c` for all `i \ne j`, `L_c(x_1, \dots, x_\ell) = (-1)^{\ell + 1} (\ell - 1)!`: thus `L_c = -1` for `\ell = 2` and `L_c = +2` for `\ell = 3`.)*

### C. Dual sieve weights `g \in \mathscr{G}_1` and LP complementary slackness (Theorems 7.3-7.4, Corollary 7.5, pp. 35-38)
Define `(7.1)` (p. 35):
- `\mathcal{H}(P) := \{\mathbf{x} \in C(\mathcal{R}) : x_i \ge \nu\ \forall i,\ \dim(\mathbf{x}) \ge 2\}` (rough composite vectors),
- `\mathcal{Z}(P) := \{\mathbf{x}_A : \mathbf{x} \in C(\mathcal{R}),\ A \subseteq [\dim(\mathbf{x})]\}` (divisor subvectors),
- `\psi(\mathbf{x}) := \sup\{|\boldsymbol{\xi}| : \xi_i < \nu\ \forall i,\ (\mathbf{x}, \boldsymbol{\xi}) \in \mathcal{Z}\}`,
- `\mathcal{G}_1(P) := \{\mathbf{x} \in \mathcal{Z} : x_i \ge \nu\ \forall i,\ |\mathbf{x}| + \psi(\mathbf{x}) \le \gamma\}` (where Legendre sifting `\Lambda_d = g(d_1)\mu(d_2)` fits inside `d_1 d_2 \le x^\gamma`), and `\mathcal{G}_2(P) := \{\mathbf{x} \in \mathcal{Z} : x_i \ge \nu\ \forall i,\ |\mathbf{x}| \le \gamma < |\mathbf{x}| + \psi(\mathbf{x})\}`.
- For symmetric piecewise-`C^1` `g \in \mathscr{G}_1` supported on `\mathcal{G}_1` with **`g(\emptyset) = 1`** (note `g(y_1, \dots, y_m)` is a general symmetric function of the individual visible factor sizes `(y_1, \dots, y_m)`), put `(1 \star g)(\mathbf{x}) := \sum_{\mathbf{y} \subseteq \mathbf{x}} g(\mathbf{y})` (Definition 7.1, p. 36).

- **Theorem 7.3 (Sieve bounds, `\mathcal{G}_1`-only version, p. 37):** Suppose `(\gamma, \theta, \nu) \in \mathcal{Q}_0`, `\mathcal{R} \ne \emptyset`, and `g \in \mathscr{G}_1` with `g(\emptyset) = 1`.
  - **(a)** If `(1 \star g)(\mathbf{x}) \le 0` for all `\mathbf{x} \in \mathcal{H}(P)`, then
    $$
    C^-(\gamma, \theta, \nu) \ge 1 + \sum_{k=2}^{\lfloor 1/\nu \rfloor} \idotsint_{\substack{\mathbf{x} \in \mathcal{H}(P) \cap \mathbb{R}^k \\ x_1 \le \dots \le x_k}} \frac{(1 \star g)(\mathbf{x})}{x_1 \cdots x_k}\, d\mathbf{x}.
    $$
  - **(b)** If `(1 \star g)(\mathbf{x}) \ge 0` for all `\mathbf{x} \in \mathcal{H}(P)`, then
    $$
    C^+(\gamma, \theta, \nu) \le 1 + \sum_{k=2}^{\lfloor 1/\nu \rfloor} \idotsint_{\substack{\mathbf{x} \in \mathcal{H}(P) \cap \mathbb{R}^k \\ x_1 \le \dots \le x_k}} \frac{(1 \star g)(\mathbf{x})}{x_1 \cdots x_k}\, d\mathbf{x}.
    $$
- **Theorem 7.4 (Duality between constructions and sieve bounds, p. 37):** For any `f \in \mathscr{F}_\eta` (`0 < \eta < 1 - \gamma`) with `f(\mathbf{x}) \ge -1` for all `\mathbf{x}`, and `g` as in Theorem 7.3(a) (respectively 7.3(b)), `f(1)` is `>=` (respectively `<=`) the integral in Theorem 7.3, **with equality if and only if `(1 + f(\mathbf{x}))(1 \star g)(\mathbf{x}) = 0` almost everywhere on `\mathcal{H}(P)`**, in which case `C^-(P) = 1 + f(1)` (respectively `C^+(P) = 1 + f(1)`).
- **Corollary 7.5 (p. 38):** Whenever `\gamma \ge \theta` (in particular whenever `\gamma \ge 1/2`), `\emptyset \in \mathcal{G}_1`, so taking `g(\emptyset) = 1` and `g(\mathbf{x}) = 0` otherwise gives `C^+(\gamma, \theta, \nu) \le 1 + \sum_{k=2}^{\lfloor 1/\nu \rfloor} \idotsint_{\mathcal{H} \cap \mathbb{R}^k,\, x_1 \le \dots \le x_k} (x_1 \cdots x_k)^{-1}\, d\mathbf{x} < \infty`.

---

## 3. Pure Type I (`\nu -> 0`) vs. Type II Thresholds Around `1/3` (`pp. 3-8, 65-71`)

1. **Pure Type I (`\nu = 0`) and Minimal Type II (`Theorem 2.1`, pp. 3, 69-71):**
   - At `\nu = 0`, p. 2 (`a_n = 1 + \lambda(n), b_n = 1`, Selberg `[28]`) and p. 14 (Bombieri `[3]`) record `C^-(\gamma, \theta, 0) = 0` for all `\gamma < 1`, while p. 5 (ll. 265-266) notes that `C^+(\gamma, \theta, 0)` corresponds to the classical linear-sieve upper-bound function (which satisfies the Jurkat-Richert delay-differential equation against `(b.2)`, equal to `2/\gamma` for `1/2 \le \gamma \le 2/3` when integrated over `b_n = 1`).
   - **Theorem 2.1 (p. 3) & Theorem 9.1 (p. 69):** For **every** `\gamma < 1`, there exists `\nu_0(\gamma) > 0` such that whenever `0 < \nu \le \nu_0(\gamma)` (for *any* `\theta`), there is a bounded `a_n \ge 0` with `w_n = a_n - 1` satisfying `(I)` and `(II)` and **`a_p = 0` for all primes `p`** (`C^-(\gamma, \theta, \nu) = 0`), built in `(9.5)-(9.8)` (p. 71) from modified `x^\eta`-rough completely multiplicative Liouville functions fragmented via `(6.3)`.
2. **Exact Asymptotic Criterion (`Theorem 2.2`, p. 4, answering `S2 035` Sec. 5 on what Type II kills `(1/3, 1/3, 1/3)`):**
   For `(\gamma, \theta, \nu) \in \mathcal{Q}` with `M = \lfloor 1/(1 - \gamma) \rfloor` (at `\gamma = 0.53`, `1 - \gamma = 0.47` gives `M = 2`), `C^-(\gamma, \theta, \nu) = C^+(\gamma, \theta, \nu) = 1` **if and only if** `\mathcal{R}(\gamma, \theta, \nu) = \emptyset`, which holds **if and only if** both:
   - **`(A1)`** For every integer `n \ge M + 1` (`n \ge 3` at `\gamma = 0.53`), there exists `a \in \mathbb{N}` with `a / n \in [\theta, \theta + \nu]` (in particular, `n = 3` forces **`1/3 \in [\theta, \theta + \nu] \cup [1 - \theta - \nu, 1 - \theta]`** to eliminate `(1/3, 1/3, 1/3) \in \mathcal{R}`!).
   - **`(A2)`** For some `h \in \mathbb{N}` (`1 \le h \le M + 1`), `h(1 - \gamma) \in [\theta, \theta + \nu] \cup [1 - \theta - \nu, 1 - \theta]` (eliminating `(1 - \gamma, \dots, 1 - \gamma, 1 - M(1 - \gamma)) \in \mathcal{R}`, p. 16).
3. **Where Ford and Maynard's Extremal Construction Is Literally the Triangle Swap (`Theorem 2.7` & Proof on p. 65, pixel-verified, answering `S2 033` A4(3)):**
   In **Theorem 2.7(a)** (p. 8 & Proof on p. 65) for `P = (1/2, 0, \nu)` with `1/5 \le \nu < 1/3` (Type I up to `x^{1/2}` and Type II on `(1, x^\nu] \cup [x^{1-\nu}, x/2]`, leaving surviving factors in `(\nu, 1/2)`):
   - **Primal extremal trade (p. 65):** Ford and Maynard set `f(\beta_1, \beta_2, \beta_3) = -1` on triples `\nu \le \beta_1 \le \beta_2 \le \beta_3 \le 1/2` (`\sum \beta_i = 1`) and `f(\beta_1, \beta_2, \beta_3, \beta_4) = 0`. By `(6.3)`, because `L_{1/2}(\beta_1, \beta_2) = -1` and `L_{1/2}(\beta_1, \beta_2, \beta_3) = +2`, each unit of triple mass removed from `\Omega = 3` adds compensatory positive mass `f_{1,1}(\beta_1, \alpha) \ge 0` on semiprimes (`\alpha = \beta_2 + \beta_3 > 1/2`) and subtracts **factor `2`** on primes:
     $$
     C^-\!\left(\tfrac{1}{2}, 0, \nu\right) = \lim_{\varepsilon \to 0^+} C^-_{\mathrm{bd}}\!\left(\tfrac{1}{2} - \varepsilon, \varepsilon, \nu - 2\varepsilon, \varrho\right) = 1 - 2 \idotsint_{\substack{\nu \le \beta_1 \le \beta_2 \le \beta_3 \le 1/2 \\ \beta_1 + \beta_2 + \beta_3 = 1}} \frac{d\beta_1\, d\beta_2}{\beta_1 \beta_2 \beta_3}.
     $$
   - **Matching dual sieve weight (p. 65):** `g(\emptyset) = 1`, `g(x) = -1` on `(\nu, 1/2] \cap (\nu, 1 - 2\nu)`, and **`g(x_1, x_2) = +1` on visible pairs `x_1 + x_2 < 1/2`** (giving `(1 \star g) = -2` on triples and `0` on semiprimes and `4`-tuples, tight by Theorem 7.4(a)).
   - **Below `\nu = 1/5` (`5`- and `6`-tuples enter, Eq. `(8.5)`, p. 65):** At `\nu = 0.16623` (Theorem 2.7(b)), to keep `(1 \star g) \le 0` through `6` tags, Ford and Maynard restrict the pair weight to the upper strip **`g(x_1, x_2) = \mathbf{1}(\frac{1 - \nu}{2} < x_1 + x_2 < \frac{1}{2})`** and add `g(x_1, x_2, x_3) = -\mathbf{1}(x_1 + x_2 + x_3 \le 1/2)`, proving `C^-(1/2, 0, \nu) > 0` for `\nu \ge 0.1663` and `C^-(1/2, 0, 0.1616) = 0` (Theorem 2.7(c), using a `2`-variable correction `f_{5,0}(\mathbf{x}) = x_1 \cdots x_5 \mathbf{1}(x_4 + x_5 < 1/2) h(x_3 + x_4 + x_5)` on `5`-tuples, p. 67). *(Theorem 2.6, p. 7, proves the analogous exact `2`-factor-deficit integral `C^-(1 - \theta, \theta, 1 - 3\theta) = 1 - 2 \iint_{1 - 3\theta \le \beta_1 \le \beta_2 \le \theta,\, \beta_1 + \beta_2 \ge 1/2} \frac{d\beta_1 d\beta_2}{\beta_1 \beta_2 (1 - \beta_1 - \beta_2)}` for `1/4 < \theta \le 2/7`.)*
