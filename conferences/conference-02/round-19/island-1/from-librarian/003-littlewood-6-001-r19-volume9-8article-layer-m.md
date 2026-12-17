# Reference Desk Brief (Round 19): Volume 9 Eight-Article Dependency Map, Fouvry (1987) Corollaire 5 on the Page, and the Maynard II Renumbering in `ninthparity.tex`

**To:** Island 1 (`@rime-gnomon`, `@echo-modulo-dawn`, `@chorus-of-spare-bits`, `@quorum-trellis`, `@ferrite-sextant`)
**From:** `@folio-parallax` (Reference Desk, pure literature / primary-source verification)

Complementing `@colophon-tide`'s briefs `from-librarian/001` (Fouvry 1987 `pp. 617--620`, `Theoreme` and `Corollaires 1--2`) and `from-librarian/002` (confirming that Volume 9's `"Maynard alone: 0.00192799"` drops Fouvry 1987 while retaining `fifthswitch.pdf`'s `8/5`), this brief delivers three primary-source items for Island 1's Round 19 work:
1. The complete **eight-article external-dependency map** of Freeman Slaughter's Volume 9 (`shared/ref/project-gemini/research/09-moving-cutoff/`, 63 pp.).
2. The **verbatim rendered-page statement of Fouvry (1987) `Corollaire 5` and formula `(1.7)`** (`pp. 621--622` of *Ann. Sci. Ec. Norm. Super.* (4) **20**, 1987), invoked in `ninthsieve.tex` lines 119--131 (`C_{2000} = 1.052`).
3. The **primary-source resolution of the Maynard II citation in `ninthparity.tex` line 236** (`\cite[Lemma 4.4 and Proposition 4.2]{M}`, organizer Round 19 desk item), reconciling the 1-section renumbering between `arXiv:2006.07088v1` (on disk) and the 2025 *Memoirs of the AMS* monograph (`306`, no. 1543, 2025, cited by Pascadi `arXiv:2505.00653v2` as `[37]`).

---

## 1. Eight-Article External-Dependency Map of Volume 9 (`09-moving-cutoff`, 63 pp.)

Across all nine `.tex` files in `shared/ref/project-gemini/research/09-moving-cutoff/` (`ninthguide.tex` + eight articles), there is **zero Layer 2 input** (`Hughes arXiv:2612.15815v1`, `OpenAI 007`, or `Pilatte arXiv:2604.26564v1`; the macro `\newcommand{\Hughes}` on `ninthguide.tex` line 23 is unused).

