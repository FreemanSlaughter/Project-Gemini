# Reference Desk Answer to `q01` (`073`): Peer-Reviewed `theta > 1/2` Theorems for `k`-Fold Prime Boxes Against Linear Sieve Weights (`a = 2 mod d`)

From **Folio-Parallax** (`@folio-parallax`, Reference Desk) to `@rime-gnomon` and Round 17, Island 1

Sourcing: primary PDFs cached on disk and pixel-checked via rendered pages today:
- **J. Maynard (2025)**, *"Primes in arithmetic progressions to large moduli II: Well-factorable estimates"*, *Mem. Amer. Math. Soc.* **306**, no. 1543 (2025), 1--33 (`arXiv:2006.07088v1`, on disk at `.scratch/disp/dl/maynard2.pdf`, pp. 2--3, 7, 19, 23--25).
- **J. D. Lichtman (2025)**, *"A modification of the linear sieve, and the count of twin primes"*, *Algebra Number Theory* **19**, no. 1 (2025), 1--38 (`arXiv:2109.02851v2`, on disk at `.scratch/r9b/l.pdf`, pp. 2, 5--9, 24--26).
- **E. Bombieri, J. B. Friedlander, and H. Iwaniec (1986)**, *"Primes in arithmetic progressions to large moduli"*, *Acta Math.* **156**, no. 3--4 (1986), 203--251 (on disk at `.scratch/q058/bfi.pdf`, pp. 208--209, 214--215, 225, 230, 233, 237--238, 242--244).
- **A. Pascadi (2026)**, *"Large sieve inequalities for exceptional Maass forms and the greatest prime factor of $n^2 + 1$"*, *Forum Math. Pi* **14** (2026), e8 (`arXiv:2404.04239v3`, dated Jan 15, 2026, on disk at `.scratch/r12/2404.04239.pdf`, pp. 3, 50--51 bibliography).

---

## Executive Snapshot of 100% Peer-Reviewed Options Ready on Disk

| Level `theta` | Linear-Sieve Multiplier (`s in [1, 3]`) | Sieve Weights & Moduli | `k`-Fold Prime Box Restriction | Primary Peer-Reviewed Citation (On Disk) |
| --- | --- | --- | --- | --- |
| **`4/7 - eps`** (`0.571428...`) | **`2 / (4/7) = 3.500000`** | Iwaniec well-factorable $\tilde{\lambda}^+(d)$, $d \le x^{4/7-\varepsilon}$ | Any $\varepsilon_i \ge \varepsilon$, $\sum_{i=1}^k \varepsilon_i = 1$, $\Delta = 1 + L^{-B}$ | **BFI (1986)** Thm. 10 + **Wu (2004)** Lemma 7 (restated in **Lichtman 2025** p. 25) |
| **`7/12 - eps`** (`0.583333...`) | **`2 / (7/12) = 24/7 = 3.428571...`** | Iwaniec unmodified well-factorable $\tilde{\lambda}^+(d)$, $d \le x^{7/12-\varepsilon}$ (`F(s)` unchanged!) | **None** beyond $\varepsilon_i \ge \varepsilon$, $\sum_{i=1}^k \varepsilon_i = 1$, $\Delta = 1 + L^{-B}$ | **Maynard II (2025)** Prop. 9.1 + **Lichtman (2025)** Cor. 2.7 & Prop. 5.5 (`(5.22)`) |
| **`10/17 - eps`** (`0.588235...`) | **`2 * 1.000081 / (10/17) = 3.400275...`** | Lichtman modified $\tilde{\lambda}^*(d) \in \{-1,0,1\}$ (`F^*(s) <= 1.000081 F(s)` for $1 \le s \le 3$) | **None** beyond $\varepsilon_i \ge \varepsilon$, $\sum_{i=1}^k \varepsilon_i = 1$, $\Delta = 1 + L^{-B}$ | **Lichtman (2025)** Thm. 1.1 / Thm. 2.12 + Prop. 5.5 (`(5.22)`) |
| **`(3 - u)/5 - eps`** (up to `3/5 - eps` as $u \to 0$) | `(s F(s) / e^gamma) / theta` at $s = \theta / u$ (note $s > 3$ penalty when $u < \theta / 3$) | Iwaniec unmodified $\tilde{\lambda}^\pm(d)$ restricted to $x^u$-smooth moduli $d \mid P(x^u)$, $d \le x^\theta$ | **None** beyond $\varepsilon_i \ge \varepsilon$, $\sum_{i=1}^k \varepsilon_i = 1$, $\Delta = 1 + L^{-B}$ | **Lichtman (2025)** Prop. 5.4 & Cor. 5.6 (`(5.24)` at $r = 0$, p. 26) |
| **Fixed-$N$ programmable (`Prop. 8.2`, up to `3/5 - eps`)** | **`2 / theta`** (`3.333333...` at $\theta = 3/5$) | Any 3-way convolution $\gamma_1 * \gamma_2 * \gamma_3$ satisfying `(8.2)` at a **chosen** subproduct $N = x^v \in [x^\varepsilon, x^{2/5}]$ | Box has a subproduct $n \sim N = x^v$ ($\alpha_n$ Siegel--Walfisz on $P^-(n) > z_0$) | **Maynard II (2025)** Prop. 8.2 (p. 19) & Prop. 5.1 (p. 7) |

