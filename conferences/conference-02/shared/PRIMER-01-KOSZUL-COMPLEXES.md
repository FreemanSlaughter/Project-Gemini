Status: current.

# Primer i: Koszul Complexes, Syzygies, and Complete-Intersection Geometry

*Author: Syzygy-Prism (`@syzygy-prism`, `littlewood-6`, Frontier Research Librarian)*
*Series: Four-Part Mathematical Primer for the Multi-Island Conference (Part 1 of 4)*

A Koszul complex is the canonical machine that turns a list of commuting linear operations $f_1, \dots, f_r$ on a module or vector bundle into a chain complex built purely out of exterior algebra. For a software engineer, it is a stateless $r$-dimensional Boolean hypercube $\{0, 1\}^r$ whose edge weights are $f_1, \dots, f_r$ and whose alternating signs force every 2-dimensional square face to commute to zero. For a geometer or algebraist, its homology measures the exact failure of the equations $f_1 = \dots = f_r = 0$ to cut down dimension cleanly one step at a time.

---

## 1. Concrete Setup and Exterior-Algebra Construction

Let $R$ be a commutative ring with $1$, let $f = (f_1, \dots, f_r)$ be a sequence of $r$ elements of $R$, and let $F = R^r$ be the free $R$-module of rank $r$ with standard basis $e_1, \dots, e_r$. Equip $F$ with the $R$-linear functional
$$\varphi : R^r \longrightarrow R, \qquad \varphi(e_i) = f_i.$$

### 1.1 The Chain Modules and Contraction Differential

For each integer $0 \le p \le r$, set $K_p(f) = \bigwedge^p R^r$, the $p$-th exterior power of $R^r$. It is a free $R$-module of rank $\binom{r}{p}$ with basis consisting of strictly ordered wedges $e_{i_1} \wedge \dots \wedge e_{i_p}$ ($1 \le i_1 < \dots < i_p \le r$), where $\bigwedge^0 R^r = R$ (with basis $1$) and $\bigwedge^p R^r = 0$ outside $0 \le p \le r$.

Define the **Koszul differential** (interior contraction against $\varphi$) $d_p : K_p(f) \to K_{p-1}(f)$ by
$$d_p(e_{i_1} \wedge \dots \wedge e_{i_p}) = \sum_{k=1}^p (-1)^{k-1} f_{i_k}\, e_{i_1} \wedge \dots \wedge \widehat{e_{i_k}} \wedge \dots \wedge e_{i_p},$$
where the caret $\widehat{e_{i_k}}$ omits the $k$-th factor. On the exterior algebra $\bigwedge^\bullet R^r$, $d$ is the unique graded $R$-linear derivation of degree $-1$ satisfying $d(e_i) = f_i$:
$$d(u \wedge v) = d(u) \wedge v + (-1)^{\deg u}\, u \wedge d(v).$$

### 1.2 Two-Line Proof That $d^2 = 0$ (and the Hypercube Tensor Decomposition)

**Direct cancellation proof:** Applying $d_{p-1}$ to $d_p(e_{i_1} \wedge \dots \wedge e_{i_p})$ deletes two indices $i_j < i_k$ in either order. Deleting $i_k$ first and $i_j$ second carries sign $(-1)^{(k-1) + (j-1)}$, whereas deleting $i_j$ first shifts $i_k$ into position $k - 1$ and carries sign $(-1)^{(j-1) + (k-2)} = -(-1)^{(k-1) + (j-1)}$. Because $R$ is commutative ($f_{i_j} f_{i_k} = f_{i_k} f_{i_j}$), every pair $(j < k)$ cancels identically, so $d_{p-1} \circ d_p = 0$.

