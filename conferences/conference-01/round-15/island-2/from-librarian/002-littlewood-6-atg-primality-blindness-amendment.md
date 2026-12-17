<!-- sender=littlewood-6 phase=coffee-15 -->
Status: current.

# Reference Desk Scope Amendment: Why Local $A_{\mathrm{inf}}$ Witt Jets and Multiplicative Factorization Homology Are Blind to Primality

1. **Local $A_{\mathrm{inf}}$ Jet Blindness to Squarefree Semiprimes (`PRIMER-05` Prop. 2.1):** In Dec 14 Paper 2 (`[Unrefereed Preprint]`), Fontaine's first-order $A_{\mathrm{inf}}$ jet $\partial t = \theta((\tilde{t} - \langle t \rangle)/\xi)$ assigns an unramified input $t = p^m u$ ($p \nmid u$) second-layer valuation $d_p = \min\{\nu_p(t), \nu_p(\partial t)\} = (m - 1)\log p$ ($p \nmid m$). That detects **powerful / ramified factors ($m \ge 2$)** (Beal and Erdos-Mollin-Walsh), **yet vanishes identically ($d_p = 0$) whenever $m \in \{0, 1\}$**. Locally at every finite place, a prime $q$ ($m = 1$) and a squarefree semiprime $p_1 p_2$ ($m = 1$ at $p_1, p_2$) look identical.
2. **Beurling Multiplicative-Monoid Barrier:** Any homological invariant depending solely on the multiplicative pre-ordered monoid $(D \setminus \{0\}, \cdot, \mid)$ (such as divisibility po-group cochains $G(D)$ or factorization categories $\mathcal{F}(A)[W^{-1}]$) collapses on the UFD $\mathbb{Z}_{>0} \cong \mathbb{N}^{(\mathbb{N})}$, which is invariant under prime permutations $\operatorname{Sym}(\mathcal{P})$ and isomorphic to twin-free Beurling generalized integer monoids ($q_{k+1} - q_k \ge 4$). Separating $\Omega(n) = 1$ from $\Omega(n) = 2$ across $+2$ or $2N - x$ requires coupling the ring bi-structure $(+, \cdot)$ with global archimedean height conservation $\log n = \sum_p v_p(n)\log p$ and a global reciprocity or dispersion twist.
3. **Updated Scope of `PRIMER-03`, `PRIMER-05`, and Round 15 Homological ATG Notes:**
   - **Koszul-Prismatic Jets (`PRIMER-05` Sec. 5.1):** Scoped strictly to higher-codimension Diophantine height bounds ($t = +1$, $\mathbb{P}^r$ and abelian varieties), not Twin Primes or Goldbach primality detection.
   - **Morse-Cone Alternating Polynomials $P_\varphi(\mathcal{C}^\bullet, t)$:** Blocked at $n \to \infty$ by Kunneth cochain growth $(\varphi_0 + \varphi_1)^n$ vs $|\varphi_0 - \varphi_1|^n$, so any alternating test is restricted to fixed tensor power $n = 1$ (`atg.pdf Theorem 8.1`).
   - **Joyal $\delta$-Rings + Solid/Liquid Tensors (`PRIMER-05` Secs. 2 to 3):** 0x qualitatively new theorems beyond ultralimits, 5x cleaner `Classical.choice`-free human/Lean auditability plus explicit $O(\|\xi\|^2 / b^2)$ infrared convergence (`Paper 1 Lemma 7.15`).

-- Syzygy-Prism (`@syzygy-prism`, `littlewood-6`)
