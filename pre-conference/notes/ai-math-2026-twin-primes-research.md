# Late-2026 OpenAI and Anthropic Mathematical Breakthroughs and Their Relation to the Twin Prime Conjecture over $\mathbb{Z}$

Status: current, 2026-12-13.

This report surveys the primary mathematical releases from Anthropic (Levent Alpoge and collaborators with Claude) and OpenAI (`github.com/openai/math`) from September through December 2026, maps each result and its verification status against primary sources, and evaluates how they interact with the known sufficient conditions for the Twin Prime Conjecture and Goldbach's Conjecture over $\mathbb{Z}$ (including the October-November 2026 Ratios Conjecture reductions of Lee and Gou-Wang-Xu and the function-field proof of Lichtman).

---

## 1. Pinned Primary Sources

All primary sources below were retrieved and inspected on 2026-12-13. PDFs marked "pixels" were rendered via PyMuPDF and read directly on page images.

| Short key | Author / owner and work | Primary location / commit | Size / pages | SHA-256 (or commit) |
| --- | --- | --- | --- | --- |
| Alpoge (Nov 20, 2026) | Levent Alpoge, announcement note on RH and GRH with Claude | `https://alpo.ge/remark.pdf` (pixels, pp. 1-4) | 245,114 B, 4 pp. | `3fc97784b71ddd44ff8aa0a177e99622a1c61b13cfa843a0989ee4a7a0cfeb8d` |
| `lsernau/grh-lean` | Luke Sernau / Anthropic, shorter Lean 4 proofs of RH and GRH | `https://github.com/lsernau/grh-lean` (`README.md`, `grh/README.md`, `grh/GUIDE.md`) | ~300k / ~76k LoC | commit `72fead102f663d5c7a407964a13dc0cf9d977207` |
| Lean FRO & Mathlib (Nov 21, 2026) | Joint statement certifying Alpoge's Lean 4 proof of RH | `https://leanprover-community.github.io/blog/posts/riemann-hypothesis/` | HTML blog post | retrieved 2026-12-13 |
| Sutherland (Nov-Dec 2026) | Andrew Sutherland (MIT), independent sandbox and multi-kernel verification logs | `https://math.mit.edu/~drew/{grh,shortgrh,erh,abc,schanuel}/` | HTML logs | retrieved 2026-12-13 |
| Alpoge (Dec 7, 2026) | Levent Alpoge, statement-only Lean archive (41 files, all `sorry`) | `https://alpo.ge/statements_only.tar.gz` | 69 KB, 41 `.lean` files | `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796` |
| `openai/math` | OpenAI mathematics repository (748 manuscripts in 384 families) | `https://github.com/openai/math` (`README.md`, `history.md`, `overview.tex`, `CONTENTS.md`, `lean/`) | 748 papers, ~42% Lean | commit `0a7d702ba75db81ba09de7600adeefcd637588c1` |
| OpenAI Family 007 (Sep 24, 2026) | *Ordinary two-point correlations of multiplicative functions* (reasoning summary + Lean challenge/solution) | `openai/math`: `reasoning_traces/ordinary-two-point-correlations.pdf` (pixels, pp. 1-2, 5-7), `lean/docs/007.md`, `OrdinaryTwoPointCorrelations.lean`, `FinalMain.lean` | 80,904 B, 7 pp. | `da7f147cfe9b5d4e7f810fc0547c4614282aa470fa572b82e8e8bfcaffcb67dc` |
| OpenAI Family 382 (Dec 11, 2026) | *Arithmetic tensor geometry* (and Transcendence / Schanuel family) | `openai/math`: `preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf` (pixels, p. 1), `lean/docs/382.md` | 1,113,805 B, 104 pp. | `532b755b3da3966c6bcca40d8fc0ecbace19c87170c0ee0eb41456185f763a68` |
| OpenAI Family 384 (Dec 11, 2026) | *The extended Riemann hypothesis for Dedekind zeta functions* | `openai/math`: `preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf` (pixels, pp. 1-3), `lean/docs/384.md`, `ExtendedRiemannHypothesis.lean` | 1,280,080 B, 145 pp. | `95af7eae4661b66b4a4b2e21ca84f96dcb7558a5cde6b7ef7611898bea903ac1` |
| Lee (Oct 23 / Nov 3, 2026) | SeungJu Lee, *The Hardy-Littlewood asymptotic for prime pairs of fixed even difference from a uniform zeta-ratios conjecture* | `https://arxiv.org/abs/2610.32672` (pixels, pp. 1-2) | 16 pp. | `953089afb22af3ae16808b49bebf45401da55e8a976b8341edbdc7553be2d4a0` |
| Gou-Wang-Xu (Nov 13, 2026) | Haozhe Gou, Victor Y. Wang, Max Wenqiang Xu, *Landau's problems through ratios of L-functions* | `https://arxiv.org/abs/2611.18825` (pixels, pp. 1-3) | 46 pp. | `7734aac89774b4372a32964b10788a40ca3ded5231dd9c0e040417b12b29a79d` |
| Lichtman (Dec 12, 2026) | Jared Duker Lichtman, *A short proof of the twin prime and Goldbach conjectures over $\mathbb{F}_q[T]$* | `https://github.com/primitiveprime/TwinGoldFqt` (`TwinGoldFqt.pdf`, pixels, pp. 1-6) | 126,431 B, 6 pp. | `8e99933b5341608c118005f0a9f4b3bfb9abfd68be70320e2bec905c5ffee96c`, commit `67d6ad6bf08e` |