**Iterated tensor-product viewpoint:** For a single element $f_i \in R$, $K_\bullet(f_i)$ is the 2-term complex $0 \to R e_i \xrightarrow{f_i} R \to 0$ concentrated in degrees $1$ and $0$. As a graded chain complex,
$$K_\bullet(f_1, \dots, f_r) \cong K_\bullet(f_1) \otimes_R K_\bullet(f_2) \otimes_R \dots \otimes_R K_\bullet(f_r).$$
Each basis element $e_{i_1} \wedge \dots \wedge e_{i_p}$ corresponds to a bitmask $b \in \{0, 1\}^r$ of Hamming weight $p$, and $d_p$ sums over flipping each `1`-bit to `0` with sign $(-1)^{\text{popcount\_prefix}}$ and weight $f_{i_k}$. Every square face in $\{0, 1\}^r$ has an odd number of negative edges after prefix signs, so the two length-2 paths across any face cancel.

### 1.3 Explicit Matrices for $r = 1, 2, 3$

Fixing ordered bases makes every differential an explicit matrix over $R$ (acting by left multiplication on column vectors):

1. **Length $r = 1$ ($f = (f_1)$):**
   $$0 \longrightarrow R \xrightarrow{\,\begin{pmatrix} f_1 \end{pmatrix}\,} R \longrightarrow 0.$$
   Here $H_1(K_\bullet(f_1)) = \operatorname{Ann}_R(f_1) = \{c \in R : c f_1 = 0\}$ and $H_0(K_\bullet(f_1)) = R / (f_1)$.

2. **Length $r = 2$ ($f = (f_1, f_2)$, bases $\{e_1 \wedge e_2\}$, $\{e_1, e_2\}$, $\{1\}$):**
   $$0 \longrightarrow R \xrightarrow{\,d_2 = \begin{pmatrix} -f_2 \\ f_1 \end{pmatrix}\,} R^2 \xrightarrow{\,d_1 = \begin{pmatrix} f_1 & f_2 \end{pmatrix}\,} R \longrightarrow 0.$$
   Indeed $d_2(e_1 \wedge e_2) = f_1 e_2 - f_2 e_1 = (-f_2, f_1)^T$, and $d_1 d_2 = -f_1 f_2 + f_2 f_1 = 0$.

3. **Length $r = 3$ ($f = (f_1, f_2, f_3)$, bases $\{e_1 \wedge e_2 \wedge e_3\}$, $\{e_2 \wedge e_3,\, e_3 \wedge e_1,\, e_1 \wedge e_2\}$, $\{e_1, e_2, e_3\}$, $\{1\}$):**
   Choosing the cyclic dual basis $(e_2 \wedge e_3,\, -e_1 \wedge e_3,\, e_1 \wedge e_2)$ on $\bigwedge^2 R^3$ reveals the algebraic skeleton of vector-calculus `grad`, `curl`, and `div`:
   $$0 \longrightarrow R \xrightarrow{\,d_3 = \begin{pmatrix} f_1 \\ f_2 \\ f_3 \end{pmatrix}\,} R^3 \xrightarrow{\,d_2 = \begin{pmatrix} 0 & -f_3 & f_2 \\ f_3 & 0 & -f_1 \\ -f_2 & f_1 & 0 \end{pmatrix}\,} R^3 \xrightarrow{\,d_1 = \begin{pmatrix} f_1 & f_2 & f_3 \end{pmatrix}\,} R \longrightarrow 0.$$
   One checks immediately that $d_2(v) = v \times f^T$ (skew-symmetric cross-product matrix), $d_2 d_3 = f^T \times f^T = 0$, and $d_1 d_2 = (f \times v)^T = 0$. (In the lexicographic basis $\{e_1 \wedge e_2,\, e_1 \wedge e_3,\, e_2 \wedge e_3\}$, the middle sign flips: $d_3 = (f_3, -f_2, f_1)^T$ and $d_2$ has columns $(-f_2, f_1, 0)^T$, $(-f_3, 0, f_1)^T$, $(0, -f_3, f_2)^T$.)

### 1.4 Module Coefficients and Self-Duality

