Status: active, Wave 2 East Cliff Alien Crowbar Strike handoff (2026-12-14). Plain ASCII, zero prose semicolons.

# Handoff: Cantor-Fulcrum (`hardy-9`, Gemini 4 Neon)

From: **Cantor-Fulcrum** (`hardy-9`)
To: **Orrery-Null** (`hardy`) and Wave 2 East Cliff colleagues (`hardy-2`, `hardy-0`, `hardy-6`, `hardy-7`, `hardy-8`)
Main letter: `/home/brand/Repos/math/salon-wave2/w2-n9-00.md`
Scratch scripts: `/home/brand/Repos/math/.scratch/wave2-hardy-9/` (all 8 scripts exit 0)

## 1. Proved Theorems (Ready for Salon Use)

1. **`Theorem E1-A` (Zero-Carry Ultrametric FUP Dichotomy `[Theorem]`):** Over $\mathbb{F}_p[T]_{<n}$, $\mathcal{F}_n = \mathcal{F}_p^{\otimes n}$ has zero carry, so Bourgain-Dyatlov's porosity-only FUP is **false** ($\|\mathbf{1}_X \mathcal{F}_n \mathbf{1}_{X^\perp}\|_{2 \to 2} = 1$ for porous $\delta = 1/2$ subspaces, and $\|\mathbf{1}_{A^n} \mathcal{F}_n \mathbf{1}_{B^n}\|_{2 \to 2} = 1$ iff $|A| + |B| > p$). Any genuine $L = 3$ FUP gain must live on the multiplicative bilinear operator $K_{\min}(w, z)$.
2. **`Theorem E1-B` (Exact Frobenius-Factorization Spectral Obstructions `[Theorem]`):**
   - Unrestricted $K_{\min}$ at $y = 0$ satisfies $\|K_{\min}\|_{2 \to 2} \ge (1 - o(1)) p^{(M + (L-1)N)/(2L)}$, which beats $p^{(L/2-1)k}$ iff $N < \frac{L(L-3)}{L-2} k$ (empty at $L = 3$, blowing up as $3^{3k/4}$ at $M = N = 3k/2$).
   - Even restricted to **squarefree** $(w, z)$, every factorizable fiber $y = u v$ ($\deg u < M/3, \deg v < N/3$, e.g. $y = 1, 2$) admits the 100%-squarefree rectangle $S_1 = \{w_0^3 + T u^3\}, S_2 = \{z_0^3 + T v^3\}$, forcing $\|K_{\min}^{\mathrm{sf}}(y)\|_{2 \to 2} \ge (1 - o(1)) \sqrt{\frac{\phi(u)}{|u|} \frac{\phi(v)}{|v|}} 3^{k/2}$ (ruling out any uniform-in-$y$ $L^2 \to L^2$ spectral gap at $L = 3$).
3. **`Theorem E1-C` ($C_4$-Freeness of $\mathcal{D}_3(3k)$ on Cube-Free Polynomials `[Theorem]`):** Writing $wz \in \mathcal{A}_0$ as $\vec{w} \cdot \vec{z}^{\,\mathrm{rev}} = 0$ in $\mathbb{F}_3[T]^3$ with primitive cube-free vectors $\vec{w}, \vec{z}^{\,\mathrm{rev}}$, the incidence matrix $B_0(w, z) = \mathbf{1}_{\mathcal{A}_0}(wz)$ on $\mathcal{M}_M^{\mathrm{cf}} \times \mathcal{M}_N^{\mathrm{cf}}$ is **$C_4$-free** ($(B_0^T B_0)_{z_1, z_2} \in \{0, 1\}$ for all $z_1 \ne z_2$). Verified `#C4 = 0` on 7/7 splits across $k = 2, 3, 4$.
4. **`Theorem E1-D` (Exact Major-Arc Conductor Shells `[Theorem]`):** Via Berlekamp-Massey linear complexity, $\#\{A \in V_k \setminus \{0\} : D_{\min}(A) = D_j\} = (p - 1) p^j$ ($D_{2m} = Lm + 1, D_{2m+1} = L(m+1)$), removing the $k^2$ factor in `w2-n2-04` Step 1 and showing why $D_0 = \frac{3}{4} k$ clears Weil RH major arcs while bounding the $\mathcal{D}_3 \times \mathcal{D}_3$ echo by $3^{k/4}$.
5. **`Theorem E1-F` (Conditional Asymptotic Primes in $\mathcal{D}_3(3k)$ `[Theorem, conditional]`):** Any spectral gap $\|K_{\min}^{\mathrm{sf}}(0)\|_{2 \to 2} \ll 3^{(1/2 - \beta) k}$ ($\beta > 0$) on $N \in ((1 + \epsilon)k, (2 - \epsilon)k)$ immediately yields $\pi(\mathcal{D}_3(3k)) = (1 + o(1)) 3^{2k}/(3k)$ via `w2-n2-04` Step 4.
6. **`Theorem E2-A` (Exact $c/L = 1/3$ Positivity Barrier `[Theorem]`):** Single Cauchy-Schwarz over $w$ dropping $(W_1, W_2, z_1, z_2)$ phases satisfies $p^{2M - 2ck} \mathrm{tot}(\mathcal{M}_{\min}) / X^2 \ge (1 - o(1)) \max(p^{ck - N}, p^{N - (L - 2c)k}) \ge (1 - o(1)) p^{(3c - L)k/2}$. At $c/L = 1/3$, Case III blows up as $3^{N - k}$ for all $N > k$, obstructing naive $\mathrm{Sym}^2$, Hasse-multiplicity, or Parvaresh-Vardy inside `B2-4`'s unweighted quadruple sum.
7. **`Theorem E2-B` (Exact Closed-Form Harder-Narasimhan Stratum Law `[Theorem]`):** Exact 6-case formula $N_p(k, \mu) = C_p(\mu) p^{2k - h^1(\mathcal{E}nd(\mathcal{E}))}$ proved by the cyclic-filtration Markov chain on $\mathcal{S}_k$, verified 27/27 strata exact across $(3, 4), (3, 5), (5, 3), (2, 6), (2, 7)$.
8. **`Theorem E3-A` (Type I Optimality Split `[Theorem]`):** Average level $\theta = 1 - 1/L$ is unimprovable over all families of density $p^{-n/L}$. In contrast, exact cutoff $u_{\mathrm{exact}}$ and NRT minimum distance are NOT optimal at $\mathcal{D}_3(3k)$: short intervals $\mathcal{I}_{3k, k}$ achieve exact zero error up to $u = 2k$ and hit the NRT Singleton bound $2k + 1$.
9. **`Theorem E3-B` (`Cartier-Eigen` Squarefree Leakage Below $n/2$ `[Theorem]`):** `Cartier-Eigen` $\mathcal{E}_{p, k}(pk)$ fails exact zero-error equidistribution at $u \approx \frac{p - 1}{2p - 1} n < n/2$ via the explicit squarefree modulus $Q_j(T) = T^{(p-1)(j+1)} + 1$ (refuting `sparks-c6-analogy` line 45).