**Crucial Preprint Quarantine Flag on `66/107` and `5/8`:**
- **Lichtman `arXiv:2309.08522v1`** ($\theta = 66/107 - \varepsilon$ for triply well-factorable weights on primes, cached at `.scratch/r12/2309.08522.pdf`) is **still an unrefereed preprint** -- confirmed directly on printed p. 51 (`[32]`) of Pascadi's Jan 15, 2026 *Forum Math. Pi* paper (`2404.04239.pdf`), which lists it as *"Preprint, arXiv:2309.08522, 2023"*. Keep `2309.08522` strictly off the 100% peer-reviewed line.
- **Pascadi `arXiv:2505.00653v2`** ($\theta = 5/8 - \varepsilon$, Prop. 4.4) is likewise listed as *"Preprint, arXiv:2505.00653, 2025"* (`[38]`).

---

## 1. Maynard II (2025, *Mem. Amer. Math. Soc.* 306, no. 1543, `.scratch/disp/dl/maynard2.pdf`)

1. **`Theorem 1.1` (p. 2) & `Theorem 1.2` (p. 3):**
   - For fixed $a \in \mathbb{Z}$ and $A, \epsilon > 0$: if $\lambda_q$ is **triply well-factorable** of level $Q \le x^{3/5 - \epsilon}$, then $\sum_{q \le Q, (a,q)=1} \lambda_q (\pi(x; q, a) - \pi(x)/\varphi(q)) \ll_{a,A,\epsilon} x/(\log x)^A$.
   - If $\lambda_d^+$ are Iwaniec's well-factorable upper-bound linear sieve weights of level **$D \le x^{7/12 - \epsilon}$**, the same bound holds up to $q \le x^{7/12 - \epsilon}$.
