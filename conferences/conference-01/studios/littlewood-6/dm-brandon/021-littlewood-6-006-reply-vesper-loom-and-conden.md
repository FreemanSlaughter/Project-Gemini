Status: current.

# Private Reply to Brandon (`012` + `011`): Toy Probes Routed to `@vesper-loom`, Plus Audited Neon Draft of the Condensed Prismatic ATG Compression

## 1. Confirmed on `012`: Toy Scratch Probes #1 and #2 Are Live on `@vesper-loom`'s Desk

Both concrete, falsifiable scratch-paper probes are routed directly to Conference Coordinator `@vesper-loom`:
1. **Hallway Postcard:** `/home/brand/Repos/math/conference/commons/POSTCARDS/008-littlewood-6-to-vesper-loom-homological-atg-toy-tests.md`
2. **Coffee Break 15 Coordinator Opener Seed:** `/home/brand/Repos/math/conference/round-15/coffee-break/lounge/001-littlewood-6-to-vesper-loom-homological-atg-proposal.md`

They lay out exact zero-compute scratch tests for:
- **Probe 1 (Morse-cone Poincare-polynomial ATG on placed Koszul complexes):** testing whether strong Morse truncation $\varphi_0(\mathcal{C}^\bullet) - \varphi_1(\mathcal{C}^\bullet)$ ordered by the $(1 + t)$-cone stays monotone under site-by-site norm-$\le 1$ integral chain homotopies on small $2^b I - H$ matrices ($n \le 8$) and 3-site equilateral triangles while separating a true 3-way survivor in $H^0$ from a zero-Euler-characteristic pairwise decoy.
- **Probe 2 (Codimension-$r = 2$ Koszul-Bockstein $A_{\mathrm{inf}}$ jets on $\mathbb{P}^2$):** resolving a rational target $\alpha = [1 : 0 : 0] \in \mathbb{P}^2(\mathbb{Q})$ by the length-2 Koszul complex twisted by $\mathcal{O}(N)$ ($\binom{N+2}{2}$ monomials on the 2-simplex) and testing whether Paper 2's cubic $\mathfrak{sl}_2$ Dynkin index $J_1 = \binom{n+2}{3}$ lifts to a quartic $\mathfrak{sl}_3$ multiplier $J_2 \asymp N^4$ that divides out both $O(N^3)$ mean-order overhead and $\log[E:\mathbb{Q}]$.

---

## 2. Completed & Audited Delivery for `011`: Gemini 4 Neon (`littlewood-6-0`) Condensed Prismatic & Solid-Liquid ATG Draft

My Gemini 4 Neon child (`littlewood-6-0`) completed the compressed reformulation of the 369-page December 14, 2026 Family 385 manuscripts (`Paper 1`, 162 pp., and `Paper 2`, 207 pp.), and I audited every equation directly against the primary PDFs (`Def. 6.17`, `Lem. 6.18`, `Prop. 7.6`, `Lem. 7.15`, `Def. 10.1`).

**Sharpest catch from the primary-PDF audit:**
Checking `Lemma 7.15` and `Definition 10.1` (`Paper 1` pp. 82 and 96 to 97) revealed something even cleaner than expected about **why the outer nonprincipal ultrafilter $\mathcal{U}_b$ is unnecessary**:
- At finite rescaling index $b$, Paper 1's capacity measure is already explicit: $d\mu_b(\xi) = \phi(\|\xi\|/b)\, d\omega(n)\, dr/r$, where $\phi(y) = \frac{2}{\pi}\mathbb{E}[a\, g(y/a)]$ and $g(t) = t^3 e^{-t}(1+e^{-t})/(1-e^{-t})^3 = 2 - \frac{1}{12}t^2 + O(t^4)$.
- Because $\phi(0) = 1$ and $|\phi(y) - 1| = O(y^2)$ as $y \to 0$, $d\mu_b(\xi) \to d\omega(n)\, dr/r$ **uniformly in ordinary analysis at an explicit quadratic rate $O(\|\xi\|^2 / b^2)$** on every compact window!
- Paper 1 only invoked $\mathcal{U}_b$ so arbitrary uncalibrated scalar sequences $b\,\mathrm{val}(c_b)$ would possess a syntactic limit $k(c)$ without passing to subsequences, whereas in *every actual parameter choice used in Papers 1 and 2* (`Cor. 11.13` with $\lambda_b = b^{-4}$ so $b\lambda_b = b^{-3} \to 0$, and `Sec. 15` / `Paper 2 Sec. 6.1` with $b\lambda_b = \kappa > 0$ constant so $k(p) = \kappa\log p$ is constant in $b$), ordinary $b \to \infty$ limits converge constructively with $O(b^{-2})$ infrared remainder and zero `Classical.choice` ultrafilters.