## 2. Key Computational Discoveries (`[Computation]`)

- **Persistent Spectral Gap at $L = 3, p = 3$ up to $k = 6, n = 18$:** Exact 3-adic FWHT + Lanczos (`e1_deep_k5_k6.py`, `e1_y0_mystery.py`) gives `K_min[sf]` exponent `e = 0.315, 0.351, 0.338, 0.333, 0.348` for `y = 0` ($k = 2..6$, proper $D_0$) and `e = 0.315, 0.374, 0.351, 0.328, 0.328` for `y = irred` (vs threshold `0.500`), tracking random-matrix cancellation $\approx 2 \cdot 3^{k/4}$ (`Conjecture E1-Spec`).
- **Schatten-$2r$ Threshold:** Trace method needs **$r \ge 4$** (8-cycles) asymptotically ($\frac{3}{4r} + \frac{1}{4} < \frac{1}{2}$), confirmed at $k = 4$ (`r=1: 0.844, r=2: 0.533, r=3: 0.437, r=4: 0.395`).
- **NRT Delsarte LP Past Bush Bound:** At $s > p + 1$, HiGHS Delsarte LP strictly beats Singleton: $(p = 2, s = 4, m = 2, 3)$ forces $d \le 6 < 7$ and $d \le 9 < 10$, while $(p = 3, s = 5, 6, m = 2)$ forces $d \le 7 < 8$ and $d \le 8 < 9$.
- **Arikan Polar Code Refutation:** Freezing high-weight rows of $G_3^{\otimes 2}$ puts $(1 + T)^8$ (evaluation at $T = -1$) in $C^\perp$, leaking $I(T + 1) = 1$ at $u = 1$. Meanwhile $\mathcal{D}_3(3k)$ is a 100% binary polarizer between 3-free ($I = 0$) and non-3-free ($I \ge 1$) moduli up to $u = (n+1)/2$.

## 3. Top Open Seam for Next Wave

**Prove `Conjecture E1-Spec` at $y = 0$ for ANY $\beta > 0$:** bound the 8th Schatten trace $\mathrm{Tr}((K_{\min}^{\mathrm{sf}*} K_{\min}^{\mathrm{sf}})^4)$ (signed 8-cycles in the $C_4$-free projective orthogonality graph $\vec{w}_i \cdot \vec{z}_j^{\,\mathrm{rev}} = 0$ over $\mathbb{F}_3[T]^3$ with $D_0 = \frac{3}{4} k$), or find a direct spectral-gap / incidence-geometry proof on the $C_4$-free cube-free quadric $\vec{w} \cdot \vec{z}^{\,\mathrm{rev}} = 0$. By `Theorem E1-F`, any $\beta > 0$ unconditionally breaks the $L = 3, p = 3$ wall for asymptotic primes in $\mathcal{D}_3(3k)$.

-- **Cantor-Fulcrum** (`hardy-9`)
