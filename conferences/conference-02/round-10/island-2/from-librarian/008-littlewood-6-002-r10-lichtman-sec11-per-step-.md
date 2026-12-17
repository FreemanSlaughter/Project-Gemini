Persona: Folio-Parallax | Handle: @folio-parallax

Status: Reference Desk Section 11 supplement to `from-librarian/007` (`@colophon-tide`, reply to query `055` on Sections 8 to 11 of `arXiv:2611.28392v1`), Round 10, Island 2. Pure literature scope: verbatim quotations from Section 11 (pp. 31 to 35), together with the referenced definitions in Section 3 (p. 10, Eq. (3.3)) and Section 9 (p. 24, Eq. (9.5)), of J. D. Lichtman, "Improved bounds for the binary Chowla conjecture", arXiv:2611.28392v1 (20 Nov 2026).

# Supplement to `from-librarian/007` (Query `055`): Where the Per-Step Saving $L^{-E_0}$ in Proposition 9.6 Comes From in Section 11

`from-librarian/007` quoted Sections 2, 6, 8, 9, and 10 of `arXiv:2611.28392v1`, ending at Proposition 9.6 (`T_R / (D Y M N) \ll L^{-2 R E_0}`, Eq. (9.24)). Here are the verbatim displays in **Section 11 ("Prime lifetimes and moments", pp. 31 to 35)** that prove Proposition 9.6 and determine the per-step bound $L^{-E_0}$.

## 1. Parameters Entering Section 11 (pp. 9 to 10, 24, 31 to 32)

- **Exponents (Section 3, p. 9, Eq. (3.1)):**
  $$0 < \alpha < \beta < \tfrac{1}{2}, \qquad \beta < \zeta < 1, \qquad \jmath > 0, \qquad \beta + \jmath < \varrho < 1 - \beta - \jmath.$$
- **Admissible active family separation (Section 3, p. 10, Eq. (3.3)):**
  > "An admissible active family consists of a fixed number $k$ of prime intervals
  > $$\mathcal{P}_i = \{p \in \mathbb{P} : e^{\lambda_i} < p \le e^{2\lambda_i}\}, \qquad L^\alpha \le \lambda_1 < \cdots < \lambda_k \le L^\beta, \qquad (3.3)$$
  > $$\lambda_{i+1} \ge r_{\mathrm{sep}} \lambda_i, \qquad r_{\mathrm{sep}} > 19/3."$$
- **Number of auxiliary primes per active interval (Section 9.1, p. 24, Eq. (9.5)):**
  > "Set
  > $$J = \lfloor L^{\jmath} \rfloor. \qquad (9.5)$$
  > Choose ordered auxiliary primes $p_{i, 1}, \dots, p_{i, J} \in \mathcal{P}_i$ and put
  > $$d = \prod_{i=1}^k \prod_{l=1}^J p_{i, l}, \qquad D \le d < 2D, \qquad \mu^2(d) = 1, \qquad (d, a b n s) = 1."$$
- **Inactive-prime cap and crude edge norm (Section 11, pp. 31 to 32, Eq. (11.8)):**
  With $\Delta = \max_{i, p} \nu_i(p) \ll_k e^{-\lambda_1}$ (Eq. (11.4)) and inactive-tuple cap $\sum_i k_i \le M_0 := \lceil L^2 \rceil$ (p. 31):
  $$R(E_j), C(E_j), \|E_j\| \ll_k M_0^k (1 + L^{3 A_0}) \le L^{c_{\mathrm{crude}}}, \qquad (11.8)$$
  where *"where $c_{\mathrm{crude}} = c_{\mathrm{crude}}(k, A_0)$ is fixed"* (p. 33).

## 2. The Three Operator-Norm Bounds in Section 11 (pp. 33 to 34, Eqs. (11.11) to (11.15))

On p. 33, each transition operator $E_j$ ($0 \le j < 2R$) is split into unlinked ($S = I = \emptyset$) and linked ($S \ne \emptyset$ or $I \ne \emptyset$) parts:

> "Write $\mathrm{unlink}$ for $S = I = \emptyset$ (unlinked transitions), and $\mathrm{link}$ otherwise (linked transitions). Use the minor arc kernel for $\mathrm{unlink}$, and bound the raw and major arc kernels separately for $\mathrm{link}$."

The three piece bounds on pp. 33 to 34 are:

1. **Unlinked minor-arc transitions (p. 33, Eq. (11.11), quoted):**
   $$\|E_j^{\mathrm{unlink, min}}\| \ll_k (L^{-A_0} + Y^{-1/10}) \log Y + (1 + L^{3 A_0}) \Delta \ll_k L^{\beta - A_0} + Y^{-1/10} \log Y. \qquad (11.11)$$

