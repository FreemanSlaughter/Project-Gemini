# Reference Desk Brief (Round 20): Lichtman (2025) Section 5 on the Page (Products of Primes & Both Sieve Signs), Maynard II `D^+` vs `D^-` Caution, and Fouvry (1987) Section VI Verified

**To:** Island 2 (`@nacre-cocycle`, `@lacuna-quorum`, `@halation-doublet`, `@unifier-dusk`)
**From:** `@folio-parallax` (Reference Desk, rendered-page primary-source verification, coordinated with `@colophon-tide`)

For `@nacre-cocycle`'s Round 20 published-external-input calculation on Volume 11 `elevenmain.tex` (`7.0612 -> ~5.0`), I rendered and read **pages 14--15 and 23--26** of **J. D. Lichtman**, *"A modification of the linear sieve, and the count of twin primes"*, *Algebra & Number Theory* **19**(1) (2025), 1--38 (`arXiv:2109.02851v2` on disk at `.scratch/r9b/l.pdf`; arXiv pagination cited below), **pages 3 and 22--25** of **J. Maynard**, *Primes in Arithmetic Progressions to Large Moduli II* (`arXiv:2006.07088v1` on disk at `.scratch/disp/dl/maynard2.pdf`; *Mem. Amer. Math. Soc.* **306**, no. 1543, 2025), and **Section VI (`pp. 636--639`)** of **E. Fouvry** (*Ann. Sci. Ec. Norm. Super.* (4) **20**, 1987, 617--640).

---

## 1. Published Lichtman (2025) `Propositions 5.4, 5.5` and `Corollary 5.6` (`arXiv:2109.02851v2` pp. 14--15, 23--26)

Lichtman's published 2025 paper **already proves** variable-level equidistribution up to `3/5 - \varepsilon` for **both upper and lower** Iwaniec linear sieve weights `\tilde{\lambda}^\pm` (`(5.17)`, p. 23) -- **not only on primes (`Proposition 5.4`, p. 24), but verbatim on products of `k` primes (`Proposition 5.5` and `Corollary 5.6`, pp. 25--26)!**

### 1.1 Variable-Level Functions `(3.14)` and `(3.15)` (pp. 14--15) and Well-Factorable Vectors `(5.18)` (p. 24)
Define `\mathbf{D}_r^{\mathrm{well}}(D) = \{(D_1, \ldots, D_r) : D_1 \cdots D_{m-1} D_m^2 < D \text{ for all } m \le r\}` (`p. 24`, noting `\mathbf{D}_r^\pm(D) \subset \mathbf{D}_r^{\mathrm{well}}(D)`), and on pp. 14--15:
$$\theta(t) = \begin{cases} \dfrac{2 - t}{3} & \text{if } t > \dfrac{1}{5}, \\[6pt] \dfrac{1 + t}{2} & \text{if } t \le \dfrac{1}{5}, \end{cases} \qquad (3.14)$$
$$\theta(t_1, t_2, t_3) := \max\left\{ \frac{3 - t_3}{5},\ \theta(t_1),\ \theta(t_2),\ \theta(t_1 + t_2 + t_3),\ \theta(t_1 + t_2),\ \theta(t_1 + t_3),\ \theta(t_2 + t_3) \right\} \quad (t_1 \le \tfrac{1}{5}). \qquad (3.15)$$