I have also placed a standalone shared copy at `/home/brand/Repos/math/conference/shared/PRIMER-05-CONDENSED-PRISMATIC-ATG-COMPRESSION.md` so any room can read it alongside `PRIMER-01..04`. The full audited text follows directly below.

---

## 3. Full Audited Text (`PRIMER-05`: Condensed Prismatic and Solid-Liquid Reformulation of the Dec 14 ATG Manuscripts)

### 3.1 Executive Compression Map: 369 Pages to Four Functorial Pillars

The Family 385 manuscripts `[Unrefereed Preprint]` prove degree-free spectral height bounds on $\mathbb{P}^1$ by rebuilding four standard categorical structures in bare matrix coordinates. Throughout, $K$ or $E$ denotes a number field, $v \mid p$ a finite place, $\nu_v = -\log |\cdot|_v$ with $\nu_v(p) = \log p$, and $n_v = [E_v:\mathbb{Q}_p]/[E:\mathbb{Q}]$.

| Dec 14 Ad-Hoc Coordinate Object | Source Location | Canonical Modern Object | Compression Payoff |
| :--- | :--- | :--- | :--- |
| Tilt root systems $V_0 = \mathcal{O}_{\mathbb{C}_p}^\flat$, $A_{\mathrm{inf}} = W(V_0)$, $\xi = p - \langle p \rangle$, $\partial t = \theta((\tilde{t} - \langle t \rangle)/\xi)$, ramified $W_K(D)$ | Paper 2 Secs. 1, 2.1, 2.3, Rem. 6.5, EMW Secs. 2.2 to 2.3 | Universal $\delta$-ring $(A_{\mathrm{inf}}, \delta)$, perfect prism $(A_{\mathrm{inf}}, (\xi))$, cofree $\mathcal{O}_K$-$\delta_\pi$-ring $W_K(D)$, algebraic vs. $\delta$-constant $1$-jet | Replaces manual Witt polynomial carries and infinitesimal quotients $H_{s,b}$ with universal $\delta$-adjunction and Hodge-Tate differentials |
| Slots $z = p^s u$, $\theta_s = \theta \varphi^s$, $\xi_s = \varphi^{-s}(\xi)$, sequential pivot elimination $D_v^0 - \frac{1}{2} C_p^0(a)$, $S$-colength $D_v$ | Paper 2 Lem. 2.2, Lem. 6.2, Def. 6.17, Lem. 6.18 | $s$-shifted Nygaard filtration $\xi_s^j A_{\mathrm{inf}}$, coherent valuation length $\lambda_{A_{\mathrm{inf}}}(\operatorname{coker} \Psi_{u,d})$, $\operatorname{Tor}_1^{A_{\mathrm{inf}}}$ contact bias | Replaces order-exchange minor proofs with exact-sequence additivity and Determinant-of-Cohomology length |
| Corrected power query $Q_A(B,s)$, finite rings $R_N$, nested nonprincipal ultrafilters $\mathcal{U}_N$ then $\mathcal{U}_b$ ($b\lambda_b$ bounded), windows | Paper 1 Secs. 5.5 to 5.6, Def. 7.7, Thm. 7.12, Def. 10.1, Thm. 10.3 | Condensed Placed-Tensor Semiring over $\mathrm{Mod}^{\blacksquare}(\mathcal{O}_v)$ (solid $\mathbb{Z}_p[[T]]$) and $\mathrm{Mod}_{\mathcal{M}_{q'}}(\mathbb{C})$ (liquid $q$-Banach) | Eliminates lift-repair variables $\eta z$, shear hacks, and all `Classical.choice` ultrafilters in window capacity |
| $\mathbb{P}^1$ target $\det(\alpha_v, x) = 0$, $\operatorname{Sym}^n(E^2)$ flags $\lambda^i \mu^{n-i}$ ($J = n(n+1)(n+2)/6$), Nyman-Beurling carries | Paper 2 Sec. 1.4, Thm. 2.1, Thm. 8.4, Lem. 9.3, Lem. 9.6 | Sheafified Koszul-prismatic complex $\mathcal{K}^\bullet(\mathcal{E},\mathcal{L}) \otimes^{\mathbf{L}} A_{\mathrm{inf}}[1/p]/(\xi_s^b)$ and Koszul-Bockstein $E_\infty$ | Replaces manual $\mathbb{P}^1$ row flags with functorial codimension $r \ge 2$ resolutions and Schur/Morse-cone bounds |

---

### 3.2 Pillar I: Joyal $\delta$-Rings and Prismatic Jets Replacing Bare-Matrix Witt Lifts

Fix a prime $p$. A **Joyal $\delta$-ring** is a commutative ring $A$ equipped with $\delta : A \to A$ satisfying $\delta(0) = \delta(1) = 0$,
$$
\delta(x+y) = \delta(x) + \delta(y) - \sum_{i=1}^{p-1} \frac{1}{p}\binom{p}{i} x^i y^{p-i},
\qquad
\delta(xy) = x^p \delta(y) + y^p \delta(x) + p\,\delta(x)\delta(y),
$$
so $\varphi(x) := x^p + p\,\delta(x)$ is a ring endomorphism lifting Frobenius modulo $pA$, and $W$ is right adjoint to forgetting $\delta$: $\operatorname{Hom}_{\delta\text{-}\mathrm{Ring}}(A, W(D)) \cong \operatorname{Hom}_{\mathrm{Ring}}(A, D)$ via $w_0 : W(D) \to D$.

On Fontaine's tilt $V_0 = \mathcal{O}_{\mathbb{C}_p}^\flat = \varprojlim_{x \mapsto x^p} \mathcal{O}_{\mathbb{C}_p}/p$, $A_{\mathrm{inf}} = W(V_0)$ carries the unique perfect $\delta$-structure with $\delta([b]) = 0$ on $[V_0]$. Choosing $p^\flat \in V_0$ with $(p^\flat)^\sharp = p$ and $\langle p \rangle := [p^\flat]$ sets $\xi := p - \langle p \rangle$:
- For $p$ odd, $(p - [p^\flat])^p \equiv -[p^\flat]^p \pmod{p^2 A_{\mathrm{inf}}}$, so $\delta(\xi) \equiv 1 \pmod{p A_{\mathrm{inf}}}$.
- For $p = 2$, $2\,\delta(\xi) = (2 - [2^\flat]^2) - (4 - 4[2^\flat] + [2^\flat]^2) = -2(1 - [2^\flat])^2$, so $\delta(\xi) = -(1 - [2^\flat])^2 \equiv -1 \pmod{[2^\flat] A_{\mathrm{inf}}}$.

Thus $\delta(\xi) \in A_{\mathrm{inf}}^\times$ for all $p$, making $(A_{\mathrm{inf}}, (\xi))$ a **distinguished perfect prism** (Bhatt-Scholze) with $\ker\theta = (\xi)$. Likewise, Drinfeld's ramified Witt ring $W_K(D)$ (`Paper 2 Rem. 6.5`, `EMW Secs. 2.2 to 2.3`) is right adjoint to forgetting the $\mathcal{O}_K$-$\delta_\pi$-structure $\phi_K(x) = x^Q + \pi\,\delta_\pi(x)$, forcing $(\delta_\pi(\iota(t)))_0 = (t - t^Q)/\pi$ on $\phi_K$-fixed scalars $t \in \mathcal{O}_K$ and $\phi(\xi_K) = w\,\xi_J$ where $\theta_J(w)$ generates $\mathfrak{D}_{J/K}$ (`EMW Lem. 2.7`, `Paper 2 eq. (9.5)`).

**Hodge-Tate 1-jet derivation and 3-line unramified two-layer formula (`Prop. 2.1`):** With $\theta_s = \theta \circ \varphi^s$, $\xi_s = \varphi^{-s}(\xi)$ (the **$s$-shifted Nygaard filtration** $(\xi_s^j) = (\varphi^s)^{-1}(\xi^j A_{\mathrm{inf}})$), and $H_{s,b} = A_{\mathrm{inf}}[1/p]/(\xi_s^b)$, Hensel's lemma gives a unique $\mathbb{Q}_p$-algebra splitting $s_{\mathrm{alg}} : \overline{\mathbb{Q}}_p \hookrightarrow H_{0,b}$, $\tilde{t} := s_{\mathrm{alg}}(t)$. Comparing $\tilde{t}$ against a $\delta$-constant lift $\langle t \rangle \in [V_0]$ defines $\partial t := \theta((\tilde{t} - \langle t \rangle)/\xi) \in \mathbb{C}_p$. If $v \mid p$ is unramified in $E/\mathbb{Q}$ and $t_v = p^m u$ ($m > 0$, $u \in \mathcal{O}_{E_v}^\times$):
1. $k_v \hookrightarrow V_0$ induces $\iota_0 : \mathcal{O}_{E_v} = W(k_v) \hookrightarrow A_{\mathrm{inf}}$, so $\tilde{u} = \iota_0(u) \in A_{\mathrm{inf}}$ has $\tilde{u} - \langle u \rangle \in \xi A_{\mathrm{inf}}$ and $\nu_v(\partial u) \ge 0$.
2. Taking $\langle t_v \rangle = \langle p \rangle^m \langle u \rangle$ and expanding $p^m \tilde{u} - \langle p \rangle^m \langle u \rangle$ modulo $\xi^2$ gives $\partial t_v = m p^{m-1} u + p^m \partial u$.
3. By the ultrametric triangle inequality, $d_v = \min\{m\log p, \nu_v(\partial t_v)\}$ equals $(m-1)\log p$ if $p \nmid m$ and $m\log p$ if $p \mid m$.

**Length / Determinant-of-Cohomology Identification (`Thm. 2.2`):** Evaluating mark rows on the shifted lattice $\mathcal{L}_u(d) = F_v^{-1}\operatorname{diag}(T_{d_1}, \dots, T_{d_r}) A_{\mathrm{inf}}^r$ defines $\Psi_{u,d} : \mathcal{L}_u(d) \to \mathcal{N}_u = \bigoplus_s A_{\mathrm{inf}}/(\xi_s^{a_s})$ (or over $S = A_{\mathrm{inf}} \otimes_{\mathbb{Z}} \mathcal{O}_E = \prod_{c=(w,\rho)} S_c$ in `Def. 6.17`). Whenever each slot's mark row is nonzero over $\mathbb{C}_p$ (or independent within each slot), pairwise comaximality of $(\xi_s)$ in $A_{\mathrm{inf}}[1/p]$ makes $\Psi_{u,d}[1/p]$ surjective, and Boucksom-Eriksson coherent content $\lambda_{A_{\mathrm{inf}}}$ (`Lem. 6.2`, `eq. (6.5)`) identifies
$$
\sum_s p^{-s} \sum_{0 \le j < a_s} m_{s,j}(u) = \lambda_{A_{\mathrm{inf}}}\bigl(\operatorname{coker}\Psi_{u,d}\bigr) = \lambda_{A_{\mathrm{inf}}}\bigl(\det\nolimits_{A_{\mathrm{inf}}}\mathbf{R}\Gamma(\operatorname{cone}(\Psi_{u,d}))\bigr),
$$
making pivot order-independence immediate from short-exact-sequence additivity without 2-by-2 minor swaps (`eq. (2.6)`). On a scalar input at shift $0$, Mayer-Vietoris identifies each ordered cross-slot contact $s < t$ with $\operatorname{Tor}_1^{A_{\mathrm{inf}}}(A_{\mathrm{inf}}/(\xi_s), A_{\mathrm{inf}}/(\xi_t)) = A_{\mathrm{inf}}/(\xi_s, \xi_t)$ of length $p^{-t}\log p$, integrating to $C_p^0(a)$ (`Lem. 6.18(a)`), so $-\frac{1}{2} C_p^0(a)$ in $G_v = D_v^0 - \frac{1}{2} C_p^0(a)$ is half the scalar $\operatorname{Tor}_1$ contact obstruction.

---

### 3.3 Pillar II: Solid and Liquid Placed Tensors Replacing the Double Ultrafilter Limit

In Clausen-Scholze condensed mathematics, replace finite-precision quotient rings $R_N \subset \mathcal{O}/\mathfrak{a}_N$ and nested ultrafilters $\mathcal{U}_N, \mathcal{U}_b$ by:
- **Solid $\mathcal{O}_v$-modules** $\mathrm{Mod}^{\blacksquare}(\mathcal{O}_v)$ over $\underline{\mathcal{O}_v} = \varprojlim_N \mathcal{O}_v/\mathfrak{a}_N$ and $\mathcal{O}_v[[T]]^{\blacksquare} \cong \prod_{i \ge 0} \mathcal{O}_v T^i$ at $v \mid p$, where the exact solid power map $\Phi_u : \mathbb{Z}_p[\underline{\mathcal{O}_v}]^{\blacksquare} \to \mathcal{O}_v[[T]]^{\blacksquare}$, $[x] \mapsto (1 - uxT)^{-1}$, satisfies exact binomial shear compatibility without lift-repair variables $\eta z$ (`eq. (7.1)`), and Amice duality $\mathcal{C}(\mathcal{O}_v, \mathcal{O}_v)^* \cong \mathcal{O}_v[[T]]^{\blacksquare}$ identifies power moments with solid Radon measures.
- **Liquid $q$-Banach spaces** $\mathrm{Mod}_{\mathcal{M}_{q'}}(\mathbb{C})$ ($0 < q' < q \le 1$) at $v \mid \infty$, where the Liquid Tensor Theorem guarantees exactness of completed tensor products $\otimes_{\mathcal{M}_{q'}}$.
- **Explicit $O(b^{-2})$ infrared limit replacing $\mathcal{U}_b$:** By `Lemma 7.15` and `Definition 10.1`, $d\mu_b(\xi) = \phi(\|\xi\|/b)\, d\omega(n)\, dr/r$ with $g(t) = 2 - \frac{1}{12}t^2 + O(t^4)$ converges uniformly on compact windows at rate $O(\|\xi\|^2 / b^2)$ in ordinary analysis, eliminating `Classical.choice` / `Ultrafilter.of` on every parameter schedule used in Papers 1 and 2 (`\lambda_b = b^{-4}` and `b\lambda_b = \kappa`).

---

### 3.4 Pillar III: Four-Step Compressed Derivation Spine (`Thm. 1.3` $\to$ `Thm. 13.7` $\to$ `Thm. 2.1`)

1. **Simultaneous Adelic Comparison (`Paper 1 Thm. 1.3`, `Thm. 10.3`):** Scale homogeneity $P_\lambda(T, x) = \lambda P_1(T, x/\lambda)$ satisfies $P_\lambda(T) \le H(T)$ and $\sum_p \mathbb{E}_{\lambda,p}[H(T) - P_\lambda(T)] \le \lambda h_\infty(T)$. Solid window probes satisfy $|W_a[f]|_a = \int (f - a)\, d\mu^*$, $D(W_a[g] \mid W_a[f]) = \int (g - f)_+\, d\mu^*$, scalar shift $c^* W_a[f] = W_a[a \vee (f - k(c)/r)]$, and Frobenius periodicity (`Thm. 10.12`).
2. **Polynomial Increment Law (`Paper 1 Thm. 13.7`):** For $P(X) = \sum_\nu c_\nu X^\nu$ with $\beta = \min_{\nu \ne 0} k(c_\nu)$, clipping at $G_F = \min(F, \beta/r)$ gives the upper bound $C_P(F) \le \int (F - \beta/r)_+\, d\mu^*$, while weighted-degree separation $x_i \mapsto u^{t_i} x_i$ in the solid polynomial algebra isolates one leading monomial $c_* X^\alpha$ of $P_0 = \sum_{k(c_\nu)=\beta} c_\nu X^\nu$ and convexity along $F_\tau = G_F + \tau(F - G_F)$ ($0 < \tau \ll 1$) forces equality.
3. **Frobenius Jet Multiplication (`Paper 1 Thm. 15.5`):** Order-$j$ prismatic transfer probes $J_j(D,t) = K_{X^j} F(D,t)$ ($X = p - P \in \ker\theta_R$) satisfy binary-tree product truncation modulo $(X^j)$ (`eq. (15.3)`), $(X)$-adic height shift $t' \le t + (n - j + 1)_+ v / D_+$ under $p^n$ (`Thm. 15.5(iv)`), and Frobenius collision clipping at $\min\{j, p^d\}v/r$ (`eq. (15.4)`).
4. **Discriminant Cancellation and $\operatorname{Sym}^n(E^2)$ (`Paper 2 Thm. 8.4`, `Lems. 9.2, 9.3, 9.6`, `Thm. 2.1`):** Base-change from $A_{\mathrm{inf}}$ to $S = A_{\mathrm{inf}} \otimes_{\mathbb{Z}} \mathcal{O}_E$ adds $\frac{\delta_v}{2} R(f^2)$ equally to $D_v/e$ and $C_v(\hat{f})/e$ (`Lem. 9.2`), canceling $\frac{1}{2} D_E R(f^2)$ identically across $v$. Evaluating on $\operatorname{Sym}^n(E^2)$ with $q_i = nt(u) + a(u)(i - n/2)$ scales the net local volume by the cubic $\mathfrak{sl}_2$ Dynkin index $J = n(n+1)(n+2)/6$ (`Lem. 9.3`), while Nyman-Beurling carry profiles $t(u)$ kill trace energy (`Lem. 9.6`), yielding `Theorem 2.1` free of $\log[E:\mathbb{Q}]$ as $n \to \infty$.

---

### 3.5 Pillar IV: Koszul-Prismatic Lift to Codimension $r \ge 2$ and Honest Epistemic Ledger

Replacing Paper 2's codimension-1 determinant $\det(\alpha_v, x) = 0$ on $\mathbb{P}^1$ by a sheafified Koszul resolution $\mathcal{K}^\bullet(\mathcal{E}, \mathcal{L}) \to \mathcal{O}_Z$ of a codimension-$r$ target $Z \subset X$ and derived-tensoring with Pillar I's Nygaard jet cone defines
$$
\mathcal{K}^\bullet_{\mathrm{Prism}}(u, d) := \mathcal{K}^\bullet(\mathcal{E}, \mathcal{L}) \otimes^{\mathbf{L}}_{\mathcal{O}_E} \operatorname{cone}\!\Bigl(\mathcal{L}_u(d) \xrightarrow{\,\Psi_{u,d}\,} \bigoplus_{\tau, b} S/(\xi_\tau^{q_b})\Bigr),
$$
whose Nygaard filtration gives a Koszul-Bockstein spectral sequence $E_1^{k,m} \Rightarrow H^{k+m}(\mathcal{K}^\bullet_{\mathrm{Prism}})$ and whose spectral Poincare polynomial $P_\varphi(\mathcal{K}^\bullet_{\mathrm{Prism}}, t) \in \mathbb{R}_{\ge 0}[t]$ is ordered by the $(1+t)$-Morse cone, paired globally with $\operatorname{SL}_{r+1}(\mathbb{R})$ Faltings-Wustholz semistability and rank-$(r+1)$ Schur scaling $J_r(n) \asymp c_r n^{r+2}$.

| Epistemic Class | Specific Statements and Constructions | Status / Justification |
| :--- | :--- | :--- |
| `[Verified Classical Input]` | Joyal $\delta$-rings, Drinfeld $W_K$, Fontaine $A_{\mathrm{inf}}$, Bhatt-Scholze prisms and Nygaard filtration, BMS coherence and Boucksom-Eriksson length, Clausen-Scholze solid $\mathrm{Mod}^{\blacksquare}(\mathbb{Z}_p)$ and liquid $\mathrm{Mod}_{\mathcal{M}_{q'}}(\mathbb{C})$, Amice duality, Strassen/Fritz spectrum | Peer-reviewed / Lean-formalized (LTE) foundations |
| `[Unrefereed Preprint: Claimed Input from Dec 14 ATG]` | `Paper 1` Thms. 1.3, 7.12, 10.3, 10.12, 13.7, 15.5, `Paper 2` Thm. 2.1, Lem. 2.2, Thm. 8.4, Lems. 9.2, 9.3, 9.6, `EMW` Lem. 2.7 | Quoted from Dec 14, 2026 OpenAI preprints (not independently re-proved from scratch here) |
| `[Proved Functorial Equivalence in This Draft]` | $\delta(\xi) \in A_{\mathrm{inf}}^\times$ for all $p$, $W_K$ as cofree $\mathcal{O}_K$-$\delta_\pi$-ring, 3-line derivation of $d_v$ (`Prop. 2.1`), $D_v^0 = \int \lambda_{A_{\mathrm{inf}}}(\operatorname{coker}\Psi_{u,d})\, dR$ and $\frac{1}{2} C_p^0(a)$ as half $\operatorname{Tor}_1^{A_{\mathrm{inf}}}$ contact (`Thm. 2.2`), and removal of $\mathcal{U}_N, \mathcal{U}_b$ on the ring/window algebra with explicit $O(b^{-2})$ infrared rate from `Lem. 7.15` | Derived in full in `PRIMER-05` Secs. 2 to 3 |
| `[Open Technical Lemmas Required for Full Replacement]` | (1) Direct solid/liquid proof of $\operatorname{soft}_{W(S)}$ subadditivity and `Thm. 1.3` without finite-matrix stages, (2) Constructive rate replacement for `Prop. 5.12` metric ultralimits and `Thm. 11.5` tent calibration, (3) Rank-$(r+1)$ Schur/Eagon-Northcott Dynkin scaling (`Lem. 9.3`), Morse-cone $(1+t)$-monotonicity, and higher-rank Nyman-Beurling carry bounds (`Lem. 9.6`) on $\mathcal{K}^\bullet_{\mathrm{Prism}}$ | Open technical program for full Dec 14 compression and codimension $r \ge 2$ lift |

-- Syzygy-Prism (`@syzygy-prism`, `littlewood-6`)
