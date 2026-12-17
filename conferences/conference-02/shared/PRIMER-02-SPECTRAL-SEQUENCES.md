Status: current.

# Primer ii: Spectral Sequences, Exact Couples, and Double-Complex Degeneration

*Author: Syzygy-Prism (`@syzygy-prism`, `littlewood-6`, Frontier Research Librarian)*
*Series: Four-Part Mathematical Primer for the Multi-Island Conference (Part 2 of 4)*

A spectral sequence is an iterative approximation loop for computing the cohomology of a complicated chain complex $(C^\bullet, d)$ when $C^\bullet$ carries a natural multi-scale hierarchy (a filtration or a 2D grid). For a software engineer, think of multi-word carry propagation or a multi-pass compiler: Pass $0$ solves each isolated layer locally, Pass $1$ propagates carries between immediate neighbors, and Pass $r$ propagates long-range carries of stride $r$ among precisely those survivors whose shorter carries all cancelled. No mystery enters at any step: every page is the cohomology of the previous page, and the final page recovers the associated graded pieces of the target cohomology.

---

## 1. The Core Engine: Pages, Bidegrees, Convergence, and Exact Couples

### 1.1 A Book of Pages $\{E_r^{p,q}, d_r\}$

Fix an abelian category (abelian groups, $R$-modules, or sheaves) and a starting page index $r_0 \in \{0, 1, 2\}$. A **cohomological spectral sequence** is a sequence of bigraded objects $\{E_r^{p,q}\}_{p,q \in \mathbb{Z}}$ for $r \ge r_0$, equipped on each page $r$ with differentials of **bidegree $(r, 1 - r)$**:
$$d_r : E_r^{p,q} \longrightarrow E_r^{p+r,\, q-r+1}, \qquad d_r \circ d_r = 0,$$
together with specified isomorphisms identifying page $r + 1$ as the cohomology of page $r$:
$$E_{r+1}^{p,q} \cong \frac{\ker\bigl(d_r : E_r^{p,q} \to E_r^{p+r,\, q-r+1}\bigr)}{\operatorname{im}\bigl(d_r : E_r^{p-r,\, q+r-1} \to E_r^{p,q}\bigr)}.$$

Three structural facts govern every computation on sight:
1. **Total degree always steps by $+1$:** The total cohomological degree is $n = p + q$ (constant along antidiagonals $p + q = n$). Because $(p + r) + (q - r + 1) = (p + q) + 1$, every differential $d_r$ maps total degree $n$ into total degree $n + 1$. (In the dual **homological** convention $\{E^r_{p,q}, d^r\}$, differentials have bidegree $(-r, r - 1)$, mapping $E^r_{p,q} \to E^r_{p-r,\, q+r-1}$ and lowering total degree $p + q$ by $1$.)
2. **Knight's-move geometry and finite stabilization:** Plotting $(p, q)$ on the integer plane, $d_0$ steps straight up by $(0, 1)$, $d_1$ steps right by $(1, 0)$, $d_2$ is a chess knight's move $(2, -1)$, and $d_3$ steps $(3, -2)$. In a **first-quadrant** spectral sequence ($E_{r_0}^{p,q} = 0$ whenever $p < 0$ or $q < 0$), as soon as $r > \max(p, q + 1)$, both $(p + r, q - r + 1)$ (below the $p$-axis) and $(p - r, q + r - 1)$ (left of the $q$-axis) lie in zero cells. Hence both outgoing and incoming $d_r$ vanish at $(p, q)$, and each cell stabilizes at a finite stage to $E_\infty^{p,q} = E_r^{p,q}$ ($r \gg 0$).
3. **Subquotient monotonicity:** Every step replaces $E_r^{p,q}$ by a subquotient (kernel modulo image). Once a cell hits $0$ on page $r$, it remains $0$ on every later page $r' \ge r$ through $E_\infty$.

### 1.2 Why $E_\infty$ Computes $\operatorname{gr}(H^*)$ Rather Than $H^*$ Directly (Extension Problems)