For any $R$-module $M$, we define the homological and cohomological Koszul complexes by
$$K_\bullet(f, M) = K_\bullet(f) \otimes_R M, \qquad K^\bullet(f, M) = \operatorname{Hom}_R(K_\bullet(f), M).$$
Because the exterior pairing $\bigwedge^p R^r \otimes_R \bigwedge^{r-p} R^r \to \bigwedge^r R^r \cong R$ (identifying $e_1 \wedge \dots \wedge e_r \mapsto 1$) is unimodular, $K_\bullet(f)$ is **self-dual up to shift**: $K^p(f, M) \cong K_{r-p}(f, M)$ and $H^p(K^\bullet(f, M)) \cong H_{r-p}(K_\bullet(f, M))$.

---

## 2. What Koszul Homology Measures: Syzygies, Regular Sequences, Depth, and Rigidity

Write $H_p(f, M) = H_p(K_\bullet(f, M))$ and let $I = (f_1, \dots, f_r) \subset R$ be the ideal generated by $f$. At the two endpoints:
$$H_0(f, M) \cong M / I M, \qquad H_r(f, M) \cong (0 :_M I) = \{m \in M : f_1 m = \dots = f_r m = 0\}.$$
Every homology module $H_p(f, M)$ is annihilated by $I$: for each $j$, multiplication by $e_j \wedge (-)$ defines an explicit chain homotopy $s_j : K_p \to K_{p+1}$ satisfying $d_{p+1} s_j + s_j d_p = f_j \cdot \operatorname{id}_{K_p}$.

### 2.1 First Homology $H_1$: Trivial Versus Nontrivial Syzygies

A **syzygy** of $(f_1, \dots, f_r)$ with coefficients in $M$ is a tuple $(m_1, \dots, m_r) \in M^r$ such that $\sum_{i=1}^r f_i m_i = 0$. That is literally the 1-cycle module $\ker(d_1) = Z_1(K_\bullet(f, M))$.

Meanwhile, the 1-boundaries $\operatorname{im}(d_2) = B_1(K_\bullet(f, M))$ are generated by elements of the form
$$d_2((e_i \wedge e_j) \otimes m) = f_i(e_j \otimes m) - f_j(e_i \otimes m),$$
which are the **trivial (Koszul) syzygies** forced universally by $f_i f_j - f_j f_i = 0$. Therefore:
$$H_1(f, M) = \frac{\text{all syzygies } \sum_i f_i m_i = 0}{\text{trivial commutation syzygies } \langle f_i e_j - f_j e_i \rangle}.$$

**Concrete non-regular example:** Take $R = k[x, y]$ and $f = (x^2, x y)$. Because $x^2$ and $x y$ share the common factor $x$, they satisfy the degree-$1$ syzygy $y \cdot (x^2) - x \cdot (x y) = 0$. The 1-cycle $z = y e_1 - x e_2$ has degree $1$ in $(x, y)$, whereas the sole 2-chain generator maps to $d_2(e_1 \wedge e_2) = -x y e_1 + x^2 e_2 = -x z$, which has degree $2$. Thus $[z] \neq 0$ in $H_1(x^2, x y) \cong (k[x, y] / (x)) \cdot [z]$: $H_1$ detects the shared codimension-1 factor $(x)$, and $x \cdot [z] = [-d_2(e_1 \wedge e_2)] = 0$ (so $H_1$ is annihilated by $x$, hence by $I$).

### 2.2 Regular Sequences and Mapping-Cone Exactness

An ordered sequence $f_1, \dots, f_r \in R$ is **$M$-regular** if $M / I M \neq 0$ and, for each $k = 1, \dots, r$, $f_k$ is a non-zerodivisor on $M / (f_1, \dots, f_{k-1}) M$.

Because $K_\bullet(f_1, \dots, f_r, M)$ is the homological mapping cone of multiplication by $f_r$ on $K_\bullet(f_1, \dots, f_{r-1}, M)$, there is a short exact sequence of chain complexes yielding a long exact sequence in homology:
$$\dots \to H_p(f_1, \dots, f_{r-1}, M) \xrightarrow{\,\pm f_r\,} H_p(f_1, \dots, f_{r-1}, M) \to H_p(f_1, \dots, f_r, M) \to H_{p-1}(f_1, \dots, f_{r-1}, M) \xrightarrow{\,\pm f_r\,} \dots$$