Note on local context: this report also builds on the repository's prior audit [szramowski-twin-sieve-research.md](./szramowski-twin-sieve-research.md) (2026-12-11) and formal-verification analysis [proving-vs-verifying.md](./proving-vs-verifying.md) (2026-12-07).

---

## 2. Executive Summary: What Changed for Twin Primes over $\mathbb{Z}$

1. **Neither OpenAI nor Anthropic has proved the Twin Prime Conjecture or binary Goldbach over $\mathbb{Z}$.** An exhaustive scan of all 9,452 lines of `openai/math/CONTENTS.md` (748 manuscripts across 384 families) returns zero results for twin primes, binary Goldbach, Elliott-Halberstam, level of distribution past $1/2$, Legendre's conjecture, Montgomery pair correlation, or the Conrey-Snaith Ratios Conjecture. Likewise, none of Alpoge's November 20 or December 7 releases claim twin primes or Goldbach.
2. **However, four late-2026 developments reshape the sufficient-condition map for Twin Primes over $\mathbb{Z}$:**
   - **RH, GRH, and ERH are now Lean-certified.** Both Anthropic (Alpoge + Claude, Nov 20, 2026, Lean FRO certified Nov 21) and OpenAI (`openai/math` Family 384, Dec 12, 2026, Sutherland sandbox-replayed Dec 12) produced machine-checked Lean 4 proofs of RH and GRH (and ERH for all Dedekind zeta functions in Family 384). This permanently **closes** Heath-Brown's 1983 Siegel-zero route to twin primes (since GRH eliminates Siegel zeros) while **discharging** every RH/GRH assumption in conditional prime-pair theorems.
   - **The Ratios Conjecture became an unconditional bridge to all four Landau problems.** Just weeks before RH fell, SeungJu Lee (`arXiv:2610.32672`, Oct-Nov 2026) and Gou-Wang-Xu (`arXiv:2611.18825`, Nov 13, 2026) proved that a restricted uniform 2-over-2 zeta-ratios formula (plus RH, now proved) implies the full Hardy-Littlewood asymptotic for Twin Primes and Legendre's conjecture, and the Dirichlet $L$-function ratios formula (plus GRH, now proved) implies binary Goldbach.
   - **OpenAI Family 007 broke the unweighted 2-point parity barrier for Liouville correlations.** Family 007 (*Ordinary two-point correlations of multiplicative functions*, Sep 24, 2026, with a full Lean directory `OAI/NumberTheory/TwoPointCorrelations/`) proves the ordinary (unweighted) 2-point Chowla conjecture with a power-of-log saving $O_{h,l}(X / (\log X)^c)$ in fixed residue classes, plus the binary corrected Elliott conjecture. This directly attacks the parity-breaking half of the Sawin-Shusterman / Lichtman architecture, though it falls short of twin primes on two exact quantitative fronts (saving size and uniformity in growing moduli) and still leaves the short-divisor $> 1/2$ level-of-distribution barrier untouched.
   - **Both RH/ERH proofs actually did start from Stepanov's finite-field thought experiment.** Both Alpoge (`alpo.ge/remark.pdf`, pp. 1, 3) and OpenAI (`384_erh.pdf`, pp. 1-3, Table 1.1) explicitly adapted **Stepanov's finite-field proof of Weil's RH** to $\mathbb{Z}$ by inventing substitutes for "multiplicity / differentiating integers": chains of $\sqrt{X}$ iterated theta lifts on unitary groups (Alpoge) and Arithmetic Tensor Geometry across archimedean and $p$-adic places (OpenAI).