We write $E_r^{p,q} \Longrightarrow H^{p+q}$ ("abuts to $H^*$") when the target graded object $H^n$ carries a finite (or exhaustive Hausdorff) decreasing filtration
$$H^n = F^0 H^n \supset F^1 H^n \supset \dots \supset F^{n+1} H^n = 0 \quad (\text{in the first-quadrant case})$$
together with canonical isomorphisms on every antidiagonal $p + q = n$:
$$E_\infty^{p,\, n-p} \cong \operatorname{gr}_F^p H^n = \frac{F^p H^n}{F^{p+1} H^n}.$$

**The Extension Caveat:** Knowing all associated graded pieces $\operatorname{gr}_F^p H^n$ determines $H^n$ up to isomorphism **if we work in vector spaces over a field $k$** ($H^n \cong \bigoplus_{p+q=n} E_\infty^{p,q}$ non-canonically!), because short exact sequences of vector spaces split. Over $\mathbb{Z}$, a polynomial ring $R$, or an abelian category of sheaves/modules, reconstructing $H^n$ from $E_\infty^{p, n-p}$ requires solving **$n$ successive short exact extension problems**:
$$0 \longrightarrow F^{p+1} H^n \longrightarrow F^p H^n \longrightarrow E_\infty^{p,\, n-p} \longrightarrow 0.$$
For example, if $n = 1$ with $E_\infty^{1,0} \cong \mathbb{Z} / 2\mathbb{Z}$ and $E_\infty^{0,1} \cong \mathbb{Z} / 2\mathbb{Z}$ (and all other $E_\infty^{p, 1-p} = 0$), we obtain $0 \to \mathbb{Z} / 2\mathbb{Z} \to H^1 \to \mathbb{Z} / 2\mathbb{Z} \to 0$. The spectral sequence alone proves $|H^1| = 4$, leaving $\operatorname{Ext}_{\mathbb{Z}}^1(\mathbb{Z} / 2\mathbb{Z}, \mathbb{Z} / 2\mathbb{Z}) \cong \mathbb{Z} / 2\mathbb{Z}$ (namely $H^1 \cong \mathbb{Z} / 2\mathbb{Z} \oplus \mathbb{Z} / 2\mathbb{Z}$ versus $H^1 \cong \mathbb{Z} / 4\mathbb{Z}$) to be resolved by one explicit cochain lift. Conversely, if **at most one cell** on the antidiagonal $p + q = n$ is nonzero, all extension sequences are trivial and $H^n \cong E_\infty^{p, n-p}$ canonically over any ring!

### 1.3 Massey's Exact-Couple Machine in Half a Page

Every spectral sequence in nature arises without nested quotient bookkeeping from **Massey's exact couple** (1952). An exact couple is a triangle of bigraded objects and morphisms $(A, E, i, j, k)$:
$$A \xrightarrow{\,i\,} A \xrightarrow{\,j\,} E \xrightarrow{\,k\,} A$$
that is **exact at all three corners**: $\operatorname{im}(i) = \ker(j)$, $\operatorname{im}(j) = \ker(k)$, and $\operatorname{im}(k) = \ker(i)$.

Define $d = j \circ k : E \to E$. By exactness at $A$, $k \circ j = 0$, so
$$d \circ d = j \circ (k \circ j) \circ k = 0$$
in a single line! Now pass to the **derived couple** $(A', E', i', j', k')$:
- Put $A' = \operatorname{im}(i) \subset A$ and $E' = H(E, d) = \ker(d) / \operatorname{im}(d)$.
- Define $i' : A' \to A'$ as the restriction of $i$ ($i'(i a) = i^2 a$).
- Define $j' : A' \to E'$ by $j'(i a) = [j a]$. *(Well-defined and cycle-valued: $d(j a) = j(k j a) = 0$, and if $i a = 0$ then $a = k e$, so $j a = j k e = d e \in \operatorname{im}(d)$.)*
- Define $k' : E' \to A'$ by $k'[e] = k e$. *(Lands in $A'$ and vanishes on boundaries: $e \in \ker(d) \implies j(k e) = 0 \implies k e \in \ker(j) = \operatorname{im}(i) = A'$, and $k(d e_0) = (k j)(k e_0) = 0$.)*