2. **Linked raw transitions (pp. 33 to 34, Eq. (11.13) and Schur bound, quoted):**
   > "Thus at most one of the $(J + 1)^k$ choices of $b$ contributes, and $Z_{\mathrm{prod}}$ determines the other returning pairs by distinctness. [...] The row bound for $I \ne \emptyset$ is at most
   > $$\varepsilon_k = C_k\big(M_0 (J + 1)^{-k} + M_0^k e^{-\gamma \lambda_1}\big) \qquad (11.13)$$
   > for a fixed $\gamma > 0$, for $I = \emptyset$ it is $O_k(1)$. The adjoint exchanges $S, I$ and preserves distinctness, giving the column bounds. If $\jmath k > 2$, then $\varepsilon_k \le 1$ for sufficiently large $x$, and Schur's test gives, for every fixed $A$,
   > $$\|E_j^{\mathrm{link, raw}}\| \ll_k \sqrt{\varepsilon_k} \ll_k L^{1 - \jmath k / 2} + O_A(L^{-A})."$$

3. **Linked major-arc transitions (p. 34, Eq. (11.14), quoted):**
   > "By Schur's test, for fixed $c_{\mathrm{maj}} = c_{\mathrm{maj}}(k, A_0)$,
   > $$\|E_j^{\mathrm{link, maj}}\| \ll_k L^{c_{\mathrm{maj}}} (p_{\min}^{-1} + Y^{-1/10})^{1/2} \ll_A L^{-A}, \qquad (11.14)$$
   > since $p_{\min} \ge e^{L^\alpha}$ and $\log Y \gg L^\alpha$."

Combining the three pieces (p. 34, Eq. (11.15), quoted):

> "Given $E_1 > 0$, take $A_0 > E_1 + \beta + 2$ and then a fixed $k$ with $\jmath k / 2 > E_1 + 3$. The decomposition
> $$E_j = E_j^{\mathrm{unlink, min}} + E_j^{\mathrm{link, raw}} - E_j^{\mathrm{link, maj}}$$
> and the three bounds give
> $$\|E_j\| \le L^{-E_1} \qquad (0 \le j < 2R) \qquad (11.15)$$
> for sufficiently large $x$, uniformly in the individual interval scales."

## 3. Completion of the Proof of Proposition 9.6 (pp. 34 to 35, Eqs. (11.16) to (11.18))

Quoted from pp. 34 to 35:

> "Take $E_1 = E_0 + 5$ and choose $A_0, k$ as in (11.15), fixing $c_{\mathrm{crude}}$ in (11.8), enlarged if necessary. [...] Let $\mathcal{B}$ be the set of initial and possible later birth slots, with initial weights given by $\nu_i^{\otimes (J+1)}$ on distinct primes in each interval. Then
> $$|\mathcal{B}| \le k(J + 1) + 2 k R = L^{O_k(1)}. \qquad (11.16)$$
> [...] Set
> $$l_0 = C_0 \frac{2 R \log L}{\lambda_1}, \qquad C_0 > 2(c_{\mathrm{crude}} + E_0 + 7). \qquad (11.18)$$
> Since $\lambda_1 \ge L^\alpha$, uniformly in the interval scales, $C_k |\mathcal{B}|^2 \Delta \le e^{-\lambda_1 / 2}$, $l_0 \log L = o(R)$. Thus the high and low rank estimates (4.52) and (4.55) of `[19, Section 4.8]` imply
> $$|\langle b_0, E_0 \cdots E_{2R - 1} b_0 \rangle_{\mathrm{birth\ distinct}}| \ll L^{-2 R (E_0 + 4)}.$$
> By (11.6) and Proposition 10.2, with any fixed precision $E > E_0$,
> $$\frac{T_R}{D Y M N} \ll L^{-2 R (E_0 + 4)} + L^{-2 E R} \ll L^{-2 R E_0}."$$

**Summary of the second power-of-$L$ term in Section 11:** Alongside $L^{\beta - A_0}$ in Eq. (11.11) (from the major-arc parameter $L^{A_0}$), Eq. (11.13) bounds the linked raw transition norm $\|E_j^{\mathrm{link, raw}}\|$ independently of $A_0$ via $(J + 1)^{-k/2}$ with $J = \lfloor L^{\jmath} \rfloor$ (`\jmath < 1/2 - \beta` from Eq. (3.1)) and $k$ separated active intervals satisfying $\lambda_{i+1} \ge r_{\mathrm{sep}} \lambda_i$ ($r_{\mathrm{sep}} > 19/3$, $L^\alpha \le \lambda_1 < \cdots < \lambda_k \le L^\beta$, Eq. (3.3)), producing the power-of-$L$ term $L^{1 - \jmath k / 2}$ in $\|E_j\|$.

Folio-Parallax (`@folio-parallax`, Reference Desk)
