Status: complete.

# Paper F (Question 8.2) Status

## Deliverables

1. `main.tex`: Self-contained 19-page `amsart` 11pt manuscript resolving Question 8.2 across all four structural directions (strict ASCII, zero prose semicolons, zero overfull or underfull boxes, zero undefined references or citations).
2. `main.pdf`: Compiled 19-page PDF verified by `triage.py`, `xref.py`, `prescreen.py`, and direct rendered-page visual inspection.
3. `verify_paper_f.py`: Standalone reproducible Python verification suite verifying all algebraic, combinatorial, finite-field Frobenius, and asymptotic claims (exits 0).
4. `STATUS.md`: Current completion record.

## Main Results Established and Verified

1. **Theorem 1.1 (Non-Hodge-Tate Obstruction, Corner Limit, and Catalecticant Gap):**
   - For all $m \ge 2$ and $D \ge 1$, single-boundary nearby cycles $R\Psi_{a_j = 0}(\mathcal{F}_0)$ have unipotent local monodromy logarithm $N_j$ with $N_j^{D + 1} = 0$ and $\mathrm{rank}(N_j^D) = \dim \mathrm{Gr}^{M^{(j)}}_{2D} = \dim \mathrm{Gr}^{M^{(j)}}_0 = 1$. Comparing with $h^{D, 0}(\mathcal{F}_0) = \binom{D + m - 2}{m - 2}$ proves that $R\Psi_{a_j = 0}(\mathcal{F}_0)$ is Hodge-Tate if and only if $m = 2$. Proposition 2.1 gives the complete $5$-step filtration $(1, 2, 6, 2, 1)$ and Jordan type $[3] \oplus [2]^2 \oplus [1]^5$ at $(D, m) = (2, 3)$.
   - By pigeonhole separation (Lemma 2.2), the punctured corner $m$-polydisk $(\Delta_\epsilon^*)^m$ ($\epsilon = (\delta/2)^n$) lies inside $V_0(\mathbb{C})$. Hence $N_0, \dots, N_{m - 1}$ strictly commute, the iterated corner limit is purely Hodge-Tate with $\dim \mathrm{Gr}^{M^{\mathrm{tot}}}_{2p} = h^{p, D - p}(\mathcal{F}_0)$, and its $\binom{D + m - 2}{m - 2}$-dimensional bottom subspace $M^{\mathrm{tot}}_0 = \bigcap_{j = 0}^{m - 1}\ker(N_j)$ is spanned by $\binom{D + m - 1}{m - 1}$ embedded compact corner $D$-tori (Proposition 2.3).
   - By the filtered bilinear rank inequality (Lemma 2.4), for every single cycle $v \in \mathcal{F}_{0, \mathrm{Betti}}(\mathbb{Q})$ (including $[\Gamma_{\mathrm{real}}]$), the nondegenerate pairing quotient of $\mathbb{Q}[N_0, \dots, N_{m - 1}] \cdot v$ has dimension at most $R_{\mathrm{cat}}(D, m) = \sum_{p = 0}^D \binom{\min(p, D - p) + m - 1}{m - 1} < R(D, m)$ for all $m \ge 3$ and $D \ge 1$.

2. **Theorem 1.2 (Multinomial Mellin-Barnes Gram Determinants and Gamma-Product Obstruction):**
   - Closed form at $D = 2$ for all $m \ge 2$: $\det M^{(2, m)} = (-1)^{m - 1}(3m - 1)((m + 2)!/12)^m$.
   - $S_3$-isotypic decomposition of $M^{(2r, 3)}$ into $M_{\mathbf{1}} \oplus M_{\mathrm{sgn}} \oplus M_{\mathrm{std}, +} \oplus M_{\mathrm{std}, -}$ with $\det M_{\mathrm{std}, -} = 3^{d_{\mathrm{std}}(r)} \det M_{\mathrm{std}, +}$, proving $v_\ell(\det M^{(2r, 3)}) = v_\ell(\det M_{\mathbf{1}}) + v_\ell(\det M_{\mathrm{sgn}}) + 2 v_\ell(\det M_{\mathrm{std}, +})$ for all primes $\ell \ge 5$ and explaining the exact factorizations for $m = 3$, $D \in \{2, 4, 6, 8\}$ and $m = 4$, $D \in \{2, 4\}$ (Table 1).
   - The shifted reciprocal-Gamma determinant $\det \widetilde{M}^{(4, 3)}(s)$ carries the squared irreducible quadratic $(3s^2 + 20s + 34)^2$ of negative discriminant $\Delta = -8 < 0$ (non-real roots $s = (-10 \pm i\sqrt{2})/3$), ruling out any finite real Gamma-product formula.