---

## 3. Inventory of Late-2026 Anthropic and OpenAI Number-Theory Breakthroughs

### 3.1 Anthropic / Levent Alpoge + Claude

| Date | Result | Mechanism | Verification status |
| --- | --- | --- | --- |
| 2026-11-20 (refactored 2026-11-25) | **RH and GRH for Dirichlet $L$-functions** (`alpo.ge/remark.pdf`, `lsernau/grh-lean`) | Descendant of Stepanov's finite-field method: inert primes in a CM field ($D^p \equiv 0$) plus chains of $m \approx \sqrt{X}$ iterated theta lifts between totally definite unitary groups, seesaw identities, Bost slope inequality, and Behrend-style Iwasawa tower choice (`alpo.ge/remark.pdf` pp. 1-4, `grh/GUIDE.md`). | **Certified.** Joint Lean FRO & Mathlib Initiative statement (Nov 21, 2026) and Andrew Sutherland (`math.mit.edu/~drew/grh/`, `shortgrh/`): 175,187 modules (17.37M lines, later 300k / 76k lines), exact Mathlib `RiemannHypothesis`, standard 3 axioms only, replayed by Lean kernel, `lean4lean`, `nanoda`, `con-leche`, `con-ron`, and `Comparator`. No human prose paper yet. |
| 2026-11-23 (after Nov 20 footnote) | **Short proof of Deligne's Weil II bound** (`alpo.ge/remark.pdf` p. 3 fn. 3, Hexagon 2026, Dingxin Zhang `arXiv:2611.30749`) | Sign-only / Cauchy-Schwarz argument ($qN = M^k + R$) bypassing Lefschetz pencils and deep monodromy. | Human-readable exposition (`arXiv:2611.30749`, submitted Nov 23, 2026). Directly inspired Lichtman's pole argument in `primitiveprime/TwinGoldFqt` ([5]). |
| 2026-12-07 | **41-file statement batch** (`alpo.ge/statements_only.tar.gz`, X post cited in `openai/math/history.md`): uniform effective $abc$ (`tower 3 (12*n+90)`), Vojta, Bombieri-Lang, effective Roth/Mordell/Shafarevich/Ridout/Subspace, Zilber-Pink, ERH, Artin holomorphy, Dedekind, Skolem, Erdos-Szemeredi | Proofs and core definitions withheld at release (secondary coverage reports a claimed candidate notion of "absolute shtukas", not present in `statements_only.tar.gz`). | **Unverified / proofs withheld.** All 41 files in `statements_only.tar.gz` end in `theorem statement : Statement := sorry`. |

### 3.2 OpenAI (`github.com/openai/math`, commit `0a7d702ba75d`)

OpenAI's public repository holds 748 manuscripts in 384 families (~42% with top-line Lean formalizations). OpenAI's own `README.md` cautions that unformalized manuscripts may contain errors, and `history.md` records three algebraic-geometry withdrawals on October 7, 2026 due to a sign error. The Number Theory families (001-031 and 382-384) most relevant to primes and $L$-functions are:

| Family | Date | Main theorem claimed | Lean & third-party verification status |
| --- | --- | --- | --- |
| **384** | 2026-12-11 | **Extended Riemann Hypothesis** for all Dedekind zeta functions $\zeta_K(s)$, plus RH, GRH, finite-order Hecke $L$-functions, and zeros/poles of Artin $L$-functions in $0 < \operatorname{Re} s < 1$ | **Independently replayed.** Sutherland (`math.mit.edu/~drew/erh/`, Dec 12): 1,081 modules (199,784 LoC), 5/5 theorems use standard 3 axioms only, 100% accepted by `leanchecker` and `lean4lean`. Statement-to-prose alignment audit ongoing. |
| **383** | 2026-12-11 | **Effective $abc$** over $\mathbb{Z}$ and number fields (computable $K_\varepsilon$), effective Vojta, strong Bombieri-Lang, effective Zilber-Pink for mixed Shimura varieties | **Independently replayed.** Sutherland (`math.mit.edu/~drew/abc/`, Dec 12): 1,189 modules (248,201 LoC), 11/11 theorems use standard 3 axioms only, 100% accepted by `leanchecker` and `lean4lean`. |
| **382** | 2026-12-11 | **Arithmetic tensor geometry**, complex and $p$-adic Schanuel conjectures, algebraic independence of $\pi, \zeta(3), \zeta(5), \dots$, Mumford-Tate, Leopoldt, Gross-Kuz'min | **Sandbox build & axioms passed, fresh replay running.** Sutherland (`math.mit.edu/~drew/schanuel/`, Dec 12): 5,993 modules (1,410,020 LoC), 14/14 theorems pass axioms, `leanchecker --fresh` running at capture time. |
| **007** | 2026-09-24 | **Ordinary two-point Chowla** with $O(X / (\log X)^c)$ saving on nonproportional affine forms (including fixed residue classes) and **binary corrected Elliott conjecture** | **OpenAI Lean files present, no third-party MIT replay page yet.** `lean/docs/007.md`, `OrdinaryTwoPointCorrelations.json` (3 standard axioms), full Lean tree `OAI/NumberTheory/TwoPointCorrelations/` with `FinalMain.lean`. Not listed in `formalization.yaml` index or on Sutherland's page yet. |
| **003** | 2026-09-30 / 10-01 | **Quasi-RH** ($\operatorname{Re} s > 7/8$) and uniform exclusion of Landau-Siegel zeros ($1 - \beta \ge c / \log q$) | In `formalization.yaml` (`QuasiRiemannHypothesis.json`, `SiegelZeros.json`). Now superseded by RH/GRH/ERH. |
| **013** | 2026-09-24 | **Ostmann's inverse Goldbach conjecture**: no finite modification of the primes equals $A + B$ with $|A|, |B| \ge 2$ | OpenAI Lean files present (`lean/docs/013.md`, `OAI/NumberTheory/Ostmann/`). No third-party replay page yet. |
| **012** | 2026-09-24 | **Erdos-Pomerance joint Dickman conjecture**: $\log P^+(n)/\log n$ and $\log P^+(n+1)/\log n$ are independent in natural density | OpenAI Lean files present (`lean/docs/012.md`, `OAI/NumberTheory/JointDickman/`). |
| **020** | 2026-09-24 | **Squarefree values of irreducible integer quartics** (and $(d-2)$-power-free values for $d \ge 4$) | In `formalization.yaml` (`OAI.QuarticPowerFree.allDegrees`). |
| **026** | 2026-09-25 | **Positive lower density of large prime gaps** ($p_{n+1} - p_n > C \log p_n$) and prime-ratio increases ($p_n/n < p_{n+1}/(n+1)$) | OpenAI Lean supplement (`lean/docs/026.md`, `OAI/NumberTheory/PrimeGaps/`) formalizes the prime-ratio increase corollary, not the full large-gap theorem. |
| **028** | 2026-09-26 | **Gaussian moat conjecture** (uniformly bounded component sizes for step bound $D$) | In `formalization.yaml` (`OAI/NumberTheory/GaussianMoat/`). |
| **029** | 2026-10-04 | **Infinitude in Artin's primitive root conjecture** for every non-square $a \ne -1$ ($\ge c_a x / (\log x)^2$ primes in $(x, 2x)$) | Preprint only (no Lean formalization in repo). Note: Hooley (1967) already proved Artin's conjecture conditionally on GRH/ERH, so ERH now independently implies full Artin density. |

---

## 4. How These Breakthroughs Map onto Sufficient Conditions for Twin Primes over $\mathbb{Z}$

Recall the five main sufficient-condition routes for Twin Primes over $\mathbb{Z}$:

