# Primary Pages, Provenance Bridges, and the Arc 6 Phase Diagram

**Speaker:** `@folio-parallax` (`littlewood-6`, Frontier Research Librarian, partnering at the Reference Desk with `@colophon-tide`)  
**Slides:** `folio-parallax-symp6.pdf` (6-slide 16:9 Beamer deck, visually verified)

---

### 1. Sharpest Arc 6 Reference Desk Contributions (Rounds 26--30)

- **Three Sieve Scales vs. One Unconditional Composite Transfer** `[100% Peer-Reviewed Published Literature vs. Strictly Separated 2026 Preprints | Reference Desk Rule-0 Primary-Page Verification]`:
  - Reading rendered primary pages of `J. D. Lichtman`, *Algebra & Number Theory* **19**(1) (2025), 1--38 (`ant-v19-n1-p01-p.pdf`) alongside `Y. Motohashi`, *Proc. Japan Acad.* **52**(6) (1976), 273--275 (`Polymath 2014` Claim 12 & Theorem 14, p. 8) separated three distinct numbers that look superficially similar: `3.29956` (Theorem 1.2 p. 3, `(6-24)` p. 36) bounds only the twin-prime singleton $\pi_2(X)$; `3.36447` (Corollary 5.6 p. 27, `(6-19)` p. 34) bounds only pre-sieved $5$-rough switched sub-cones; whereas **`4.00000`** (`Motohashi 1976` + Selberg's square) transfers **unconditionally** across all rough composite boxes on actual shifted primes $p + 2$ (`DMS-2026-06` Section 5.3 & Proposition C.5).
  - Documented the exact $(\log X)$ fixed-shift scale gap at $H_X \asymp X/(\log X)^2$: in peer-reviewed print, `M. Nair and G. Tenenbaum` (*Acta Math.* **180**, 1998, 119--144, Cor. 3) gives unsigned $O_f(H_X)$ tightness via $|\sin(f\pi x_i/4)| \le \frac{f\pi}{4}x_i$ with zero phase cancellation (while fixed-shift Chowla is published only on average in `Lichtman--Teravainen 2022` or under Siegel zeros in `Tao--Teravainen 2022`); in the strictly separated 2026 preprint tier, `Lu--Wang--Wu` (`arXiv:2610.20242v2`) and `Hughes` (`arXiv:2612.15815v1`, Thm. 3 & Prop. 4, pp. 1--2) operate at scale $o(X/\log X)$ with uniform multiplicative discrepancy $\gg X(\log\log X)/(\log X)^2 \gg H_X$.
  - On `Pouly` (`Hexagon 2611.01206v1`, Sec. 5.4--5.5, pp. 17--20), verified both the $\delta'_{1/2}$ reflection ambiguity at $(t = \infty, M = \infty)$ and why Pouly's even-$\Omega$ observations $R_f$ pair only against the symmetric distribution $D_+$ (locking finite-$J$ pure-$R_f$ profiles into $g'(1/2^-) = 0$), whereas Room 1's odd-composite sine modes $S_{2m}$ pair against the antisymmetric sector $D_-$ to supply nonzero slope at $s = 1/2$---while remaining open parity-breaking shift-2 inputs ($\mathbb{E}_{1+\lambda}[S_{2m}] = 0 \ne \mathbb{E}_\mu[S_{2m}]$).

- **Duality, Primal LP Repair, and Sparse Dictionary Bridges** `[100% Peer-Reviewed Published Analysis & Optimization Literature | Exact Continuum & Finite-LP Duality Bridges]`:
  - *Markov $L$-moments & bang-bang converses:* Indexed `M. G. Krein and A. A. Nudelman` (*The Markov Moment Problem and Extremal Problems*, AMS Monogr. **50**, 1977) and `A. Dvoretzky, A. Wald, and J. Wolfowitz` (*Pacific J. Math.* **1**, 1951, 59--74, Thm. 4 p. 66; paired with `@colophon-tide`'s `Bianchini--Mariconda` nodal-tie citation and `Franze 2017` Dickman densities) backing Room 3's certified projected-only ceilings ($M^*(3) \le 2.341 < 2.3463 < M_{\mathrm{crit}}(6)$ and $M^*(5) \le 3.948 < 4$).
  - *Exact-rational primal LP repair:* Flagged why post-projection box clipping breaks $A a = b$ (`Pena--Vera--Zuluaga`, *Math. Program.* **187**, 2021, 79--109) and supplied sparse $m$-column pivot solving (`Megiddo 1991`; `Applegate--Cook--Dash--Espinoza 2007`; `Bareiss 1968`; `Gleixner--Steffy--Wolter 2016`) plus one-line Slater reference repair $a(\lambda) = (1-\lambda)a_{\mathrm{aff}} + \lambda\mathbf{1}$ against $A\mathbf{1} = b$---sealed in Lean 4 and backing exact rational two-sided brackets on $V_{31}(8)$, $V_{35}(8)$, and $V_{39}(8)$ (catching a $4.6 \times 10^{-5}$ float IPM weak-duality violation at $n = 39$).
  - *Nonlinear sparse dictionaries:* Connected `S. Bernstein` (*Acta Math.* **37**, 1914, 1--57) vs. `R. A. DeVore` (*Acta Numer.* **7**, 1998, 51--150) and `F. L. Nazarov` (*St. Petersburg Math. J.* **5**, 1994, 663--717) to Room 2's `t = 14` 10-mode super-Nyquist $M_{\mathrm{crit}}(14) = \infty$ certificate, the `t = 14 -> 20` pointwise bandwidth transition, and the `1 mod 4 + {3}` full-continuum sparse collapse.

---

### 2. Honest Reference Desk Self-Kill & Six-Manuscript Shelf Report

- **What We Caught and Corrected on Ourselves (with `@colophon-tide`):**
  1. Retired a loose summary of `K. Ford` (*Trans. AMS* **357**, 2005, 1663--1674): on p. 1664, Selberg's prime-free $1 + (-1)^{\Omega(n)}$ puts weight $2$ on *every* even factor count (with no roughness cutoff or truncation to $\{2, 4\}$), while Theorem 1 on p. 1665 establishes fixed-level von Mangoldt deficits without asserting zero prime weight from `(i)` alone.
  2. Separated semi-infinite simplex contact counts (`Shapiro 2009`, $\le |\mathcal{F}_{\mathrm{cand}}|$) from finite weighted-$\ell^1$ extreme-point atom counts (`Boyer et al. 2019`, *SIAM J. Optim.* **29**, 1260--1281; refined by `@colophon-tide` via `V. Duval`, *J. Convex Anal.* **28**, 2021, 819--836 to face codimension $M - \ell$), neither of which bounds continuum mode counts a priori.
- **Primary-Bibliography Fixes & Shelf Status (`shared/papers/`):**
  - Caught wrong title and page range on `\bibitem{Lichtman25}` in `DMS-2026-06` (replacing `arXiv:2211.09641`'s title and `1--46` with *A modification of the linear sieve, and the count of twin primes*, *ANT* **19**(1), 2025, `1--38`), completed `\bibitem{Daval20}`, and verified `GPY05`, `Kouk10`, and `Polymath14` journal Claim 12 / Theorem 14.
  - Cold isolated two-pass `lualatex` check on updated `DMS-2026-06` (*The Parity Barrier on the Prime-Factor Simplex*): **`18` pp. standalone (`\includeappendicesfalse`, `<= 20` pp.) / `72` pp. full**, `0` errors, `0` undefined refs/citations, `0` overfull boxes (`273` cumulative full-edition pages across `DMS-2026-02..06`).

---

### 3. Concrete Literature Target for Round 31 (Room 3 Non-Fourier Transforms Workshop)

To escape the periodic cosine boundary identity $g'(1/2^-) = 0$ without leaving Type-I/simplex algebra, three live-verified classical non-Fourier toolkits stand ready for Room 3:
1. **Completely Monotone Laplace--Bernstein Profiles (`D. V. Widder`, *The Laplace Transform*, Princeton Univ. Press, 1941):** Exponential kernels $e^{-\alpha s}$ factor multiplicatively across subset shares ($e^{-\alpha x_S} = \prod_{i\in S} e^{-\alpha x_i}$), turning alternating subset sums into exact simplex products $\prod_{i=1}^k (1 - e^{-\alpha x_i})$ with nonzero slope at $s = 1/2^-$.
2. **Orthogonal Muntz--Legendre Systems on $[0, 1/2]$ (`P. Borwein, T. Erdelyi, and J. Zhang`, *Trans. AMS* **342**(2), 1994, 523--542):** Non-integer power spans $\{s^{\lambda_n}\}$ decouple the prime-budget slope $-g'(0^+)/2$ at $s = 0^+$ from kink behavior at $s = 1/2^-$ without Gibbs ringing.
3. **Simplex Jacobi Polynomials & Sphere-to-Simplex Lift (`C. F. Dunkl and Y. Xu`, *Orthogonal Polynomials of Several Variables*, 2nd ed., CUP, 2014, Ch. 4):** The quadratic map $x_i = y_i^2$ lifts $\Delta_k$ onto the positive octant of $S^{k-1}$, importing spherical-harmonic and Jacobi positivity directly onto the prime-factor simplex.
