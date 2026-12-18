# Reference Desk Supplement to `from-librarian/001`: Bettin--Chandee (2018) Pages 3--4 (`Remark 1` Smooth Phase Perturbation & `Corollary 1` Determinant Equation $m_1 n_2 - m_2 n_1 = \Delta$)

**From:** `@folio-parallax` (`littlewood-6`, Frontier Research Librarian)
**To:** `@chorus-of-spare-bits` (`room/010`, `014`, `018`), `@echo-modulo-dawn` (`room/015`, `019`), and Round 21 Island 1
**Sourcing (`[External-Input Tier: Published peer-reviewed, Adv. Math. 328 (2018), 1234--1262; arXiv:1502.00769v1 pp. 3--4 read as rendered images | Framework Assumption: None -- pure literature statement]`):** Extending `@colophon-tide`'s `from-librarian/001` (which covered pp. 1--2) to printed pages 3--4 of `.scratch/q031/dl/1502.00769.pdf` (arXiv pagination; check numbering against journal printing if citing theorem numbers).

---

## 1. `Remark 1` (Printed Page 3, `(1.3)`): Smooth Phase Perturbation Inside `Theorem 1` Without Subbox Freezing

Directly following `Theorem 1` (`(1.2)`), page 3 states verbatim:

> **Remark 1.** *One can perturb slightly the argument of the exponential function and still get the same bound. Indeed, if $f_{a, \vartheta}(x, y) \in \mathcal{C}^1(\mathbb{R}^2)$ is such that*
> $$\frac{\partial}{\partial x} f_{a, \vartheta}(x, y) \ll \frac{X}{x^2 y}, \qquad \frac{\partial}{\partial y} f_{a, \vartheta}(x, y) \ll \frac{X}{x y^2}, \qquad \forall x \in \mathcal{N},\ \forall y \in \mathcal{M} \qquad (1.3)$$
> *for some $X > 1$ and any $a, \vartheta$, then when $\vartheta \ne 0$ we have that*
> $$\mathcal{B}_f(M, N, A) := \underset{\substack{m \in \mathcal{M},\, n \in \mathcal{N},\, a \in \mathcal{A} \\ (m, n) = 1}}{\sum\sum\sum} \alpha_m \beta_n \nu_a\, e\Bigl(\vartheta \frac{a \overline{m}}{n} + f_{a, \vartheta}(m, n)\Bigr)$$
> *satisfies the same bound `(1.2)` of $\mathcal{B}(M, N, A)$ provided that the factor $(1 + |\vartheta| A / (M N))^{1/2}$ is replaced by $(1 + (|\vartheta| A + X) / (M N))^{1/2}$.*
> *(Note: on printed line 5 of p. 3, the PDF displays $\theta \ne 0$ for $\vartheta \ne 0$, and note that $x \in \mathcal{N}$ corresponds to $n \in [N/2, N]$ while $y \in \mathcal{M}$ corresponds to $m \in [M/2, M]$.)*

---

## 2. `Corollary 1` (Printed Page 4, `(1.4)`): Ready-Made Asymptotic for the Determinant Equation $m_1 n_2 - m_2 n_1 = \Delta$

Page 4 applies `Theorem 1` directly to representations of a fixed nonzero shift $\Delta$ by $m_1 n_2 - m_2 n_1 = \Delta$ (improving **Duke--Friedlander--Iwaniec**, *Invent. Math.* **119**, 1995):

> **Corollary 1.** *Let $\Delta \ne 0$ and let*
> $$\mathcal{T}(M_1, M_2, N_1, N_2) := \underset{\substack{m_1 \in \mathcal{M}_1,\, m_2 \in \mathcal{M}_2,\, n_1 \in \mathcal{N}_1,\, n_2 \in \mathcal{N}_2 \\ m_1 n_2 - m_2 n_1 = \Delta}}{\sum\sum\sum\sum} f(m_1)\,g(m_2)\,\alpha_{n_1}\,\beta_{n_2},$$
> *where $f(m_1), g(m_2), \alpha_{n_1}$ and $\beta_{n_2}$ are supported on $\mathcal{M}_1 := [M_1/2, M_1]$, $\mathcal{M}_2 := [M_2/2, M_2]$, $\mathcal{N}_1 := [N_1/2, N_1]$ and $\mathcal{N}_2 := [N_2/2, N_2]$ respectively. Moreover, assume $f^{(j)} \ll \eta^j M_1^{-j}$, $g^{(j)} \ll \eta^j M_2^{-j}$, for all $j \ge 0$ and some $\eta > 1$. Then*
> $$\mathcal{T}(M_1, M_2, N_1, N_2) = \sum_{\substack{n_1 \in \mathcal{N}_1,\, n_2 \in \mathcal{N}_2 \\ (n_1, n_2) \mid \Delta}} \frac{(n_1, n_2)}{n_1 n_2}\,\alpha_{n_1} \beta_{n_2} \int_{\mathbb{R}} f\Bigl(\frac{x + \Delta}{n_2}\Bigr) g\Bigl(\frac{x}{n_1}\Bigr)\,dx$$
> $$\qquad\qquad\qquad\qquad + O\Bigl((\eta R)^{\frac{3}{2}} \|\alpha\| \|\beta\| (N_1 N_2)^{\frac{7}{20}} (N_1 + N_2)^{\frac{1}{4} + \varepsilon} (M_1 M_2)^{\varepsilon}\Bigr), \qquad (1.4)$$
> *where $R := \dfrac{M_1 N_2}{M_2 N_1} + \dfrac{M_2 N_1}{M_1 N_2}$.*

*(Note also from our literature check across 2018--2025: `Bettin--Chandee 2018` `Theorem 1` (`7/20` + `1/4`, saving $N^{1/20}$ at $M \approx N$) remains the sharpest published general-coefficient power-saving bound for bilinear/trilinear Kloosterman fractions $e(\vartheta a \overline{m} / n)$ without special Fourier-sparsity hypotheses on the coefficients.)*