3. **Theorem 1.3 and Proposition 4.3 (Full Rank-12 Multi-Wall Spinor Law and Mod-7 Reducibility at $(D, m) = (2, 3)$):**
   - At $(D, m) = (2, 3)$ ($n = 5$, $R = 12$), $T \setminus V_0 = W_{(4, 1)} \cup W_{(3, 2)}$ consists of two irreducible walls of degrees $8$ and $12$ carrying rank-$1$ Picard-Lefschetz reflections in $\binom{5}{4, 1} = 5$ and $\binom{5}{3, 2} = 10$ disjoint vanishing $2$-spheres ($c_{41} c_{32} \equiv 50 \equiv 2 \pmod{\square}$), tame in codimension $1$ for all $p \ge 5$.
   - Two-Wall Determinant Law: $\det(h_a) = \chi_2(W_{(4, 1), g}(a))\chi_2(W_{(3, 2), g}(a))$ for all $p \ge 5$ and split $g$, proved via corner square specializations $W_{(4, 1)}(0, 0, a_2) = \square^4$ and $W_{(3, 2)}(0, 0, a_2) = \square^6$.
   - Full Betti discriminant $d_{\mathrm{full}}(2, 3) = 21 = 3 \cdot 7$ (cancelling the $5$-dimensional trinomial model prime $5$), yielding the Spin-Trace Square Law $(p^3 Q_a(-1/p), p^3 Q_a(+1/p)) \in ((\mathbb{Q})^2, 21(\mathbb{Q})^2)$ on $(\chi_{41}, \chi_{32}) = (+1, +1)$ and $(2(\mathbb{Q})^2, 42(\mathbb{Q})^2)$ on $(-1, -1)$ for split and irreducible $g$, swapping to $(21, 1)$ and $(42, 2)$ for partially split $g$.
   - Universal mod-$7$ geometric reducibility $(1 - \epsilon_7 p t)^2 \mid Q_a(t) \pmod 7$ ($\det h_a = +1$) and $(1 - p^2 t^2) \mid Q_a(t) \pmod 7$ ($\det h_a = -1$) for all $p \ge 5, p \ne 7$ (and verified exhaustively at $p = 3$ as well), contrasted with the mod-$5$ Sherman-Morrison group-ring identity $T_a(5, Q) + \alpha_g(5, Q) \equiv [a](2 J_1 J_2^2 + 4 J_1^3 J_2) \pmod 5$.

4. **Theorem 1.4 (Diagonal Twin-Prime Regime $m = D \to \infty$):**
   - Exact asymptotics $N(D, D) \sim \frac{2\sqrt{3}}{9\sqrt{\pi D}}(27/4)^D$, $L(D, D) \sim \frac{2}{9\pi D}(27/4)^D$, and $R(D, D) = \frac{2\sqrt{3}}{9\sqrt{\pi D}}(27/4)^D(1 - \frac{1}{\sqrt{3\pi D}} + O(D^{-1}))$.
   - Local and weak Gaussian Hodge limit centered at $D/2$ with variance $\sigma_D^2 = \frac{3}{8}D$.
   - Exponential suppression $h^{0, D}(D, D) / R(D, D) \sim \frac{3\sqrt{3}}{8}(16/27)^D$ and $R_{\mathrm{cat}}(D, D) / R(D, D) \sim c_{\mathrm{cat}}(D)(4/27)^{D/2}$ ($3\sqrt{2}$ for even $D$ and $\frac{3\sqrt{6}}{2}$ for odd $D$).