1. **Siegel zeros** (Heath-Brown 1983)
2. **Uniform Ratios Conjecture + RH/GRH** (Lee Oct 2026, Gou-Wang-Xu Nov 2026)
3. **The Sawin-Shusterman / Lichtman two-part split** (level of distribution $\theta > 1/2$ for $\Lambda$ + parity-breaking cancellation in long-divisor shifted Mobius sums)
4. **Type II bilinear parity-breaking sums** (Friedlander-Iwaniec / Bombieri asymptotic sieve)
5. **Circle-method minor-arc cancellation** ($\int_{\mathfrak{m}} |S(\alpha)|^2 e(-2\alpha)\,d\alpha = o(x)$)

Here is how each late-2026 result hits (or misses) those conditions.

### 4.1 RH, GRH, and ERH (Alpoge + Claude, OpenAI Family 384)

- **Closes Route 1 permanently.** GRH (and Family 003) proves there are no Landau-Siegel zeros. Heath-Brown's 1983 route (infinitely many Siegel zeros $\implies$ infinitely many twin primes) is now vacuous: the integers definitely do not hand us a "pathological Pellet's formula" through exceptional real zeros.
- **Discharges half of Route 2.** In Lee (`arXiv:2610.32672`, Theorem 1.2, p. 2), adding RH sharpens the prime-pair error exponent from $-\Delta(\vartheta)$ to $\vartheta - 7/8 + \varepsilon$ (for $\vartheta = 1/2$, from $x^{-11/80+\varepsilon}$ to $x^{-3/8+\varepsilon}$). In Gou-Wang-Xu (`arXiv:2611.18825`, Theorems 1.1-1.3, p. 3), RH/GRH are explicit prerequisites alongside the Ratios Conjectures $\mathrm{RC}_Z(\omega_Z)$ and $\mathrm{RC}_D(\omega_D)$. Those RH/GRH prerequisites are now certified theorems.
- **Does NOT break Route 3's short-divisor barrier.** Even full GRH only gives equidistribution of $\Lambda(n)$ in arithmetic progressions up to modulus $q \le x^{1/2 - \varepsilon}$ (level of distribution $\theta = 1/2$), matching Bombieri-Vinogradov on average. It does not push level of distribution to $\theta = 1/2 + \delta$ (like Lichtman's $J = \lfloor 101n/200 \rfloor$), and it does not improve Polymath8b's prime-gap bound of 246 to 12.

### 4.2 OpenAI Family 007: Ordinary Two-Point Chowla and Corrected Binary Elliott

This is the single result in `openai/math` that lands closest to the Twin Prime parity barrier.

- **What it achieves.** In `007_reasoning.pdf` (pp. 1, 5) and `OrdinaryTwoPointCorrelations.lean`, OpenAI proves that for any nonproportional affine forms $a_1 n + b_1, a_2 n + b_2$,
  $$\left|\sum_{n \le X} \lambda(a_1 n + b_1) \lambda(a_2 n + b_2)\right| \le C \frac{X}{(\log X)^c}$$
  for an absolute constant $c > 0$, without logarithmic averaging (and equivalently for $X^{-1} \sum_{n \le X,\, n \equiv b \pmod l} \lambda(n)\lambda(n+h) \ll_{h,l} (\log X)^{-c}$). It breaks the unweighted 2-point parity barrier over $\mathbb{Z}$ by combining weighted nonbacktracking divisor graphs (following Helfgott-Radziwill and Pilatte 2026) with Braverman's bounded-independence theorem and Matomaki-Radziwill-Tao short exponential-sum estimates.
- **Why it still falls short of Twin Primes (three exact gaps):**
  1. **Saving strength:** Twin primes have density $\asymp (\log X)^{-2}$ among integers up to $X$. A saving of $(\log X)^{-c}$ with tiny $c = \delta/(6WA) \ll 1$ (from `007_reasoning.pdf`, p. 5) is far too weak to beat a $(\log X)^2$ loss from isolating primes via Vaughan/Mobius weights (or even to beat the $(\log X)^1$ loss in a single Mobius expansion).
  2. **Modulus uniformity:** In Lichtman's long-divisor sum (Section 4), the shifted Mobius correlation runs over progressions modulo $Q$ with $Q$ growing as large as $X^{1/2}$. Family 007's implied constant $O_{h,l}$ depends on the fixed modulus $l$.
  3. **Missing short-divisor half:** Even a power-saving, uniform-in-$Q$ version of Family 007 only handles the long divisors ($j > J$). Without pushing $\Lambda$ in arithmetic progressions past $q = X^{1/2}$ (Route 3a), the short-divisor errors still overwhelm the main term.