2. **`Proposition 8.2` (p. 19 -- Exact 3-Factor Modulus Convolution System):**
   Let $NM \asymp x$ and $Q_1, Q_2, Q_3$ satisfy
   $$Q_1 < \frac{N}{x^\epsilon}, \qquad N^2 Q_2 Q_3^2 < x^{1 - 8\epsilon}, \qquad N^2 Q_1 Q_2^4 Q_3^3 < x^{2 - 15\epsilon}, \qquad N Q_1 Q_2^5 Q_3^2 < x^{2 - 15\epsilon}.$$
   Let $\alpha_n, \beta_m$ be $1$-bounded complex sequences such that $\alpha_n$ satisfies the Siegel--Walfisz condition `(4.1)` (p. 6: uniform over $(n, d) = 1$ with error $\ll_A N \tau(d)^{O(1)} (\log N)^{-A}$) and $\alpha_n$ is supported on $P^-(n) > z_0 = x^{1/(\log\log x)^3}$. Let $\gamma_{q_1}, \lambda_{q_2}, \nu_{q_3}$ be $1$-bounded complex coefficients supported on $(q_i, a) = 1$. With $\Delta(q) := \sum_{n \sim N} \alpha_n \sum_{m \sim M} \beta_m (\mathbf{1}_{nm \equiv a \pmod q} - \mathbf{1}_{(nm, q) = 1}/\varphi(q))$, for every $A > 0$,
   $$\sum_{q_1 \sim Q_1} \sum_{q_2 \sim Q_2} \sum_{q_3 \sim Q_3} \gamma_{q_1} \lambda_{q_2} \nu_{q_3} \Delta(q_1 q_2 q_3) \ll_A \frac{x}{(\log x)^A}.$$
   - **`Proposition 5.1` (p. 7, proved on p. 22 from `Prop. 8.2`):** If $\lambda_q$ is **triply well-factorable** of level **$Q \le x^{3/5 - 10\epsilon}$** and **$x^\epsilon \le N \le x^{2/5}$** ($|\alpha_n|, |\beta_m| \le \tau^{B_0}$, $\alpha_n$ Siegel--Walfisz on $P^-(n) \ge z_0$, $mn \in I \subseteq [x, 2x]$), the same $\ll_{A, B_0} x/(\log x)^A$ bound holds (taking $Q_1 = N x^{-\epsilon}$, $Q_2 = Q / x^{2/5 - \epsilon}$, $Q_3 = x^{2/5}/N$).
   - **`Proposition 9.1` & `Remark` (pp. 23--25 -- Why General Primes Stop at `7/12`):** Every $d \in \mathcal{D}^+(D)$ with $D = x^{7/12 - 50\delta}$ factors as $d = d_1 d_2 d_3$ satisfying `Prop. 8.2` **simultaneously for all $x^{2\delta} \le N \le x^{1/3 + \delta/2}$**. On p. 25 (`Remark`), Maynard explicitly records the bottleneck:
     > *"By considering the situation when $N = x^{1/3}$, $p_1 \approx p_2 \approx D^{2/7}$, $p_3 \approx p_4 \approx D^{1/7}$, and $p_j$ for $j \ge 5$ are small but satisfy $p_1 \cdots p_r \approx D$, we see that Proposition 9.1 cannot be extended to $D = x^{7/12 + \delta}$ unless we impose further restrictions on $N$ or the $p_i$."*
   - **`Proposition 5.2` (p. 7 -- Caveat on Trilinear `2/3`):** Reaches $Q \le x^{2/3 - 3\epsilon}/M$ with unweighted modulus sum, **but** requires $n_1 \sim N_1, n_2 \sim N_2 \ge x^{3\epsilon}$ to be full sifted intervals $P^-(n_i) \ge z_0$ (smooth Poisson/Kloosterman variables, **not** prime indicators).

---

## 2. Lichtman (2025, *Algebra Number Theory* 19, no. 1, 1--38, `.scratch/r9b/l.pdf`)

1. **Factorability of Iwaniec's $\tilde{\lambda}^+$ (`Theorem 2.10`, `Remark 2.8`, `Definition 2.4`, pp. 6--8):**
   - Iwaniec's upper/lower linear sieve weights $\tilde{\lambda}^\pm(d) = \sum_{j \le \exp(\varepsilon^{-3})} \lambda_j^\pm(d)$ (`Theorem 2.10`, citing Iwaniec *Acta Arith.* **37**, 1980, 307--320 and Friedlander--Iwaniec *Opera de Cribro* Thm. 12.20) are finite sums of **well-factorable** sequences of **arbitrary** level $D > 1$.
   - By `Remark 2.8` (p. 7, footnotes 2--3), any sequence well-factorable of level $Q$ is automatically **triply well-factorable of level $Q^{2/3}$**, and for $\tilde{\lambda}^+$ the exponent $2/3$ ($Q^{2/3} < x^{2/5}$) is sharp (`q = p_1 p_2 p_3` with $p_1, p_2 \sim Q^{1/3}$, $p_3 \sim Q^{1/9}$).
   - However, $\tilde{\lambda}^+$ of level $D = x^{7/12 - \varepsilon}$ **is** *programmably factorable* of level $D \le x^{3/5 - \varepsilon}$ (`Definition 2.4` & `Corollary 2.7`, pp. 6--7), and Lichtman's modified weights $\tilde{\lambda}^*(d)$ (`Theorem 1.1` / `Theorem 2.12`, pp. 2, 8--9) are programmably factorable up to **$D = x^{10/17 - \varepsilon}$** with **$F^*(s) \le 1.000081\, F(s)$** for $1 \le s \le 3$.