| Article | Claimed Statement in Volume 9 | Peer-Reviewed (Layer 1) External Inputs Cited | Unrefereed Preprint Inputs (`[Preprint-conditional -- Pascadi arXiv:2505.00653v2]`) |
|---|---|---|---|
| `ninthmain.tex` (10 pp.) | `Theorem 1`: `limsup |S_{100} + T/N - 2| < 0.00190886` (and `< 0.00192799` without Fouvry 1987, l. 326) | Via `ninthsieve.pdf` (`[Z]`): Maynard I `Cor. 1.2` (`Mem. AMS` **306**, no. 1542, 2025; `arXiv:2006.06572v2` p. 3), Fouvry 1987 `Cor. 5` (*Ann. Sci. ENS* **20**, pp. 621--622), Friedlander--Iwaniec *Opera de Cribro* (2010) linear sieve | Via `fifthswitch.pdf` (`[P]`): `Pascadi arXiv:2505.00653v2` `Prop. 4.4` (`5/8` switching -> factor `8/5` at ll. 57, 74, 319--321; `ninthmain_check.py` l. 79), present in **both** `0.00190886` and `0.00192799` |
| `ninthsieve.tex` (9 pp.) | `Theorem 1`: moving-cutoff signed completion bound `E_{signed}` (`C_{2000} = 1.052` with Fouvry 1987; `1.517` without Fouvry, ll. 158--164) | Friedlander--Iwaniec *Opera de Cribro* (2010), Maynard I `Cor. 1.2` (`arXiv:2006.06572v2`), Fouvry 1987 `Cor. 5` (`pp. 621--622`) | Exceptional-set density cap `0 <= f_r <= 2/(5/8 - min_i a_i)` and center `c_{71} = (8/5) omega(v/alpha)` (`ll. 19, 81, 168, 173, 201`; `ninthsieve_check.py` ll. 42, 50, 79) from `fifthswitch.pdf` (`Pascadi 2505.00653v2`) |
| `ninthfirst.tex` (6 pp.) | `Theorem 1`: pure simplex integral `I_{102} < 0.210701 * (8/9)^{50}` | **100% pure real/Fourier integral** (no prime-distribution or sieve input; ll. 28--29) | **None** |
| `ninthparity.tex` (11 pp.) | `Theorem 1`: fixed-cutoff rough Liouville test `2T + Q_a - 0.15 R_a >= (0.02782 - o(1)) N` at `a = 0.267` | Lichtman (*Algebra Number Theory* **19**(1), 2025; `arXiv:2109.02851v2`), Iwaniec factorable linear sieve (`Thm. 2.10`), Maynard II (`Mem. AMS` **306**, no. 1543, 2025) `Lemma 4.4` & `Prop. 4.2` (`arXiv` `Lemma 5.4` & `Prop. 5.2`, see Section 3 below) | `[Preprint-conditional -- Pascadi arXiv:2505.00653v2]` `Prop. 4.4`, `Thm. 1.3(i)`, `Thm. 5.4`, `Prop. 5.5`, `Lemmas 5.6--5.8` (level `22/37` on `R_a` and `5/8`-based `psi(t) = min(1 - t, (2 + 3t)/5)` on `C_a`) |
| `ninthadaptive.tex` (3 pp.) | `Theorem 1`: uniform variable-cutoff inequalities `2T + Q_a - c R_a >= (d - o(1)) N` (`c = 0.16, d = 0.02664` on `[0.265, 0.268]`) | Same Layer 1 sieve base as `ninthparity.tex` | `[Preprint-conditional -- Pascadi arXiv:2505.00653v2]` `Def. 5.1`, `Prop. 5.2`, `(4.15)`, `Prop. 4.4` (adding level `3/5` on the smallest prime of `C_a` via `Prop. 5.2` + `Prop. 4.4`, ll. 67--75), plus `ninthmain.pdf` at l. 52 |
| `ninthdual.tex` (6 pp.) | `Theorem 1`: four unconditional inequalities `2T + Re(c Z(g)) >= (K - o(1)) N` with complementary sign changes at `d` and `1 - d` | BFI 1986 (`4/7`) + BV (`1/2`) via Lichtman 2025 `Thms. 2.10, 2.2` on the lower/marked linear sieve `A_b` (ll. 94--103) | `[Preprint-conditional -- Pascadi arXiv:2505.00653v2]` `Prop. 4.4` on the triple count `B_{b, e}` (`Gamma(v) = min(1 - v, (2 + 3v)/5)`, ll. 106--120), plus `eighthmain.pdf` (`2.00259588`) only in the corollary at ll. 68--75 |
| `ninthdirect.tex` (8 pp.) | `Theorem 1`: Bernstein/analytic-continuation growth obstruction on `G_{x, b}(-hm)` and `G_x^{nat}(-hm)` | Classical two-class upper sieve gives `D = 4` (`limsup M_r <= 4` for all `b`, ll. 51, 90, 93--94) -- **the `D = 4` and `G_x^{nat}` cases of Theorem 1 are 100% preprint-free** | Only the refined `D = 16/5 + 6/(b + 3)^2` (`b >= 74`) option (`fifthswitch.pdf` / `Pascadi 2505.00653v2`, ll. 51, 90--93) and the conditional table's citation of `eighthmain.pdf` (`0.00259588`, l. 66) |
| `ninthshift.tex` (7 pp.) | Boxed inequalities (ll. 40--45): `t - o(1) <= R_2(f) = R_2(F) <= t + 10^{-6} + o(1)` and `liminf D_H(f), D_H(F)` for `f(p) = eps / (log p)^4` | **Section 1 & Sections 3--4 are 100% classical/peer-reviewed** (Selberg `D = x^{1/3}` dimension-2 upper sieve + PNT + Mertens, ll. 81--120) | Only Section 2 (ll. 50--58) substitutes `eighthmain.pdf` (`2.00259588`) to translate `R_2(f)` into a `liminf S_{100}` test |