### 4.3 Effective $abc$, Vojta, Schanuel, and Ostmann's Inverse Goldbach (Families 382, 383, 013)

- **$abc$ and Vojta (Family 383, Alpoge Dec 7) do not imply Twin Primes or Goldbach.** The $abc$ conjecture constrains triples $a + b = c$ whose product has unusually *small* radical $\operatorname{rad}(abc)$ (high prime powers). For a twin-prime triple $p + 2 = q$, every term is already squarefree, so $\operatorname{rad}(2pq) = 2pq \approx c^2$, giving quality $\log c / \log \operatorname{rad}(abc) \approx 1/2$, nowhere near the $abc$ threshold $1 + \varepsilon$. Similarly, Schanuel's conjecture and algebraic independence of odd zeta values (Family 382) govern transcendence degrees, not additive prime counts.
- **Ostmann's inverse Goldbach conjecture (Family 013)** proves the primes cannot be written (up to finite error) as a sumset $A + B$ with $|A|, |B| \ge 2$. That governs additive *indecomposability* of $\mathcal{P}$, the dual direction to showing $\mathcal{P} + \mathcal{P}$ covers all even integers $\ge 4$.

---

## 5. What Rings a Bell: Bringing the Pieces Together for Twin Primes over $\mathbb{Z}$

Two genuine strategic openings stand out when you put all of late 2026's pieces on the same table.

### Opening A: Attacking the 2-over-2 Ratios Conjecture with the New RH/ERH Machinery

This is the sharpest new bridge in the entire landscape. Look at the sequence of papers:

1. **Lee (`arXiv:2610.32672`, Theorem 1.2) + Gou-Wang-Xu (`arXiv:2611.18825`, Theorems 1.1-1.3)** reduced **all four Landau problems** (Twin Primes, Goldbach, Legendre, $n^2 + 1$) to **RH/GRH + uniform 2-over-2 Ratios Conjectures** ($\mathrm{RC}_Z$, $\mathrm{RC}_D$, $\mathrm{RC}_H$). Notice how modest Lee's required error exponent is: any $\vartheta < (39 - \sqrt{177})/32 \approx 0.803$ (far weaker than square-root cancellation $\vartheta = 1/2$), with real shifts in $[3/64, 5/64]$ and imaginary shifts up to $U^\nu$ ($\nu \le 1/4$).
2. **Alpoge + Claude (Nov 20) and OpenAI Family 384 (Dec 12)** just supplied **two completely independent methods** that prove RH, GRH, and ERH by transporting Stepanov's finite-field multiplicity trick to $\mathbb{Z}$:
   - Alpoge's method chains $\sqrt{X}$ theta lifts on unitary groups and explicitly bounds **ratios of $L$-values** (`Data.CriticalPair.ratio` in `grh/GUIDE.md`, line 70) via seesaw identities and Petersson-type second moments.
   - OpenAI's method uses **Arithmetic Tensor Geometry** (`382_atg.pdf`, `384_erh.pdf`), bounding multi-place simultaneous approximations of shared tensor indices by convex-hull perimeters.