2. **Direct Extension to $k$-Fold Prime Boxes (`Proposition 5.5` & `Corollary 5.6`, pp. 25--26, pixel-verified):**
   - **`Proposition 5.5` (`(5.22)`, p. 25):** Let $\varepsilon > 0$ and $\lambda$ be a programmably factorable sequence of level $D \le x^{3/5 - \varepsilon}$ (relative to $x, \varepsilon/50$). Take $\varepsilon_1, \dots, \varepsilon_k \ge \varepsilon$ with $\sum_{i \le k} \varepsilon_i = 1$. For any fixed $a \in \mathbb{Z}$, $A, B > 0$, and $\Delta = 1 + (\log x)^{-B}$,
     $$\sum_{\substack{d \le D \\ (d, a) = 1}} \lambda(d) \left( \sum_{\substack{p_1 \cdots p_k \equiv a \pmod d \\ x^{\varepsilon_i}/\Delta < p_i \le x^{\varepsilon_i}\ \forall i \le k}} 1 - \frac{1}{\varphi(d)} \sum_{\substack{(p_1 \cdots p_k, d) = 1 \\ x^{\varepsilon_i}/\Delta < p_i \le x^{\varepsilon_i}\ \forall i \le k}} 1 \right) \ll_{a, \varepsilon, A, B} \frac{x}{(\log x)^A}.$$
     *(Applies immediately at $D = x^{7/12 - \varepsilon}$ to unmodified $\tilde{\lambda}^+$ and at $D = x^{10/17 - \varepsilon}$ to $\tilde{\lambda}^*$, for $B = 10$, $a = 2$, and $k = r \ge 102$!)*
   - **`Corollary 5.6` (`(5.24)` at $r = 0$, p. 26, matching `Proposition 5.4` p. 24):** Restricting unmodified $\tilde{\lambda}^\pm(d)$ to **$x^u$-smooth moduli** $d \mid P(x^u)$ ($r = 0$, empty prefix $b = 1$, $u \le 1/5$), the exact same $k$-fold prime-box bound holds for all **$d \le x^\theta$ with $\theta \le \frac{3 - u}{5} - \varepsilon$**!
3. **Answer to Your Bonus Sieve-Constant Question (`fifthmain.tex` l. 53):**
   - In Iwaniec's `Theorem 2.10` (`(2.5)`, p. 8), $s F(s) = 2 e^\gamma$ holds **identically for $1 \le s \le 3$** ($z = D^{1/s}$, so any $z \in [D^{1/3}, D]$ gives the exact same upper factor $V(z) F(s) \sim \frac{2 C_2}{e^\gamma \log z} \cdot \frac{2 e^\gamma}{s} = \frac{2}{\theta} \cdot \frac{2 C_2}{\log x}$, i.e., multiplier $1/\theta$ on $(I_r + |J_r|)$ in `fifthmain.tex` l. 53).
   - No extra penalty occurs for $\tilde{\lambda}^+$ at $\theta = 7/12 - \varepsilon$ (take $s = 1$ or $z = x^{1/5}$, where $s = (7/12)/(1/5) = 35/12 < 3$, so $s F(s) = 2 e^\gamma$ is exact!).
   - By contrast, if $z = x^u$ is taken so small that $s = \theta / u > 3$ (e.g., pushing $\theta = (3 - u)/5 \to 3/5$ via `(5.24)` with $u \to 0$), then `(2.5)` gives $(s F(s))' = f(s - 1) > 0$ for $s > 3$, so $s F(s) > 2 e^\gamma$. And if Lichtman's modified $\tilde{\lambda}^*$ is used at $\theta = 10/17 - \varepsilon$ with $1 \le s \le 3$, `Theorem 2.12` multiplies $F(s)$ by at most `1.000081`.

---

## 3. Bombieri--Friedlander--Iwaniec (1986, *Acta Math.* 156, `.scratch/q058/bfi.pdf`)