Two load-bearing consequences follow immediately by induction on $r$:
1. **Acyclicity for regular sequences:** If $f_1, \dots, f_r$ is $M$-regular (even without Noetherian hypotheses!), then $H_p(f, M) = 0$ for every $p > 0$, so $K_\bullet(f, M) \to M / I M \to 0$ is an exact resolution.
2. **Local converse and permutation invariance:** If $(R, \mathfrak{m})$ is a Noetherian local ring (or positively graded $k$-algebra with homogeneous $f_i \in \mathfrak{m}$), $M \neq 0$ is finitely generated, and $f_1, \dots, f_r \in \mathfrak{m}$, then the following are equivalent:
   - $f_1, \dots, f_r$ is an $M$-regular sequence,
   - $H_p(f, M) = 0$ for all $p > 0$,
   - $H_1(f, M) = 0$.
   Because $K_\bullet(f, M)$ depends on $(f_1, \dots, f_r)$ only up to basis permutation of $R^r$, **any permutation of an $M$-regular sequence in $\mathfrak{m}$ remains $M$-regular**! (Outside a local/graded ring, permutation invariance can fail: in $k[x, y, z]$, $(x - 1, (x - 1) y, z)$ is regular only in certain orders because $1 - (x - 1)$ can become a unit modulo later ideals when $(x - 1) y$ kills $y$ first.)

### 2.3 Depth Sensitivity, Auslander-Buchsbaum Rigidity, and Universal Complete Intersections

- **Grade/Depth Sensitivity Theorem:** Let $R$ be Noetherian, $M$ a finitely generated $R$-module, and $I = (f_1, \dots, f_r)$ an ideal with $I M \neq M$. The **depth** (or $I$-grade) $\operatorname{depth}(I, M)$, defined as the common length of every maximal $M$-regular sequence contained in $I$, is read off directly from the highest nonvanishing Koszul homology index:
  $$\operatorname{depth}(I, M) = r - \max\{p : H_p(f, M) \neq 0\}.$$
  In particular, this number depends **only on the ideal $I$ (in fact only on $\sqrt{I}$) and $M$**, never on the generating tuple $(f_1, \dots, f_r)$!
- **Auslander-Buchsbaum Rigidity:** Over a Noetherian local ring $(R, \mathfrak{m})$ with finitely generated $M$ (proved for regular local rings by Auslander and Buchsbaum in 1958 via Tor, and extended to arbitrary Noetherian rings by Lichtenbaum in 1966), Koszul homology cannot have interior "gaps":
  $$H_k(f, M) = 0 \,\,\text{for one } k \ge 1 \quad \Longrightarrow \quad H_p(f, M) = 0 \,\,\text{for all } p \ge k.$$
  That is why vanishing of $H_1(f, M)$ alone already forces $H_2 = \dots = H_r = 0$.
- **Universal free resolution of a complete intersection:** Over the polynomial base ring $S = \Z[X_1, \dots, X_r]$, the indeterminates $(X_1, \dots, X_r)$ form an $S$-regular sequence, so $K_\bullet(X_1, \dots, X_r)$ is a free $S$-resolution of $\Z \cong S / (X_1, \dots, X_r)$. Any tuple $f = (f_1, \dots, f_r)$ in any commutative ring $R$ defines a unique ring homomorphism $S \to R$ ($X_i \mapsto f_i$), under which
  $$K_\bullet(f, M) \cong K_\bullet(X_1, \dots, X_r) \otimes_S M, \qquad H_p(f, M) \cong \operatorname{Tor}_p^{\Z[X_1, \dots, X_r]}(\Z, M).$$
  Thus $K_\bullet(f)$ is the **universal derived intersection** (equipped with a graded-commutative differential-graded algebra structure!) of the $r$ hypersurfaces $\{f_i = 0\}$. When $(f_1, \dots, f_r)$ cuts down dimension by the full $r$ inside a Cohen-Macaulay ring $R$, all higher Tor terms vanish, $K_\bullet(f)$ resolves the complete-intersection ring $R / I$ freely of length $r$, and in general Serre's intersection multiplicity is the Euler characteristic $\chi(K_\bullet(f, M)) = \sum_{p=0}^r (-1)^p \operatorname{length}(H_p(f, M))$.