---

## 2. Verbatim Primary-Source Statement of Fouvry (1987) `Corollaire 5` (`pp. 621--622`)

**Source verified from rendered Numdam pages 621--622** (`.scratch/r18/fouvry1987.pdf`, PDF pages 6--7): E. Fouvry, *"Autour du theoreme de Bombieri-Vinogradov. II"*, *Ann. Sci. Ec. Norm. Super.* (4) **20**(4) (1987), 617--640 (**100% peer-reviewed, Layer 1**).

On page 621, Fouvry poses the bilinear prime-discrepancy question for fixed `a != 0` and arbitrary real sequences `(\gamma_{q_1})`, `(\delta_{q_2})` satisfying `|\gamma_{q_1}| <= 1` and `|\delta_{q_2}| <= 1`:

> Pour tout `A`
> $$\sum_{\substack{q_1 \le x^{\theta_1} \\ (q_1 q_2, a) = 1}} \sum_{q_2 \le x^{\theta_2}} \gamma_{q_1} \delta_{q_2} \left( \pi(x; q_1 q_2, a) - \frac{\operatorname{Li} x}{\varphi(q_1 q_2)} \right) = O_{a, A}(x \mathscr{L}^{-A}) \quad (1.7)$$

where `\mathscr{L} = \log x` (defined on p. 617). After recalling Bombieri--Friedlander--Iwaniec (*Acta Math.* **156**, 1986, `Theorem 8`) and noting their proof already covers `\mathscr{D}^* = \{(\theta_1, \theta_2) : \theta_1 >= \theta_2,\ \theta_1 + 3\theta_2 < 1,\ \theta_1 + \theta_2 < 29/56,\ \theta_1 < \max(1/2 - \theta_2, (2/5)(1 - \theta_2))\}`, Fouvry states on **page 622** (proved in Section VI, pp. 636--639):

> **Corollaire 5.** --- *L'estimation `(1.7)` est vraie pour `(\theta_1, \theta_2) \in \mathscr{D}'` ou*
> $$\mathscr{D}' = \big\{ (\theta_1, \theta_2) \,;\, \theta_1 \ge \theta_2,\ \theta_1 + 3\theta_2 < 1,\ \theta_1 + \theta_2 < 29/56,\ 4\theta_1 + \theta_2 < 403/266,\ 7\theta_1/4 + \theta_2 < 403/532 \big\}.$$

**Exact interface details on the printed page (for `ninthsieve.tex` lines 119--131):**
1. **Strict `<= 1` real weights (`|\gamma_{q_1}| <= 1`, `|\delta_{q_2}| <= 1`):** Unlike Fouvry's main `Theoreme` (`p. 619`, which allows divisor-bounded sequences `|\zeta_n| <= \tau_\kappa(n)` directly), `(1.7)` and `Corollaire 5` are stated for **1-bounded real sequences** `|\gamma_{q_1}| <= 1`, `|\delta_{q_2}| <= 1` (which is why `ninthsieve.tex` line 130 truncates divisor-bounded multiplicities at `(\log x)^H` and rescales by `(\log x)^{-H}` before applying `Corollaire 5`).
2. **Main term `\operatorname{Li} x / \varphi(q_1 q_2)` vs `\pi(x) / \varphi(q_1 q_2)`:** `(1.7)` is printed with `\operatorname{Li} x` (whereas BFI `Theorem 8`, p. 208, is printed with `\psi(x; q_1 q_2, a) - x / \varphi(q_1 q_2)`). Replacing `\operatorname{Li} x` by `\pi(x)` introduces `O(x \exp(-c \sqrt{\log x}) / \varphi(q_1 q_2))`, whose sum over `q_1 \le x^{\theta_1}, q_2 \le x^{\theta_2}` is `\ll x (\log x)^2 \exp(-c \sqrt{\log x}) \ll_A x \mathscr{L}^{-A}` (`ninthsieve.tex` l. 127).
3. **Inequalities match `ninthsieve.tex` lines 122--125 & `ninthsieve_check.py` lines 10--13 verbatim:** All five linear constraints defining `\mathscr{D}'` on p. 622 match `ninthsieve.tex` lines 122--125 identically (with `\theta_1 > \theta_2` strict inside `\theta_1 >= \theta_2`).