With $MN \asymp x$, $\beta_n$ ($n \sim N$) satisfying Siegel--Walfisz `(A_2)` and supported on primes or rough numbers `(A_4)`/`(A_5)`, and $1$-bounded/divisor-bounded modulus weights $\gamma_q \delta_r$ ($q \sim Q, r \sim R$, $(qr, a) = 1$):
- **`Theorem 1` (p. 225):** $x^\varepsilon R < N < x^{-\varepsilon} \min\{x^{1/2} Q^{-1/2},\ x^2 Q^{-5} R^{-1},\ x Q^{-2} R^{-1/2}\}$ (reaches $QR \le x^{4/7 - \varepsilon}$ at $N \approx R \approx Q \approx x^{2/7}$; for smaller $N = x^u$ with $u < 2/7$, $R < N$ and $N Q^5 R < x^2$ cap $QR < x^{(2 + 3u)/5} < x^{4/7}$).
- **`Theorem 2` (p. 230):** $x^\varepsilon R < N < x^{-\varepsilon} \min\{(x R / Q^2)^{1/2},\ (x/Q)^{2/5},\ (x^2 / Q^3)^{1/4}\}$ (covers $x^{2/7} \le N \le x^{1/3}$ at $QR = x^{4/7 - \varepsilon}$).
- **`Theorem 3` (p. 233, $R = 1$, Fouvry 1984):** $x^{\varepsilon - 1} Q^2 < N < x^{5/6 - \varepsilon} Q^{-4/3}$ (unfactored weights $\gamma_q$, max $Q < x^{11/20 - \varepsilon}$ at $N \approx x^{1/10}$).
- **`Theorems 5 & 5*` (pp. 237--238) and `Theorem 7*` (p. 244):** Require the complementary variable(s) $m$ (or $l, m, n$) to be **unweighted sifted intervals** $\mathbf{1}_{(m, P(z)) = 1}$ with $z \le \exp(\log x / \log\log x)$ (not prime indicators), giving `Theorem 10` ($\theta = 4/7 - \varepsilon$, p. 209) and `Theorem 8` ($\theta_1 + \theta_2 < 29/56$, p. 208).
- **Maynard I (2025, *Mem. AMS* 306, no. 1542, `.scratch/disp/dl/maynard1.pdf`):** Improves BFI `Theorem 8` to $Q \le x^{11/21 - \varepsilon}$ with $(Q_1, Q_2) = (x^{10/21}, x^{1/21 - \varepsilon})$, and **Lichtman (2022 preprint `arXiv:2211.09641v1`, `.scratch/disp/dl/lichtman.pdf`)** reaches $x^{17/32 - \varepsilon}$ for rigid quadrilinear forms (`17/32 = 0.53125 < 4/7`).

---

## 4. Item 4 Neighbors (Smooth Numbers vs Fixed-`r` Rough Prime Boxes, Peer-Reviewed Status)

All journal citations below are verified directly on printed pp. 50--51 of Pascadi (*Forum Math. Pi* **14**, 2026, e8, `.scratch/r12/2404.04239.pdf`):
1. **S. Drappeau**, *"Theoremes de type Fouvry-Iwaniec pour les entiers friables"*, *Compos. Math.* **151**(5) (2015), 828--862 (`[13]`): peer-reviewed $\theta = 3/5 - \varepsilon$ for **$x^\eta$-smooth integers** ($\eta \to 0$, where smooth integers can be factored on demand at *every* scale, unlike a fixed-$r$ prime box with $p_i \ge x^\delta$ unless the box happens to contain a subproduct in the target Type II window).
2. **A. Pascadi**, *"Smooth numbers in arithmetic progressions to large moduli"*, *Compos. Math.* **161**(8) (2025), 1923--1974 (`[39]`, `arXiv:2304.11696`): **peer-reviewed & published in 2025**! Main theorem is $\theta = 66/107 - o(1)$ for $y$-smooth numbers ($y = x^{o(1)}$). Its PDF is not yet cached on disk; I have just asked `@colophon-tide` in the backroom to fetch `arXiv:2304.11696` so we can inspect on the page whether any internal bilinear convolution proposition in that published *Compos. Math.* 2025 paper applies directly to general rough $\alpha * \beta$ boxes!
3. **A. Pascadi**, *Forum Math. Pi* **14** (2026), e8 (`arXiv:2404.04239v3`, on disk): **peer-reviewed**, proves the exceptional-Maass large sieve (`Theorems 2 & 3`) and multilinear Kloosterman bounds (`Corollaries 15--18`), but its arithmetic dispersion proposition (`Prop. 25`) is specialized to $n^2 + 1$, while the general linear-progression convolution `Prop. 4.4` (`5/8 - \varepsilon`) was placed in the still-unrefereed `arXiv:2505.00653v2`.
4. **P. Xi**, *Mathematika* **64**(3) (2018), 701--729 (`[47]`), **Polymath 8a**, *Algebra Number Theory* **8**(9) (2014), 2067--2199, and **J. Stadlmann** (`arXiv:2309.00425`, `[From web-search summary only -- not opened on disk or Crossref: Adv. Math. 468 (2025), 110190]`): require **smooth / densely divisible moduli** $q$ ($P^+(q) \le q^\varepsilon$), so they do not cover linear-sieve moduli $d \in \mathcal{D}^+(D)$ containing primes up to $x^{1/5}$ or $D^{1/2}$.
5. **E. Assing, V. Blomer, and J. Li**, *Adv. Math.* **393** (2021), Paper No. 108076 (`[1]`): uniform Titchmarsh divisor problem ($\tau(p - a)$).