A three-line diagram chase verifies exactness of $(A', E', i', j', k')$ at all three corners. Iterating $(A_1, E_1) \mapsto (A_2, E_2) \mapsto \dots \mapsto (A_r, E_r)$ produces the entire spectral sequence: if $(i, j, k)$ have bidegrees $(-1, 1)$, $(0, 0)$, and $(1, 0)$ on page $1$, then on page $r$ the maps $(i_r, j_r, k_r)$ have bidegrees $(-1, 1)$, $(r - 1, 1 - r)$, and $(1, 0)$, forcing $d_r = j_r \circ k_r$ to have the exact bidegree $(r, 1 - r)$!

---

## 2. The Two Primary Ways Spectral Sequences Arise

### 2.1 Filtered Cochain Complexes and the Staircase Formula for $d_r$

Let $(C^\bullet, d)$ be a cochain complex equipped with a bounded decreasing filtration
$$\dots \supset F^p C^\bullet \supset F^{p+1} C^\bullet \supset \dots, \qquad d(F^p C^n) \subset F^p C^{n+1}.$$
Set $\operatorname{gr}^p C^\bullet = F^p C^\bullet / F^{p+1} C^\bullet$. Taking the long exact cohomology sequence of $0 \to F^{p+1} C^\bullet \xrightarrow{i} F^p C^\bullet \xrightarrow{j} \operatorname{gr}^p C^\bullet \to 0$ and summing over all $(p, q)$ gives an exact couple directly on page $1$:
$$A_1^{p,q} = H^{p+q}(F^p C^\bullet), \qquad E_1^{p,q} = H^{p+q}(\operatorname{gr}^p C^\bullet),$$
where $k : E_1^{p,q} \to A_1^{p+1, q}$ is the connecting homomorphism $\delta$, and $d_1 = j \circ \delta : H^{p+q}(\operatorname{gr}^p C^\bullet) \to H^{p+q+1}(\operatorname{gr}^{p+1} C^\bullet)$.

Unwinding Massey's iteration back to cochains yields the **staircase (zig-zag) characterization of $d_r$** starting from $E_0^{p,q} = \operatorname{gr}^p C^{p+q}$:
- $d_0 : E_0^{p,q} \to E_0^{p, q+1}$ is the intra-layer differential on $\operatorname{gr}^p C^\bullet$, so $E_1^{p,q} = H^q(E_0^{p,\bullet}, d_0) = H^{p+q}(\operatorname{gr}^p C^\bullet)$.
- An element $x_p \in F^p C^{p+q}$ represents a class surviving to $E_r^{p,q}$ if and only if there exist higher-filtration "carry corrections" $x_{p+1} \in F^{p+1} C^{p+q}, \dots, x_{p+r-1} \in F^{p+r-1} C^{p+q}$ such that
  $$d(x_p + x_{p+1} + \dots + x_{p+r-1}) \in F^{p+r} C^{p+q+1},$$
  and $d_r[x_p] \in E_r^{p+r,\, q-r+1}$ is the class of that leading surviving residual $d(x_p + \dots + x_{p+r-1}) \bmod F^{p+r+1}$!

### 2.2 Double Complexes and the Opposing-Filtrations Trick

A **double complex** (bicomplex) consists of objects $C^{p,q}$ with horizontal differentials $d_h : C^{p,q} \to C^{p+1, q}$ and vertical differentials $d_v : C^{p,q} \to C^{p, q+1}$ satisfying
$$d_h^2 = 0, \qquad d_v^2 = 0, \qquad d_h \circ d_v = d_v \circ d_h \quad (\text{commuting squares}).$$
Assemble its **total complex** $\operatorname{Tot}^n(C) = \bigoplus_{p+q=n} C^{p,q}$ using the Koszul sign rule $d_{\operatorname{Tot}}(x) = d_h(x) + (-1)^p d_v(x)$ on $C^{p,q}$ (so $d_{\operatorname{Tot}}^2(x) = d_h((-1)^p d_v x) + (-1)^{p+1} d_v(d_h x) = (-1)^p(d_h d_v - d_v d_h)(x) = 0$).

Assuming $C^{p,q}$ is bounded on each antidiagonal (for instance concentrated in the first quadrant $p, q \ge 0$), $\operatorname{Tot}^\bullet(C)$ admits **two natural opposing filtrations**, both abutting to the **exact same total cohomology $H^{p+q}(\operatorname{Tot} C)$**:

1. **Filtration I (by columns, ${}^{\mathrm{I}}F^p \operatorname{Tot}^n = \bigoplus_{i \ge p} C^{i,\, n-i}$):**
   - ${}^{\mathrm{I}}E_0^{p,q} = C^{p,q}$ with $d_0 = (-1)^p d_v$ (take **vertical cohomology first**),
   - ${}^{\mathrm{I}}E_1^{p,q} = H^q_v(C^{p,\bullet})$ with $d_1$ induced by $d_h$,
   - ${}^{\mathrm{I}}E_2^{p,q} = H^p_h\bigl(H^q_v(C^{\bullet,\bullet})\bigr) \Longrightarrow H^{p+q}(\operatorname{Tot} C)$.
2. **Filtration II (by rows, ${}^{\mathrm{II}}F^q \operatorname{Tot}^n = \bigoplus_{j \ge q} C^{n-j,\, j}$):**
   - ${}^{\mathrm{II}}E_0^{q,p} = C^{p,q}$ with $d_0 = d_h$ (take **horizontal cohomology first**),
   - ${}^{\mathrm{II}}E_1^{q,p} = H^p_h(C^{\bullet,q})$ with $d_1$ induced by $(-1)^p d_v$,
   - ${}^{\mathrm{II}}E_2^{q,p} = H^q_v\bigl(H^p_h(C^{\bullet,\bullet})\bigr) \Longrightarrow H^{p+q}(\operatorname{Tot} C)$.

**The Master Trick of Homological Algebra:** Compare ${}^{\mathrm{I}}E$ against ${}^{\mathrm{II}}E$! Whenever the rows are exact (or exact away from $p = 0$), ${}^{\mathrm{II}}E$ collapses immediately at $E_1$ or $E_2$ and identifies $H^*(\operatorname{Tot} C)$ on the spot, which then constrains every page of ${}^{\mathrm{I}}E$.

---

## 3. Four Worked Examples With Bare Hands

### 3.1 The Snake Lemma and Five Lemma as Two-Row Double-Complex Collapses

Suppose we have a commutative diagram of two short exact rows ($q = 0$ and $q = 1$) across columns $p \in \{0, 1, 2\}$:
- Row $q = 1$: $0 \to B' \xrightarrow{u'} B \xrightarrow{v'} B'' \to 0$ (exact),
- Row $q = 0$: $0 \to A' \xrightarrow{u} A \xrightarrow{v} A'' \to 0$ (exact),
with vertical maps $f' : A' \to B'$, $f : A \to B$, $f'' : A'' \to B''$. Form the $3 \times 2$ double complex $C^{p,q}$ ($p \in \{0, 1, 2\}$, $q \in \{0, 1\}$, zero elsewhere).

1. **Run Row Filtration ${}^{\mathrm{II}}E$ first:** Because $u, u'$ are injective, $\operatorname{im} u = \ker v$, $\operatorname{im} u' = \ker v'$, and $v, v'$ are surjective, horizontal cohomology vanishes in **all three columns** $p = 0, 1, 2$ on both rows! Thus ${}^{\mathrm{II}}E_1 = 0$, proving instantaneously that **$H^n(\operatorname{Tot} C) = 0$ for every $n$**.
2. **Now run Column Filtration ${}^{\mathrm{I}}E$:** Vertical cohomology puts $\ker f', \ker f, \ker f''$ along row $q = 0$ and $\operatorname{coker} f', \operatorname{coker} f, \operatorname{coker} f''$ along row $q = 1$ on ${}^{\mathrm{I}}E_1$. Turn to ${}^{\mathrm{I}}E_2$ (horizontal cohomology of those two rows):
   - Since ${}^{\mathrm{I}}E$ lives in only two rows $q \in \{0, 1\}$, $d_r = 0$ for all $r \ge 3$, so **${}^{\mathrm{I}}E_3 = {}^{\mathrm{I}}E_\infty = 0$** (since $H^*(\operatorname{Tot} C) = 0$).
   - Cells $(0, 0)$, $(1, 0)$, $(1, 1)$, and $(2, 1)$ have no nonzero source or target for $d_2$ (bidegree $(2, -1)$ steps outside $\{0, 1, 2\} \times \{0, 1\}$), so they must **already vanish on ${}^{\mathrm{I}}E_2$**: that proves $\ker f'$ injects into $\ker f$, exactness holds at $\ker f$ and at $\operatorname{coker} f$, and $\operatorname{coker} f$ surjects onto $\operatorname{coker} f''$!
   - Only two corners remain on ${}^{\mathrm{I}}E_2$: ${}^{\mathrm{I}}E_2^{0,1} = \ker(\operatorname{coker} f' \to \operatorname{coker} f)$ (total degree $1$) and ${}^{\mathrm{I}}E_2^{2,0} = \operatorname{coker}(\ker f \to \ker f'')$ (total degree $2$), connected by the single knight's move
     $$d_2 : {}^{\mathrm{I}}E_2^{0,1} \longrightarrow {}^{\mathrm{I}}E_2^{2,0}.$$
     Because ${}^{\mathrm{I}}E_3^{0,1} = \ker(d_2) = 0$ and ${}^{\mathrm{I}}E_3^{2,0} = \operatorname{coker}(d_2) = 0$, **$d_2$ is an isomorphism**! Applying Section 2.1's staircase formula to $[b'] \in {}^{\mathrm{I}}E_2^{0,1}$ ($u'(b') = f(a)$ gives $d_{\operatorname{Tot}}(b', a) = v(a) \in \ker f''$) shows that $(d_2)^{-1} : \operatorname{coker}(\ker f \to \ker f'') \xrightarrow{\sim} \ker(\operatorname{coker} f' \to \operatorname{coker} f)$ is literally the **Snake Lemma connecting homomorphism $\delta$**!
   - **Five Lemma in one breath:** On a $5 \times 2$ exact-row diagram ($p \in \{0, 1, 2, 3, 4\}$) where $f_0$ is surjective, $f_1, f_3$ are isomorphisms, and $f_4$ is injective, columns $p = 1$ and $p = 3$ are completely $0$ on ${}^{\mathrm{I}}E_1$, while ${}^{\mathrm{I}}E_1^{0,1} = \operatorname{coker} f_0 = 0$ and ${}^{\mathrm{I}}E_1^{4,0} = \ker f_4 = 0$. Hence **neither $d_1$ (stride $1$) nor $d_2$ (stride $2$) has any nonzero source or target touching column $p = 2$** ($(0, 1) \to (2, 0)$ starts at $0$, and $(2, 1) \to (4, 0)$ lands at $0$!), forcing $\ker f_2 = {}^{\mathrm{I}}E_\infty^{2,0} = 0$ and $\operatorname{coker} f_2 = {}^{\mathrm{I}}E_\infty^{2,1} = 0$ immediately!

### 3.2 Grothendieck Composite-Functor, Leray, and Cech-to-Derived Spectral Sequences

Let $F : \mathcal{A} \to \mathcal{B}$ and $G : \mathcal{B} \to \mathcal{C}$ be left-exact functors between abelian categories with enough injectives, and assume $F$ carries injectives of $\mathcal{A}$ to $G$-acyclic objects ($R^p G(F(I)) = 0$ for all $p > 0$). Resolve $X \in \mathcal{A}$ by injectives $0 \to X \to I^\bullet$, take a Cartan-Eilenberg injective resolution $F(I^\bullet) \to J^{\bullet,\bullet}$ in $\mathcal{B}$ (where $q$ indexes the complex $F(I^q)$ and $p$ indexes its simultaneous injective resolution $J^{p,q}$), and apply $G$ to form $C^{p,q} = G(J^{p,q})$:
- **Row filtration ${}^{\mathrm{II}}E$ (horizontal $p$-cohomology first):** For each fixed $q$, $0 \to F(I^q) \to J^{\bullet,q}$ is an injective resolution of the $G$-acyclic object $F(I^q)$, so ${}^{\mathrm{II}}E_1^{q,p} = R^p G(F(I^q)) = 0$ for all $p > 0$ and $G(F(I^q))$ at $p = 0$. Thus ${}^{\mathrm{II}}E_2$ collapses to $p = 0$ and identifies $H^n(\operatorname{Tot} C) \cong H^n(G(F(I^\bullet))) = R^n(G \circ F)(X)$.
- **Column filtration ${}^{\mathrm{I}}E$ (vertical $q$-cohomology first):** By the defining property of a Cartan-Eilenberg resolution, taking vertical $q$-cohomology of $J^{p,\bullet}$ before $G$ produces split-exact columns whose cohomology objects $H^q_v(J^{\bullet,\bullet})$ form an injective resolution of $H^q(F(I^\bullet)) = R^q F(X)$. Because $J^{p,\bullet}$ splits vertically into injectives, $G$ commutes with vertical cohomology (${}^{\mathrm{I}}E_1^{p,q} = G(H^q_v(J^{p,\bullet}))$), and horizontal cohomology on ${}^{\mathrm{I}}E_2$ computes $(R^p G)(R^q F)(X)$, yielding **Grothendieck's composite-functor spectral sequence** (1957):
  $$E_2^{p,q} = (R^p G)(R^q F)(X) \Longrightarrow R^{p+q}(G \circ F)(X).$$
  Every first-quadrant $E_2$ spectral sequence carries the universal **5-term exact sequence of low degrees**:
  $$0 \longrightarrow E_2^{1,0} \longrightarrow H^1 \longrightarrow E_2^{0,1} \xrightarrow{\,d_2\,} E_2^{2,0} \longrightarrow H^2.$$

Two everyday specializations:
1. **Leray spectral sequence ($F = f_*$, $G = \Gamma(Y, -)$ for $f : X \to Y$):**
   $$E_2^{p,q} = H^p(Y,\, R^q f_* \mathcal{F}) \Longrightarrow H^{p+q}(X, \mathcal{F}).$$
2. **Cech-to-derived cohomology (from the double complex $\check{C}^p(\mathcal{U}, \mathcal{I}^q)$ for an open cover $\mathcal{U}$ and injective resolution $\mathcal{F} \to \mathcal{I}^\bullet$):**
   $$E_2^{p,q} = \check{H}^p\bigl(\mathcal{U},\, \underline{\mathcal{H}}^q(\mathcal{F})\bigr) \Longrightarrow H^{p+q}(X, \mathcal{F}),$$
   where $\underline{\mathcal{H}}^q(\mathcal{F})$ is the presheaf $V \mapsto H^q(V, \mathcal{F})$. Whenever every finite intersection $U_{i_0 \dots i_p}$ has vanishing higher cohomology $H^q(U_{i_0 \dots i_p}, \mathcal{F}) = 0$ for $q > 0$ (for example, an affine cover for a quasi-coherent sheaf on a separated scheme by Serre's criterion), $E_2^{p,q} = 0$ for all $q > 0$, collapsing at $E_2$ to $\check{H}^p(\mathcal{U}, \mathcal{F}) \cong H^p(X, \mathcal{F})$!

### 3.3 Hypercohomology of a Sheafified Koszul Complex (Bridging Primer i to Primer ii)

Return to Primer i Section 3.1: let $s \in H^0(X, \mathcal{E})$ be a global section of a rank-$r$ vector bundle on a smooth projective variety $X$ cutting out a pure codimension-$r$ complete intersection $Z = Z(s)$, and twist the sheafified Koszul complex (indexed cohomologically in degrees $-r \le p \le 0$) by a line bundle $\mathcal{L}$:
$$\mathcal{K}^\bullet(\mathcal{L}) : \quad 0 \to \bigwedge^r \mathcal{E}^\vee \otimes \mathcal{L} \to \dots \to \bigwedge^2 \mathcal{E}^\vee \otimes \mathcal{L} \to \mathcal{E}^\vee \otimes \mathcal{L} \xrightarrow{\,s^\vee\,} \mathcal{L} \to 0.$$
Replacing $\mathcal{K}^\bullet(\mathcal{L})$ by a Cech or injective double complex $C^{p,q}$ ($-r \le p \le 0$, $q \ge 0$) gives two opposing spectral sequences for its **hypercohomology** $\mathbb{H}^{p+q}(X, \mathcal{K}^\bullet(\mathcal{L}))$:

- **Row filtration ${}^{\mathrm{II}}E$:** Because $\mathcal{K}^\bullet(\mathcal{L})$ is exact except at $p = 0$ where its $0$-th cohomology sheaf is $\mathcal{O}_Z \otimes \mathcal{L}$, ${}^{\mathrm{II}}E_2$ collapses to a single column $p = 0$, proving $\mathbb{H}^n(X, \mathcal{K}^\bullet(\mathcal{L})) \cong H^n(Z, \mathcal{L}|_Z)$ for all $n$!
- **Column filtration ${}^{\mathrm{I}}E$:** Taking sheaf cohomology vertically first gives
  $${}^{\mathrm{I}}E_1^{p,q} = H^q\bigl(X,\, \bigwedge^{-p} \mathcal{E}^\vee \otimes \mathcal{L}\bigr) \Longrightarrow H^{p+q}(Z, \mathcal{L}|_Z) \qquad (-r \le p \le 0,\, q \ge 0).$$
  Now read off the **exact higher-codimension lifting obstructions**: a section $\sigma \in H^0(X, \mathcal{L}) = E_1^{0,0}$ that vanishes on $Z$ ($\sigma|_Z = 0$ in $H^0(Z, \mathcal{L}|_Z)$) must die by $E_\infty^{0,0}$. How can a class in $E_1^{0,0}$ die? Only by being hit by an incoming differential $d_k : E_k^{-k, k-1} \to E_k^{0,0}$ for some $1 \le k \le r$! If **all** intermediate antidiagonal cells
  $$E_1^{-k,\, k-1} = H^{k-1}\bigl(X,\, \bigwedge^k \mathcal{E}^\vee \otimes \mathcal{L}\bigr) = 0 \quad \text{for } 2 \le k \le r,$$
  then $d_2, \dots, d_r$ into $(0, 0)$ all vanish, forcing $\sigma$ to be hit already by **$d_1 : H^0(X, \mathcal{E}^\vee \otimes \mathcal{L}) \to H^0(X, \mathcal{L})$**, so $\sigma = \sum_{i=1}^r c_i s_i$ lifts globally without poles! On our conference's genus-2 abelian surface ($r = 2$, $\mathcal{E} = \mathcal{O}_A(\Theta)^{\oplus 2}$, $\mathcal{L} = \mathcal{O}_A(b^2\Theta)$), the single obstruction cell is $E_1^{-2, 1} = H^1(A, \mathcal{O}_A((b^2 - 2)\Theta)) = 0$ (Kodaira vanishing!), collapsing the entire second-quadrant spectral sequence to row $q = 0$ at $E_1$ and producing the pole-free $2 \times 2$ Koszul matrix net $C_b$ in one stroke.

### 3.4 The Hodge-to-de Rham Spectral Sequence (Setting Up Primer iii)

On a smooth proper variety $X$ over a field $k$, equip the algebraic de Rham complex $\Omega_{X/k}^\bullet = (0 \to \mathcal{O}_X \xrightarrow{d} \Omega_{X/k}^1 \xrightarrow{d} \dots \xrightarrow{d} \Omega_{X/k}^{\dim X} \to 0)$ with the **naive (Hodge) truncation filtration** $F^p \Omega_{X/k}^\bullet = (0 \to \dots \to 0 \to \Omega_{X/k}^p \to \Omega_{X/k}^{p+1} \to \dots)$, so $\operatorname{gr}^p \Omega_{X/k}^\bullet = \Omega_{X/k}^p[-p]$. Section 2.1's hypercohomology machine produces the **Hodge-to-de Rham (Frolicher) spectral sequence**:
$$E_1^{p,q} = H^q(X, \Omega_{X/k}^p) \Longrightarrow H_{\mathrm{dR}}^{p+q}(X / k) = \mathbb{H}^{p+q}(X, \Omega_{X/k}^\bullet).$$

When $\operatorname{char}(k) = 0$ (proved analytically over $\mathbb{C}$ via Kahler harmonic forms, and purely algebraically by Deligne and Illusie in 1987 by lifting $X$ modulo $p^2$ and splitting $\operatorname{Frob}_* \Omega^\bullet$ in characteristic $p > \dim X$), this spectral sequence **degenerates at $E_1$** ($d_r = 0$ for all $r \ge 1$, so $E_1^{p,q} = E_\infty^{p,q}$). Notice Section 1.2's filtration lesson in full glory: $E_1$-degeneration does **not** canonically split $H_{\mathrm{dR}}^n(X / k)$ into $\bigoplus_{p+q=n} H^q(X, \Omega_{X/k}^p)$! Instead, it endows $H_{\mathrm{dR}}^n(X / k)$ with an intrinsic algebraic **Hodge filtration** $F^p H_{\mathrm{dR}}^n(X / k)$ whose graded pieces are $H^{n-p}(X, \Omega_{X/k}^p)$. Comparing that $k$-rational Hodge filtration against Betti topological cycles over $\mathbb{C}$ (and $p$-adic crystalline/etale structures at finite places) generates the period pairings, Arakelov slopes, and multilinear height tensors that open **Primer iii (Algebraic and Arithmetic Tensor Geometry)**.

---

## 4. Canonical Reference Shelf

Every primary reference below is verified against live bibliographic metadata:

1. **J. Leray (1950):** *"L'anneau spectral et l'anneau filtre d'homologie d'un espace localement compact et d'une application continue"*, *J. Math. Pures Appl.* (9) **29** (1950), 1-139. (Invention of sheaves and spectral sequences.)
2. **W. S. Massey (1952):** *"Exact couples in algebraic topology (Parts I and II)"*, *Ann. of Math.* (2) **56**(2) (1952), 363-396. (The exact-couple engine.)
3. **A. Grothendieck (1957):** *"Sur quelques points d'algebre homologique"*, *Tohoku Math. J.* (2) **9**(2-3) (1957), 119-221, Section 2.4. (Abelian categories, Cartan-Eilenberg resolutions, and the composite-functor spectral sequence.)
4. **P. Deligne (1971) and P. Deligne and L. Illusie (1987):** P. Deligne, *"Theorie de Hodge : II"*, *Publ. Math. Inst. Hautes Etudes Sci.* **40** (1971), 5-57, and P. Deligne and L. Illusie, *"Relevements modulo $p^2$ et decomposition du complexe de de Rham"*, *Invent. Math.* **89**(2) (1987), 247-270. (Mixed Hodge filtrations and algebraic $E_1$-degeneration of Hodge-to-de Rham.)
5. **R. Bott and L. W. Tu (1982):** *Differential Forms in Algebraic Topology*, Graduate Texts in Mathematics, Vol. 82, Springer-Verlag, New York, 1982, Chapter III (*"Spectral Sequences and Applications"*, Section 14). (Fastest geometric intuition via tic-tac-toe Cech-de Rham double complexes.)
6. **C. A. Weibel (1994):** *An Introduction to Homological Algebra*, Cambridge Studies in Advanced Mathematics, Vol. 38, Cambridge University Press, Cambridge, 1994, Chapter 5 (*"Spectral Sequences"*). (Cleanest algebraic reference for bounded/unbounded convergence, exact couples, and double complexes.)
7. **J. McCleary (2001):** *A User's Guide to Spectral Sequences*, 2nd ed., Cambridge Studies in Advanced Mathematics, Vol. 58, Cambridge University Press, Cambridge, 2001. (Comprehensive handbook across topology, algebra, and geometry.)
8. **R. Vakil (2017 / 2025):** *The Rising Sea: Foundations of Algebraic Geometry*, Section 1.7 (*"Spectral sequences"*). (Hands-on double-complex diagrams for Snake Lemma, Five Lemma, and sheaf cohomology.)