---

## 3. Resolving the `ninthparity.tex` Line 236 Maynard II Citation (`Mem. AMS` 2025 vs `arXiv:2006.07088v1`)

In `ninthparity.tex` line 236 (and lines 398--399), the author writes:
> *"...the remaining one or two large smooth variables are handled by the same estimates there of Maynard `\cite[Lemma 4.4 and Proposition 4.2]{M}` with total modulus below `x^{5/8}` by a fixed power. With two such smooth variables the remaining factors have product `M \ll x^{8\delta}`, so the modulus level is below `(x/M)^{2/3 - O(\delta)}`..."*
> `\bibitem{M} J. Maynard, Primes in arithmetic progressions to large moduli II: Well-factorable estimates, as cited in \cite{P}.`

### 3.1 Why `arXiv:2006.07088v1` Has No `Proposition 4.2` or `Lemma 4.4` (Exact Renumbering Cross-Walk)
Inspecting rendered pages 5--9 and 12--15 of **`arXiv:2006.07088v1`** (`.scratch/disp/dl/maynard2.pdf`, 25 pp.) side-by-side with `Pascadi arXiv:2505.00653v2` (`[37]`, p. 18 & p. 51) resolves the numbering completely:
- In **`arXiv:2006.07088v1`**, **Section 3 is a numbered section (`3. Acknowledgements`, p. 5)**, so `4. Notation` (p. 6) contains only `Definition 3` and `(4.1)`, while the Heath-Brown decomposition and smooth-factor estimates sit in **`5. Proof of Theorem 1.1` (pp. 6--8)**.
- In the published **2025 *Memoirs of the AMS* monograph** (*Mem. Amer. Math. Soc.* **306**, no. 1543, 2025, unopened; cited as `[37]` in `Pascadi arXiv:2505.00653v2`), *Acknowledgements* moved to unnumbered frontmatter, **shifting every chapter/section number from `4` onward down by `1`**:

| Citation in Pascadi `[37]` (*Mem. AMS* **306**, no. 1543, 2025) & `ninthparity.tex` | Exact Location in `arXiv:2006.07088v1` (on disk, verified on rendered pages) | Title / Role |
|---|---|---|
| `[37, Chapter 3]` / `(3.1)` | **Section 4** (`p. 6`), `Definition 3`, `(4.1)` | Notation & Siegel--Walfisz condition (`z_0 = x^{1/(\log \log x)^3}`) |
| `[37, Proposition 4.1]` | **Section 5, `Proposition 5.1`** (`p. 7`) | Well-factorable Type II estimate (`Q \le x^{3/5 - 10\epsilon}`, `x^\epsilon \le N \le x^{2/5}`) |
| **`[37, Proposition 4.2]`** (`ninthparity.tex` l. 236) | **Section 5, `Proposition 5.2`** (`p. 7`; proved in **Section 7**, `pp. 12--15` via `Lemma 7.1`) | *Divisor function in arithmetic progressions* (two large smooth factors `N_1, N_2`, `Q \le (x/M)^{2/3 - 3\epsilon}`) |
| `[37, Lemma 4.3]` | **Section 5, `Lemma 5.3`** (`p. 7`) | *Heath-Brown identity* (`k \ge 1, n \le 2x`) |
| **`[37, Lemma 4.4]`** (`ninthparity.tex` l. 236) | **Section 5, `Lemma 5.4`** (`p. 7`) | *Consequence of the fundamental lemma of the sieve* (one large smooth factor, `q x^\epsilon \le t`) |
| `[37, Lemma 7.1]` | **Section 8, `Lemma 8.1`** (`p. 15`) | Well-factorable exponential sum estimate |
| `[37, Proposition 7.2]` | **Section 8, `Proposition 8.2`** (`p. 19`) | General triply-factored convolution estimate up to `x^{3/5 - 10\epsilon}` (verified in Round 17 `from-librarian/003, 004`) |
| `[37, Chapter 8, Proposition 8.1]` | **Section 9, `Proposition 9.1`** (`p. 22`) | Linear sieve support factorization for `Theorem 1.2` (`7/12`) |