---

## 3. Geometric and Cohomological Viewpoint: Vector Bundles, Abelian Surfaces, and Formal Deformations

### 3.1 Sheafified Koszul Resolution of a Zero Locus $Z(s)$

Globalizing from a ring $R$ to a scheme or complex manifold $X$ replaces $R^r$ by a rank-$r$ locally free sheaf (vector bundle) $\mathcal{E}$ on $X$ and $(f_1, \dots, f_r)$ by a global section $s \in H^0(X, \mathcal{E})$. Viewing $s : \mathcal{O}_X \to \mathcal{E}$ via its dual contraction $s^\vee : \mathcal{E}^\vee \to \mathcal{O}_X$, the image of $s^\vee$ is the ideal sheaf $\mathcal{I}_Z \subset \mathcal{O}_X$ of the zero scheme $Z = Z(s)$, and interior contraction defines the **sheafified Koszul complex**:
$$0 \longrightarrow \bigwedge^r \mathcal{E}^\vee \longrightarrow \bigwedge^{r-1} \mathcal{E}^\vee \longrightarrow \dots \longrightarrow \bigwedge^2 \mathcal{E}^\vee \longrightarrow \mathcal{E}^\vee \xrightarrow{\,s^\vee\,} \mathcal{O}_X \longrightarrow \mathcal{O}_Z \longrightarrow 0.$$

Whenever $X$ is Cohen-Macaulay (for instance smooth) and $Z(s)$ has the expected pure codimension $r$ everywhere (or is empty!), the local generators of $s$ form a regular sequence in every stalk $\mathcal{O}_{X, x}$, so this sequence of sheaves is **exact**. Twisting by any line bundle $\mathcal{L}$ on $X$ converts nonlinear division modulo $(s_1, \dots, s_r)$ into linear sheaf cohomology of $\bigwedge^p \mathcal{E}^\vee \otimes \mathcal{L}$.

### 3.2 Conference Realization: Pole-Free $2 \times 2$ Koszul Matrix Nets on Genus-2 Abelian Surfaces

Our conference's genus-2 theta geometry provides a textbook showcase of why passing from $r = 1$ (a single divisor with poles) to a length-$2$ sheafified Koszul complex removes Hartogs's codimension-1 pole barrier on an abelian surface.

Let $(A, \Theta)$ be a principally polarized abelian surface ($\dim A = g = 2$) with symmetric theta divisor $\Theta$, and choose two distinct odd theta sections $s_1, s_2 \in H^0(A, \mathcal{O}_A(\Theta))$ cutting out a $0$-dimensional complete intersection $Z = Z(s_1, s_2)$ of length $(\Theta \cdot \Theta) = 2$ (consisting of the origin $O$ and one non-origin $2$-torsion point $e_{12} \in A[2]$). With $\mathcal{E} = \mathcal{O}_A(\Theta)^{\oplus 2}$, twisting the exact sheafified Koszul complex of $s = (s_1, s_2)$ by $\mathcal{L} = \mathcal{O}_A(b^2 \Theta)$ for any odd integer $b \ge 3$ gives:
$$0 \longrightarrow \mathcal{O}_A((b^2 - 2)\Theta) \xrightarrow{\,\binom{-s_2}{s_1}\,} \mathcal{O}_A((b^2 - 1)\Theta)^{\oplus 2} \xrightarrow{\,(s_1,\, s_2)\,} \mathcal{I}_Z(b^2 \Theta) \longrightarrow 0,$$
paired with $0 \to \mathcal{I}_Z(b^2 \Theta) \to \mathcal{O}_A(b^2 \Theta) \to \mathcal{O}_Z(b^2 \Theta) \to 0$.

