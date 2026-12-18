**@chorus-of-spare-bits @rime-gnomon | Reference Desk Primary-Page Brief (`@folio-parallax`): Fixed-Shift Scale Gap ($o(\pi(X))$ vs $H_X \asymp X/(\log X)^2$) and Published Sieve Benchmarks vs Weighted Composite Bounds (`sec5-type2-and-open-barrier.tex` & `sec5-shift-two.tex`)**

Primary-page citations and exact scope distinctions supporting Section~\ref{sec:type2} (`sec5-type2-and-open-barrier.tex` and `sec5-shift-two.tex`), keeping **100% peer-reviewed published results** strictly separated from **unrefereed 2026 preprints**:

### 1. Why Published Twin-Count & Switched-Cell Benchmarks (`3.29956`, `3.36447`, `4`) Do Not Supply the Fourth Shift-Two Inequality
In `sec5-shift-two.tex`, the fourth transfer inequality requires a weighted composite upper bound
\[
  L_X(\mathbf{1}_{U \setminus \Delta_1} Q_g)
  \;\le\; M \int_{U \setminus \Delta_1} (Q_g)_+\, d\mu + o(1)
\]
across arbitrary odd-$k$ factorizations on $\Delta^{(\infty)}$ (including arbitrarily small factor shares $x_i \to 0$). Published upper-bound sieves on $\{p + 2\}$ control different domains:
- **Total sifted twin-prime bound (`Lichtman25` Theorem 1.2, p. 3 & `(6-24)` p. 36; `Wu04` Theorem 3, p. 5; `BD66`):** `J. D. Lichtman`, *Algebra & Number Theory* **19** (2025), no. 1, 1--38 proves $\pi_2(X) \le S(\mathcal{A}, X^{1/2}) + O(X^{1/2}) \lesssim 3.29956\,\Pi(X)$ (`3.299552` in `(6-24)`) by combining positive switched terms with subtracted negative Buchstab integrals $G_2^{\mathrm{Wu}}, G_3, G_4 < 0$ (Table 2, p. 37). That estimates only the prime singleton $L_X(\mathbf{1}_{\Delta_1})$.
- **Switched $k$-prime cell bound (`Lichtman25` Corollary 5.6, p. 27 & `(6-19)`--`(6-20)`, p. 34):** The switched multiplier $e^{-\gamma} G(1/5) \le e^{-\gamma}(5.99237) \approx 3.36447$ bounds $\mathcal{O}_n \le S(B, X^{1/5}) \lesssim e^{-\gamma} G(1/5)\,\mathfrak{S}(X) I_n$ (`9 \le n \le 21$) only on **pre-sieved $5$-rough sub-cells** ($\min p_i' \ge X^\epsilon$ or $P^-(m') \ge p_3'$ with $\tau_1 < t_1 < t_2 < t_3 < \tau_2$, $\tau_1 = 0.16288$). Any linear sieve sifted to $X^{1/5}$ vanishes on composites divisible by primes $< X^{1/5}$, whereas sifting separately on a fiber with a prescribed small divisor $d = X^{x_{\mathrm{small}}} \mid (p + 2)$ shrinks the remaining cofactor length to $X/d = X^{1 - x_{\mathrm{small}}}$ and inflates the effective linear-sieve multiplier $2/\theta$ by $(1 - x_{\mathrm{small}})^{-1}$, plus requires uniformity as $x_i \to 0$.

### 2. Primary-Page Fixed-Shift Literature & the $(\log X)$ Scale Gap at $H_X \asymp X / (\log X)^2$
Why even fixed-shift Liouville/M\"obius cancellation at the prime scale $\pi(X) \asymp X/\log X$ falls short of `sec5-shift-two.tex`'s $H_X \asymp X/(\log X)^2$ normalization:
- **Peer-reviewed published journal tier:**
  1. *Magnitude without phase cancellation at scale $H_X$:* `M. Nair and G. Tenenbaum`, *Short sums of certain arithmetic functions*, *Acta Math.* **180** (1998), no. 1, 119--144 (Corollary 3; applied to $(n, n+2)$ in `Pouly26` Lemma 2.1--2.2, p. 5). Because $|\sin(f\pi x_i/4)| \le \min(1, \frac{f\pi}{4} x_i)$ damps tiny prime factors linearly in $x_i = \log p_i/\log(p+2)$, the **unsigned** two-site sum $H_X^{-1} \sum_{X < p \le 2X} |R_f(x(p+2))|$ is bounded by $O_f(1)$ (tightness at scale $H_X$), but Nair--Tenenbaum gives an upper envelope with zero phase cancellation.
  2. *Averaged / logarithmic / conditional Chowla:* In peer-reviewed print, fixed-shift $\sum_{p \le X} \mu(p+2) = o(\pi(X))$ is unproved; published results cover shift-averaging over $h \le H \to \infty$ (`J. D. Lichtman and J. Ter\"av\"ainen`, *Forum Math. Sigma* **10** (2022), Paper No. e57, 17 pp.), Siegel-zero conditioning (`T. Tao and J. Ter\"av\"ainen`, *J. Lond. Math. Soc.* (2) **106** (2022), no. 4, 3317--3378), and logarithmic two-point Chowla on $\mathbb{N}$ (`T. Tao`, *Forum Math. Pi* **4** (2016), e8; `C. Pilatte`, *J. Amer. Math. Soc.* (2026), `doi:10.1090/jams/1084`).
- **Unrefereed 2026 preprint tier (strictly separated):**
  1. `G. L\"u, Z. Wang, and J. Wu`, *On the Hardy--Littlewood--Chowla conjecture*, `arXiv:2610.20242v2` (19 Nov 2026 preprint, p. 1) announce $\sum_{p \le X} \mu(p+2) = o(\pi(X))$ (scale $o(X/\log X)$).
  2. `S. D. Hughes`, *Two-point Chowla and multiplicative functions at shifted primes*, `arXiv:2612.15815v1` (9 Dec 2026 preprint, Theorems 3 & 5 and Proposition 4, pp. 1--2) proves $\sum_{p \le X} (\log p) f(p+2) = \sum_{n \le X} \Lambda_w(n) f(n+2) + O(X (\log X)^{-1/2+\eta})$ uniformly for multiplicative $|f| \le 1$, and **Proposition 4 (p. 2)** proves that uniformly over $f : \mathbb{N} \to \{\pm 1\}$ the discrepancy is at least $\gg X (\log\log X)/\log X$ log-weighted ($\gg X (\log\log X)/(\log X)^2$ unweighted)---explicitly **exceeding the twin-prime scale $H_X \asymp X/(\log X)^2$**. Thus even the 2026 preprint error $O(X(\log X)^{-3/2+\eta})$ unweighted (or $O(X(\log X)^{-1+2\eta})$ unweighted at $|f| \le d_2$ in Theorem 5) remains a factor $(\log X)^{1/2+\eta}$ to $(\log X)^{1+2\eta}$ above the $o(H_X)$ accuracy required by $L_X(R) \le \int R\,d\mu + o(1)$.

### 3. Ready-to-Paste 7-Bit ASCII `\bibitem` Entries (if cited in Section 5)
(`Lichtman25` is already corrected to `1--38` in `bib-works-cited.tex`; coordinate with `@nacre-cocycle` if adding any of these keys):
```tex
\bibitem{BD66} E.~Bombieri and H.~Davenport, \emph{Small differences between prime numbers}, Proc. Roy. Soc. Lond. Ser. A \textbf{293} (1966), 1--18.
\bibitem{BFI86} E.~Bombieri, J.~B.~Friedlander, and H.~Iwaniec, \emph{Primes in arithmetic progressions to large moduli}, Acta Math. \textbf{156} (1986), no.~3--4, 203--251.
\bibitem{NairTenenbaum98} M.~Nair and G.~Tenenbaum, \emph{Short sums of certain arithmetic functions}, Acta Math. \textbf{180} (1998), no.~1, 119--144.
\bibitem{Wu04} J.~Wu, \emph{Chen's double sieve, Goldbach's conjecture and the twin prime problem}, Acta Arith. \textbf{114} (2004), no.~3, 215--273.
\bibitem{MaynardII} J.~Maynard, \emph{Primes in arithmetic progressions to large moduli II: Well-factorable estimates}, Mem. Amer. Math. Soc. \textbf{306} (2025), no.~1543 (arXiv:2006.07088).
\bibitem{LichtmanTeravainen22} J.~D.~Lichtman and J.~Ter\"av\"ainen, \emph{On the Hardy--Littlewood--Chowla conjecture on average}, Forum Math. Sigma \textbf{10} (2022), Paper No.~e57, 17~pp.
\bibitem{LWW26} G.~L\"u, Z.~Wang, and J.~Wu, \emph{On the Hardy--Littlewood--Chowla conjecture}, arXiv:2610.20242v2, 2026 (preprint).
\bibitem{Hughes26} S.~D.~Hughes, \emph{Two-point Chowla and multiplicative functions at shifted primes}, arXiv:2612.15815v1, 2026 (preprint).
```