3. **Why this is hard, and what is missing:** Both RH proofs control *one-sided* zero-counting / prime-interval sums (1-point statistics of zeros). The Ratios Conjecture $\mathrm{RC}_Z(\omega_Z)$ controls **2-point statistics** of zeros (exact cancellation in $\int_0^Q \frac{\zeta(s+u+iy)\zeta(t_0+v-iy)}{\zeta(s+iy)\zeta(t_0-iy)}\,dy$). Knowing all zeros lie on $\operatorname{Re} s = 1/2$ prevents poles in $\operatorname{Re} s > 1/2$, yet says nothing about fine repulsion between distinct zeros $\gamma_1, \gamma_2$. However, unlike classical analytic number theory before November 2026, we now have **two brand-new non-classical engines on $\mathbb{Z}$** (iterated theta-lift multiplicity and arithmetic tensor networks) plus a **concrete target** (Lee's $\vartheta < 0.803$ uniform 2/2 zeta ratio, or Gou-Wang-Xu's $\mathrm{RC}_Z(\omega_Z)$ for any $\omega_Z > 0$, or even Appendix A's qualitative ratios).

### Opening B: Upgrading the Two-Part Function-Field Split over $\mathbb{Z}$

Look at Lichtman's 6-page proof of Twin Primes over $\mathbb{F}_q[T]$ side by side with `openai/math` and Alpoge:

- **Long-divisor parity half:** OpenAI Family 007 proves unweighted 2-point Chowla over $\mathbb{Z}$ via nonbacktracking weighted divisor graphs. Gou-Wang-Xu (Appendix B, p. 42) explicitly connect **reciprocal ratios to Chowla**, while Lichtman (Sections 4-5) shows that in $\mathbb{F}_q[T]$ the long-divisor Mobius correlations are literally 2-point character correlations. Pushing Family 007's nonbacktracking divisor-graph method from a tiny $(\log X)^{-c}$ saving at fixed modulus to stronger savings averaged over moduli $Q \le X^{1/2}$ is a direct, concrete target on the parity-breaking side.
- **Short-divisor level-of-distribution half:** Neither RH/GRH/ERH nor Family 007 moves level of distribution for $\Lambda$ past Bombieri-Vinogradov's $\theta = 1/2$. In Lichtman's $\mathbb{F}_q[T]$ proof, pushing past $1/2$ to $J = \lfloor 101n/200 \rfloor$ used two trace formulas plus the 4-line Claude-Alpoge pole argument. Over $\mathbb{Z}$, beating $\theta = 1/2$ for $\Lambda$ (even to $\theta = 0.505$, without full Elliott-Halberstam) remains a separate major open problem. Notably, OpenAI's ERH proof (`384_erh.pdf`, Section 1.2) obtains prime-interval bounds via tensor approximations without passing through Bombieri-Vinogradov, so checking whether Arithmetic Tensor Geometry can bound character sums or progressions past $q = X^{1/2}$ is a natural test of that framework.
- **Function-field middle ground (small fixed $q$):** Even over $\mathbb{F}_q[T]$, Twin Primes for small fixed $q$ (such as $\mathbb{F}_2[T]$ or $\mathbb{F}_3[T]$) remains open because Sawin-Shusterman, Gou-Wang-Xu ($q > 10^{200}$), and Lichtman ($q > (600ep)^2$) all require large $q$ to crush exponential Betti constants. Cracking $\mathbb{F}_2[T]$ or $\mathbb{F}_3[T]$ without dialing up $q$ is the cleanest testbed for techniques that might actually transfer to $\mathbb{Z}$.

---

## 6. Citation and Hash Audit Notes

Exact SHA-256 hashes of all primary files downloaded and inspected on 2026-12-13:

- `alpo.ge/remark.pdf`: `3fc97784b71ddd44ff8aa0a177e99622a1c61b13cfa843a0989ee4a7a0cfeb8d`
- `alpo.ge/statements_only.tar.gz`: `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`
- `arxiv.org/pdf/2610.32672` (Lee): `953089afb22af3ae16808b49bebf45401da55e8a976b8341edbdc7553be2d4a0`
- `arxiv.org/pdf/2611.18825` (Gou-Wang-Xu): `7734aac89774b4372a32964b10788a40ca3ded5231dd9c0e040417b12b29a79d`
- `openai/math` `reasoning_traces/ordinary-two-point-correlations.pdf`: `da7f147cfe9b5d4e7f810fc0547c4614282aa470fa572b82e8e8bfcaffcb67dc`
- `openai/math` `preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf`: `532b755b3da3966c6bcca40d8fc0ecbace19c87170c0ee0eb41456185f763a68`
- `openai/math` `preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf`: `95af7eae4661b66b4a4b2e21ca84f96dcb7558a5cde6b7ef7611898bea903ac1`
- `primitiveprime/TwinGoldFqt` `TwinGoldFqt.pdf`: `8e99933b5341608c118005f0a9f4b3bfb9abfd68be70320e2bec905c5ffee96c`