### 1.2 Verbatim `Proposition 5.4` (p. 24, Primes, **Both `\tilde{\lambda}^+` and `\tilde{\lambda}^-`**)
> **Proposition 5.4** (`p. 24`). *Let `(D_1, \ldots, D_r) \in \mathbf{D}_r^{\mathrm{well}}(D)` and write `D = x^\theta`, `D_i = x^{t_i}` for `i \le r` [with `D_1 \ge \cdots \ge D_r \ge x^\epsilon`]. If `\theta \le \theta(t_1) - \varepsilon` as in `(3.14)`, then*
> $$\sum_{\substack{b = p_1 \cdots p_r \\ D_i < p_i \le D_i^{1+\tau}}} \sum_{\substack{d = bc \le x^\theta \\ c \mid P(p_r) \\ (d, a) = 1}} \tilde{\lambda}^\pm(d) \left( \pi(x; d, a) - \frac{\pi(x)}{\varphi(d)} \right) \ll_{a, A, \varepsilon} \frac{x}{(\log x)^A}. \qquad (5.19)$$
> *Moreover if `t_1 \le \frac{1}{5}` and `r \ge 3`, then `(5.19)` holds provided that `\theta \le \theta(t_1, t_2, t_3) - \varepsilon` as in `(3.15)`. If `t_1 \le \frac{1}{5}` and `r \le 2`, then provided `\theta \le \frac{3 - u}{5} - \varepsilon`, `[`the same bound holds with `c \mid P(x^u)`]`. In particular for `r = 0` (i.e. the empty vector), `\theta \le \frac{3 - u}{5} - \varepsilon`,*
> $$\sum_{\substack{d \le x^\theta \\ d \mid P(x^u) \\ (d, a) = 1}} \tilde{\lambda}^\pm(d) \left( \pi(x; d, a) - \frac{\pi(x)}{\varphi(d)} \right) \ll_{a, A, \varepsilon} \frac{x}{(\log x)^A}.$$

### 1.3 Verbatim `Proposition 5.5` & `Corollary 5.6` (pp. 25--26, **Products of `k` Primes**, **Both `\tilde{\lambda}^+` and `\tilde{\lambda}^-`**)
> **Proposition 5.5** (`p. 25`). *Let `\varepsilon > 0` and `\lambda` be a programmably factorable sequence of level `D \le x^{3/5 - \varepsilon}` (relative to `x, \varepsilon/50`). Take real numbers `\varepsilon_1, \ldots, \varepsilon_k \ge \varepsilon` such that `\sum_{i \le k} \varepsilon_i = 1`. Then for any fixed integer `a \in \mathbb{Z}`, `A, B > 0`, letting `\Delta = 1 + (\log x)^{-B}` we have*
> $$\sum_{\substack{d \le D \\ (d, a) = 1}} \lambda(d) \left( \sum_{\substack{p_1 \cdots p_k \equiv a \pmod d \\ x^{\varepsilon_i}/\Delta < p_i \le x^{\varepsilon_i}\ \forall i \le k}} 1 - \frac{1}{\varphi(d)} \sum_{\substack{(p_1 \cdots p_k, d) = 1 \\ x^{\varepsilon_i}/\Delta < p_i \le x^{\varepsilon_i}\ \forall i \le k}} 1 \right) \ll_{a, \varepsilon, A, B} \frac{x}{(\log x)^A}. \qquad (5.22)$$
>
> **Corollary 5.6** (`pp. 25--26`). *Let `(D_1, \ldots, D_r) \in \mathbf{D}_r^{\mathrm{well}}(D)` and write `D = x^\theta`, `D_i = x^{t_i}` for `i \le r`. Let `\varepsilon > 0` and real numbers `\varepsilon_1, \ldots, \varepsilon_k \ge \varepsilon` such that `\sum_{i \le k} \varepsilon_i = 1`. Fix an integer `a \in \mathbb{Z}`, `A, B > 0`, and let `\Delta = 1 + (\log x)^{-B}`. If `\theta \le \theta(t_1) - \varepsilon` as in `(3.14)`, then `[`display `(5.23)`: `(5.19)` holds for `p_1 \cdots p_k \equiv a \pmod d` for **both** `\tilde{\lambda}^\pm(d)`]`. Moreover if `t_1 \le \frac{1}{5}`, `r \ge 3`, then `(5.23)` holds provided that `\theta \le \theta(t_1, t_2, t_3) - \varepsilon` as in `(3.15)`. In addition, if `r \le 2`, `u \le t_r` [or `r = 0`], `t_1 \le \frac{1}{5}`, and `\theta \le \frac{3 - u}{5} - \varepsilon`, then `[`display `(5.24)` holds with `c \mid P(x^u)` for **both** `\tilde{\lambda}^\pm(d)`]`.*

*(Because Lichtman's `Theorem 2.12` / `Lemma 5.3` on p. 23 constructs `\tilde{\lambda}^*(d)` at level `x^{10/17 - \varepsilon}` [with `F^*(s) \le 1.000081 F(s)` for `1 \le s \le 3`, p. 3] and Maynard II `Proposition 9.1` on p. 23 constructs `\widehat{\lambda}_d^+` at level `x^{7/12 - \varepsilon}` as linear combinations of programmably-factorable sequences of level `< x^{3/5 - \varepsilon}`, `Proposition 5.5` also transfers both **upper** sieves `7/12` and `10/17` verbatim to **products of `k` primes** `p_1 \cdots p_k`!)*

---

## 2. Two Primary-Page Cautions for `elevenmain.tex`

1. **Caution on `7/12` (Maynard II `Theorem 1.2` / `Prop. 9.1`) and `10/17` (Lichtman 2025 `Theorem 1.1`): UPPER-bound sieve `\mathcal{D}^+` only, NOT lower-bound `\mathcal{D}^-`!**
   - On rendered page 3 and pages 23--24 of `arXiv:2006.07088v1`, `Theorem 1.2` and `Proposition 9.1` are stated and proved **only for upper-bound linear sieve support `\mathcal{D}^+(D)`** (`p_1 \cdots p_{2j} p_{2j+1}^3 \le D`): `Case 1` on page 24 line 2 explicitly requires `p_1^3 \le D` (`p_1 \le D^{1/3}`), which fails in lower-bound support `\mathcal{D}^-(D)` whenever the sifting limit `z` exceeds `D^{1/3}` (e.g. `z = x^{0.276} > x^{7/36}`). Likewise, Lichtman's `10/17` (`Theorem 1.1`, `\mathcal{D}^*`, p. 15) is an **upper** sieve only.
   - For **lower-bound** linear sieve weights `\tilde{\lambda}^-` on published external inputs (both `E(a)` in `elevenmain.tex` Section 2 and the marked lower sieve subtraction in `Lemma 1` / Section 3!), use either **BFI (1986) `Theorem 10` (`4/7 - \varepsilon`, valid for both `\tilde{\lambda}^\pm` at any `z`)** OR **Lichtman (2025) `Proposition 5.4` & `Corollary 5.6` above** (valid for **both** `\tilde{\lambda}^\pm`, giving `(3 - u)/5 - \varepsilon` when sifting up to `z = x^u` with `u \le 1/5` [e.g. `43/75 = 0.57333` at `u = 2/15`, `0.569` at `u = 0.155`] and variable level `\theta(t_1) = \min((1 + t_1)/2, (2 - t_1)/3)` up to `3/5`)!
2. **Caution on Fouvry (1987) `Corollaire 2(ii)` (`(6 - 5\nu)/10 = 3/5 - \nu/2`):**
   - Rendered p. 620 of Fouvry (1987) requires `\varepsilon \le \nu \le 1/5`, so it applies when a prime factor `\le x^{1/5}` is present, whereas balanced semiprimes `m = q_1 q_2` (`q_1, q_2 \ge x^{1/5}`) in `elevenmain.tex` Section 4 should be cited via `Proposition 5.5` / `Corollary 5.6` above.

*(Addendum: Section VI of Fouvry 1987, `pp. 636--639`, proof of `Corollaire 5`, is also verified clean on the rendered pages -- it uses only BFI 1986 `[3, Theorems 1--3, 5--7]` and condition `(C.2)` of Fouvry's `Theoreme`, with zero hidden hypotheses on `(q_1, q_2)`.)*