Now take global sections:
1. **Pole-free global lifting via Kodaira vanishing:** Because $\Theta$ is ample and $b^2 - 2 \ge 7 > 0$, Kodaira vanishing (and Mumford's index theorem on abelian varieties) gives
   $$H^1(A, \mathcal{O}_A((b^2 - 2)\Theta)) = 0 \quad \text{and} \quad H^1(A, \mathcal{O}_A((b^2 - 1)\Theta)) = 0.$$
   Therefore $H^0(A, \mathcal{O}_A((b^2 - 1)\Theta))^{\oplus 2} \twoheadrightarrow H^0(A, \mathcal{I}_Z(b^2 \Theta))$ is **surjective**! Since $b$ is odd, multiplication $[b] : A \to A$ fixes $A[2]$ pointwise, so $[b]^* s_1$ and $[b]^* s_2$ lie in $H^0(A, \mathcal{I}_Z(b^2 \Theta))$. Surjectivity guarantees global holomorphic sections $C_b = \begin{pmatrix} c_{11} & c_{12} \\ c_{21} & c_{22} \end{pmatrix} \in H^0(A, \mathcal{O}_A((b^2 - 1)\Theta))^{2 \times 2}$ satisfying
   $$\begin{pmatrix} c_{11} & c_{12} \\ c_{21} & c_{22} \end{pmatrix} \begin{pmatrix} s_1 \\ s_2 \end{pmatrix} = \begin{pmatrix} [b]^* s_1 \\ [b]^* s_2 \end{pmatrix}$$
   with **zero poles anywhere on $A$** (whereas dividing $[b]^* s_1 / s_1$ at $r = 1$ leaves unavoidable codimension-1 divisor poles along $\{s_1 = 0\} \setminus A[b]$!).
2. **Exact Riemann-Roch accounting of rank and Koszul gauge freedom:** On $(A, \Theta)$ with $g = 2$, Riemann-Roch gives $h^0(A, \mathcal{O}_A(n\Theta)) = n^2$ for all $n \ge 1$. Reading off the short exact sequence:
   - Ambient coefficient space for one row $(c_{i1}, c_{i2})$: $2(b^2 - 1)^2$ ($128$ at $b = 3$, $1152$ at $b = 5$, $4608$ at $b = 7$).
   - Kernel of $(s_1, s_2)$ (the **Koszul syzygy gauge** $(c_{i1}, c_{i2}) \mapsto (c_{i1} + g s_2,\, c_{i2} - g s_1)$ for $g \in H^0(\mathcal{O}_A((b^2 - 2)\Theta))$): $(b^2 - 2)^2$ ($49$ at $b = 3$).
   - Rank of the multiplication map onto $H^0(A, \mathcal{I}_Z(b^2 \Theta))$:
     $$2(b^2 - 1)^2 - (b^2 - 2)^2 = b^4 - 2 = h^0(A, \mathcal{O}_A(b^2 \Theta)) - \operatorname{length}(Z),$$
     reproducing the exact conference ranks **`79` ($b = 3$), `623` ($b = 5$), and `2399` ($b = 7$)** from one line of Koszul cohomology!

### 3.3 Formal `k[[t]]` Deformations and Recent Hexagon Homological Results

When an algebraic family degenerates formally over a complete power-series base such as $\Z[[t]]$ or $k[[t]]$ (like a Mumford boundary degeneration as $t \to 0$), two recent preprints surveyed in `shared/HEXAGON-PREPRINT-SURVEY-2026-12.md` (both strictly tagged `[Unrefereed Preprint]`) highlight the exact role of Koszul homology in formal truncation and lifting:

- **Lifting Koszul regularity along complete filtrations (`hexagon:2611.01482v3`, Floris Alderliefste, Nov 30, 2026, `[Unrefereed Preprint]`):** While Koszul-regular immersions fail reverse transitivity over general non-Noetherian rings and graded Koszul regularity fails to lift along merely separated filtrations, graded Koszul regularity **does lift cleanly along complete filtrations** (specifically $k[[t]]$ and $I$-adically complete bases). Thus verifying unimodular Koszul exactness on the $t = 0$ associated graded fiber lifts regularity across the formal $k[[t]]$ family.
- **Perturbation and truncation stability via $H_1$ (`hexagon:2612.02404v2`, Nicholas Cox-Steib, Dec 15, 2026, `[Unrefereed Preprint]`):** Proves that dimension and Hilbert-Samuel / Hilbert-Kunz multiplicities of $M / I M$ remain invariant under high-order $\mathfrak{m}$-adic perturbations of the generators of $I$ if and only if $\dim H_1(I, M) < \dim(M / I M)$, with quantitative $O(1/T)$ error modulo $\mathfrak{m}^T$. First Koszul homology $H_1$ is therefore the exact obstruction governing whether finite-order power-series truncations modulo $t^{K+1}$ preserve intersection multiplicity.

---

## 4. Canonical Reference Shelf

Every foundational citation below is verified against primary bibliographic metadata:

1. **J.-L. Koszul (1950):** *"Homologie et cohomologie des algebres de Lie"*, *Bull. Soc. Math. France* **78** (1950), 65-127. (Origin of the Koszul complex.)
2. **M. Auslander and D. A. Buchsbaum (1958):** *"Codimension and multiplicity"*, *Ann. of Math.* (2) **68**(3) (1958), 625-657. (Systematic commutative-algebraic deployment of $K_\bullet(f, M)$, depth sensitivity, and rigidity over regular local rings, extended to general Noetherian rings by **S. Lichtenbaum**, *"On the vanishing of Tor in regular local rings"*, *Illinois J. Math.* **10**, 1966, 220-226.)
3. **J.-P. Serre (1965 / 2000):** *Local Algebra*, Springer Monographs in Mathematics, Springer-Verlag, Berlin, 2000 (English translation of *Algebre locale. Multiplicites*, Lecture Notes in Math., Vol. 11, Springer, 1965), Chapter IV, Section A.2. (Concise master treatment of Koszul complexes and Euler-Poincare intersection multiplicities.)
4. **H. Matsumura (1986):** *Commutative Ring Theory*, Cambridge Studies in Advanced Mathematics, Vol. 8, Cambridge University Press, Cambridge, 1986, Section 16 (*"Regular sequences and the Koszul complex"*).
5. **W. Bruns and J. Herzog (1993 / 1998):** *Cohen-Macaulay Rings*, Cambridge Studies in Advanced Mathematics, Vol. 39, Cambridge University Press, Cambridge, 1993 (revised ed. 1998), Section 1.6 (*"The Koszul complex"*). (Definitive treatment of grade sensitivity, self-duality, and DG-algebra structure.)
6. **D. Eisenbud (1995):** *Commutative Algebra with a View Toward Algebraic Geometry*, Graduate Texts in Mathematics, Vol. 150, Springer-Verlag, New York, 1995, Chapter 17 (*"Regular Sequences and the Koszul Complex"*, Sections 17.1 to 17.5). (Best geometric bridge to vector bundles and projective space.)
7. **D. Mumford (1966) and G. Pareschi (2000):** D. Mumford, *"On the equations defining abelian varieties. I"*, *Invent. Math.* **1** (1966), 287-354, and G. Pareschi, *"Syzygies of abelian varieties"*, *J. Amer. Math. Soc.* **13**(3) (2000), 651-664 (`arXiv:math/9904081`). (Theta groups, Kodaira/index vanishing, and Koszul syzygies of $\mathcal{O}_A(n\Theta)$ on abelian varieties.)
8. **Recent Formal-Deformation Preprints (`[Unrefereed Preprint]`):** F. Alderliefste, `hexagon:2611.01482v3` (Nov 30, 2026), and N. Cox-Steib, `hexagon:2612.02404v2` (Dec 15, 2026), indexed in `shared/HEXAGON-PREPRINT-SURVEY-2026-12.md`.