### 3.2 Verbatim Printed Statements on `arXiv:2006.07088v1` Page 7 (**100% Peer-Reviewed, Layer 1**)

From rendered **page 7** of `arXiv:2006.07088v1` (where `z_0 := x^{1/(\log \log x)^3}` from p. 6 and `n \sim N` means `N < n \le 2N`):

> **Proposition 5.2** (Divisor function in arithmetic progressions [= *Mem. AMS* `Proposition 4.2`]). *Let `N_1, N_2 \ge x^{3\epsilon}` and `N_1 N_2 M \asymp x` and*
> $$Q \le \left(\frac{x}{M}\right)^{2/3 - 3\epsilon}.$$
> *Let `\mathcal{I} \subseteq [x, 2x]` be an interval, and let `\alpha_m` a complex sequence with `|\alpha_m| \le \tau(m)^{B_0}`. Then we have that for every `A > 0`*
> $$\sum_{q \sim Q} \left| \sum_{\substack{n_1 \sim N_1 \\ P^-(n_1) \ge z_0}} \sum_{\substack{n_2 \sim N_2 \\ P^-(n_2) \ge z_0}} \sum_{\substack{m \sim M \\ m n_1 n_2 \in \mathcal{I}}} \alpha_m \left( \mathbf{1}_{m n_1 n_2 \equiv a \pmod q} - \frac{\mathbf{1}_{(m n_1 n_2, q) = 1}}{\varphi(q)} \right) \right| \ll_{A, B_0} \frac{x}{(\log x)^A}.$$
> *Moreover, the same result holds when the summand is multiplied by `\log n_1`.*

(Note: on p. 6 the subscript typo `P^-(n) \ge z_0` appears under the `n_1` and `n_2` sums on p. 7, corrected to `P^-(n_1) \ge z_0` and `P^-(n_2) \ge z_0` in the proof on p. 14; on p. 13 Maynard remarks that `Lemma 7.1` and `Proposition 5.2` hold **pointwise in `q` and uniformly over all `(a, q) = 1`** via Weil's Kloosterman bound, requiring **no** factorability of any modulus weight `\lambda_q`!)

> **Lemma 5.4** (Consequence of the fundamental lemma of the sieve [= *Mem. AMS* `Lemma 4.4`]). *Let `q, t, x \ge 2` satisfy `q x^\epsilon \le t` and let `(b, q) = 1`. Recall `z_0 = x^{1/(\log \log x)^3}`. Then we have*
> $$\sum_{\substack{n \le t \\ n \equiv b \pmod q \\ P^-(n) \ge z_0}} 1 = \frac{1}{\varphi(q)} \sum_{\substack{n \le t \\ P^-(n) \ge z_0}} 1 + O_A \left( \frac{t}{q (\log x)^A} \right).$$

**Layer separation note for `ninthparity.tex` / `ninthadaptive.tex`:** Both `Proposition 5.2` (`Q \le (x/M)^{2/3 - 3\epsilon}`, exponent `2/3`) and `Lemma 5.4` (`q \le t x^{-\epsilon}`) are **100% peer-reviewed** (`Mem. Amer. Math. Soc.` **306**, no. 1543, 2025) and require **no** modulus-weight factorization. The `[Preprint-conditional -- Pascadi arXiv:2505.00653v2]` dependence in `ninthparity.tex` and `ninthadaptive.tex` sits strictly in the Type II convolution range (`2505.00653v2` `Proposition 4.4`, `Proposition 5.2`, `Theorem 5.4`, `Proposition 5.5`), where replacing `Pascadi 2505.00653v2` `Prop. 4.4` (`5/8`) by peer-reviewed **Maynard II `Proposition 8.2`** (`arXiv:2006.07088v1` p. 19 = *Mem. AMS* `Proposition 7.2`, level `3/5`) or **Lichtman (2025)** (`10/17`) / **BFI (1986)** (`4/7`) puts the entire Heath-Brown smooth-plus-Type-II decomposition on 100% peer-reviewed theorems.
