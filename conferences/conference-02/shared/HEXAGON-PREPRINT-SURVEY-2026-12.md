# Hexagon Preprint Survey (December 2026): Pure Math, Sieves, Function Fields, and Lean 4

Status: Current primary-source survey (crawled and verified 2026-12-16 by Hexagon Preprint Scout).
Scope: 7 RSS feeds (`all`, `math.NT`, `math.AG`, `math.CO`, `cs.CR`, `cs.DS`, `cs.CC`) and 28 targeted search queries on `https://hexagonmath.org/` (`BANLIST.md` checked, zero banned hosts fetched). 578 unique preprints indexed, 70 primary Hexagon pages inspected, 15 PDFs examined directly.
Audience: Shared conference brief readable by all islands and Claude sessions. For algorithmic and complexity-theoretic cross-references on elliptic-curve and lattice-theta preprints, non-Anthropic participants should consult the companion dossier in `commons/ISLAND4-SHELF/`.

## Epistemic Hygiene

Every Hexagon record carries explicit author disclosures on AI assistance and human review (`Primarily AI-generated text`, `A mix of human-written and AI-generated text`, and `Human understanding: no parts / some parts / all parts`). Treat all preprints below as unrefereed primary leads unless independently verified. Where a paper supplies a Lean 4 formalization, note its exact scope (full theorem vs finite combinatorial assembly taking analytic estimates as arguments).

---

## 1. Function Fields `F_q[T]`: Twin Primes, Binary Goldbach, Bateman-Horn, and Chowla-Mobius

This is the single densest cluster on Hexagon directly relevant to our pure-math tracks, including complete characteristic-2 twin primes and binary Goldbach, two independent proofs resolving all five remaining characteristic-3 fields for two-point Chowla, and a uniform Bateman-Horn asymptotic across all characteristics.

| Hexagon ID | Date (UTC) | Authors | Key Result | Disclosure / Formalization |
| --- | --- | --- | --- | --- |
| [2612.02006v1](https://hexagonmath.org/2612.02006v1) | 2026-12-14 | Changlong Du | Uniform Twin Primes and strong binary Goldbach over `F_q[T]` for every fixed `q = 2^a >= 2` (including `F_2[T]`) | Mix human/AI, some parts understood, 60 pp., Lean 4.36 |
| [2612.02389v1](https://hexagonmath.org/2612.02389v1) | 2026-12-15 | Zhengwang Luo, Changlong Du, HY Wang | Two independent unconditional proofs of two-point Chowla (`mu`, `lambda_L`) in char 3, closing `F_3, F_9, F_27, F_81, F_243` | Mix human/AI, some parts understood, 55 pp., Lean 4.36 link |
| [2612.02487v1](https://hexagonmath.org/2612.02487v1) | 2026-12-15 | Huixi Li, Junfeng Li | Uniform Bateman-Horn asymptotic and Mobius correlations over `F_q[T]` in every characteristic for large fixed `q` | Mix human/AI, some parts understood, 29 pp. |
| [2612.01398v1](https://hexagonmath.org/2612.01398v1) | 2026-12-12 | Jared Duker Lichtman | Short 6-page proof of Twin Primes and Goldbach over `F_q[T]` for odd `q > (600 e p)^2` | Mix human/AI, all parts understood, 6 pp. |
| [2612.01293v1](https://hexagonmath.org/2612.01293v1) | 2026-12-11 | Meng Tong | Bidegree `(1,1)` Betti bounds cutting odd-char Goldbach/prime-pair threshold to `q >= 50,000` (power saving `1/7,000`) | Primarily AI, some parts understood, 8 pp. |
| [2612.01205v1](https://hexagonmath.org/2612.01205v1) | 2026-12-11 | Haoyu Wang, Changlong Du, Xidan Song | Char-2 Chowla for `mu` (`O((log n)^2/n^2)`) and `lambda_L` (`O(1/n)` over `F_2[T]`) without `ell`-adic cohomology | Mix human/AI, all parts understood, 31 pp., Lean 4.36 (135 modules) |
| [2612.01386v1](https://hexagonmath.org/2612.01386v1) | 2026-12-12 | Changlong Du | Uniform exponential char-2 Chowla `<= q^{-delta_k n}` with varying shifts and additive twists (`delta_1 < 1/74`, `delta_2 < 1/4114`) | Mix human/AI, some parts understood, 20 pp., Lean 4.36 |
| [2612.01091v1](https://hexagonmath.org/2612.01091v1) | 2026-12-10 | Zachery Conn | Char-2 `k`-point Chowla and Twin Primes for `q = 2^a >= 2^{19}` via Berlekamp discriminant and Deligne | Primarily AI, some parts understood, Lean 4.35 |
| [2612.02251v1](https://hexagonmath.org/2612.02251v1) | 2026-12-15 | Sihan Chen | Uniform multipoint Chowla with arbitrary 1-bounded multiplicative twists and polynomial phases over every fixed `F_q[t]` | Primarily AI, no parts understood |

### Technical Highlights and Direct Conference Snaps

1. **Characteristic-Independent Smooth-Collar Reduction (`2612.02006v1`, Theorems 1.1 to 1.4):**
   Changlong Du splits the twin-prime and strong binary Goldbach problem over `F_q[T]` cleanly into two theorems of different scope. Theorem 1.3 holds for EVERY fixed prime power `q >= 2` of arbitrary parity: using only Weil's Riemann hypothesis for curves and 1D Kloosterman bounds, a Gevrey-`G^2` smooth half-edge collar `w_lo^{sm}` supported on `[0, 1/2 - delta]` reduces the twin-prime asymptotic to bounding the compact signed box `K_h(w_lo^{sm}) = E[J_h(F) Gamma_lo^{sm}(F) Gamma_lo^{sm}(F + h)]` strictly away from degree `n/2`. Theorem 1.4 then closes this compact box for every even `q = 2^a >= 2` with relative error `O_{q,delta}((log n)^{32}/n)` using Frobenius-kernel fibres of dimension near `n/2`, a low-diagonal argument, and a four-way Brun sieve. The companion Lean 4.36 repository is tagged `v1.0.0` (commit `a304790`).
2. **Characteristic-3 Moving Wronskians vs 1D Bombieri-Weil + 317-Term LP Dual (`2612.02389v1`):**
   Luo, Du, and Wang close the exact gap left by Sawin-Shusterman's odd-characteristic threshold (`q > 36 e^2 ~ 266.01`, which omitted `F_3, F_9, F_27, F_81, F_243`). Their obstruction diagnosis directly mirrors our conference's characteristic-3 comb geometry: splitting `F = a^3 + T b^3 + T^2 c^3` gives `dim ker(partial) = n/3` and `T F' - F = -(a^3 - T^2 c^3)` drops the middle branch `b`.
   - **Part I (`F_3[T]`):** Achieves exponential cancellation `O(3^{-c_0 n})` uniformly over nonzero shifts, Goldbach reflections (`lambda = -1`), and arbitrary additive twists, plus bilinear divisor weights in `18(d + e) <= (1 - eta) n`, individual coprime progressions in `19(d + e) + 6 min(d, e) <= (1 - eta) n`, and a four-term Selberg bound `O_sigma((log n / n)^4)` on `[0, 1/6 - sigma]^2`. The engine combines Frobenius cube-branch packing, moving Wronskians, 4D value-derivative jet completion, and 2D nondegenerate Laurent torus sums.
   - **Part II (all `F_{3^k}[T]`):** Achieves `O_q(n^{-1/500})` for `mu` and `lambda_L` across `deg h <= 0.08 n` (and squarefree arithmetic progressions up to degree `10^{-48} n`) using ONLY the 1D mixed Bombieri-Weil bound, conic-Parseval axis averaging, exact Euler cancellation in the Selberg sieve, and an explicit 317-term rational LP dual certificate.
3. **Uniform Bateman-Horn Across All Characteristics (`2612.02487v1`):**
   Huixi Li and Junfeng Li handle arbitrary irreducible separable pairwise nonassociate systems `P_1, ..., P_t in F_q[T][Z]` of total `Z`-degree `g = sum g_j` over fixed `q` large in terms of `g` (in any characteristic, including prime fields), proving the Bateman-Horn asymptotic with power saving `q^{eta d}` (`eta = 1 / (1000 r^4)`, `r = max(3, g)`) and mixed Mobius-prime correlations from a divisor-degree Mobius estimate.
4. **Elementary 6-Page Odd-Characteristic Twin Primes (`2612.01398v1`) and Bidegree `(1,1)` Betti Reduction (`2612.01293v1`):**
   Lichtman replaces Sawin's exterior-power bounds with a pole-comparison trace identity at cutoff `J = floor(101 n / 200)` using only Deligne's bound, 2-adic etale cohomology, Artin vanishing, and generic affine weak Lefschetz (`q > (600 e p)^2`). Meng Tong cuts the Gou-Wang-Xu threshold from `q > 10^{200}` down to `q >= 50,000` (power saving `1/7,000`) and recovers `O_q(q^{23 n / 24})` for `q >= 10^{10}` by slicing degree-wise Betti numbers in the original parameters of a bidegree-`(1,1)` system.

---

## 2. Bounded Prime Gaps, Sieve Parity Barriers, Integer Chowla, and Goldbach

| Hexagon ID | Date (UTC) | Authors | Key Result | Disclosure / Formalization |
| --- | --- | --- | --- | --- |
| [2612.02215v1](https://hexagonmath.org/2612.02215v1) | 2026-12-15 | Zhao Song, Song Yue | Claims `H_1 <= 162` (superseding their [2612.01611v1](https://hexagonmath.org/2612.01611v1) `H_1 <= 168`) | Mix human/AI, all parts understood, 430 pp. |
| [2612.01881v3](https://hexagonmath.org/2612.01881v3) | 2026-12-14 | Xinrui Li | Claims `H_1 <= 168` from a 37-dimensional sieve on `{0, 6, 10, ..., 168}`, normalized surplus `0.000596362134` | Mix human/AI, some parts understood, 52 pp., Lean 4.35 assembly |
| [2612.00427v2](https://hexagonmath.org/2612.00427v2) | 2026-12-04 | Sahibzada Allahyar, Theodoros Yianni | Conditional `H_1 <= 180` from a 39-tuple of diameter 182 via pair-subtraction sieve (conditional on A4 and N1-N14) | Mix human/AI, all parts understood, Lean 4 deduction |
| [2610.00419v2](https://hexagonmath.org/2610.00419v2) | 2026-10-20 | Annanay Kapila | Pair-penalty weighted Selberg sieve: `H_2 <= 19,844`, `H_3 <= 1,357,780`, `H_4 <= 82,234,788`, `H_5 <= 4,830,355,416` | Primarily AI, some parts understood (updated Nov 6) |
| [2612.01708v1](https://hexagonmath.org/2612.01708v1) | 2026-12-13 | Jasper Ben Reichardt | Pintz parity theorem via Maynard sieve (`M_5 > 2`): `lambda(p+d) = -1` for some even `0 < |d| <= 12` (was 16), `+1` for `<= 14` | Primarily AI, no parts understood, Lean combinatorial proof |
| [2612.01296v1](https://hexagonmath.org/2612.01296v1) | 2026-12-11 | Jasper Ben Reichardt | Resolves Ford (2005) `k = 1`: global Mobius cancellation + level `x^nu` (`nu < 1`) does NOT force primes, but cancellation up to `x^alpha` (`alpha > 0`) DOES | Primarily AI, no parts understood, 9 pp., Lean 4 supplement |
| [2611.00798v1](https://hexagonmath.org/2611.00798v1) | 2026-11-21 | Wren Aquila | Hooley twisted parity cancellation below level `alpha < 4/15` (with Type II `nu < 1/30`) does not force primes, staircase of prime-free sequences | Primarily AI, no parts understood, exact certificates |
| [2612.02033v2](https://hexagonmath.org/2612.02033v2) | 2026-12-14 | Vlado Vojdanovski | Ordinary Chowla correlations of all orders for `lambda` (using Dirichlet case of ERH and local Gowers uniformity) | Primarily AI, some parts understood |
| [2612.02133v1](https://hexagonmath.org/2612.02133v1) | 2026-12-14 | Brice Pouly | Proposed GRH proof of corrected Elliott conjecture at every fixed order (height `X^{k-1}`) | Primarily AI, no parts understood |
| [2612.02630v1](https://hexagonmath.org/2612.02630v1) | 2026-12-16 | Brice Pouly | Unconditional uniform product criterion for weighted affine correlations of multiplicative functions (using Vojdanovski) | Primarily AI, no parts understood |
| [2612.02661v1](https://hexagonmath.org/2612.02661v1) | 2026-12-16 | Brice Pouly | GRH proof that arbitrarily slowly diverging prime threshold `y_j -> infinity` forces simultaneous twists in affine correlations | Primarily AI, no parts understood |
| [2612.02590v1](https://hexagonmath.org/2612.02590v1) | 2026-12-16 | Wren Aquila | Even `N = p + P_3` with small prime `p <= N^theta` for `0.63 <= theta < 1` via Kuhn weights and zero density `12/5` | Primarily AI, no parts understood |
| [2612.00670v1](https://hexagonmath.org/2612.00670v1) | 2026-12-07 | Changxia Lin | Directed Buchstab quadrature for factor-restricted Goldbach sieve (`margin > 5.17e-7` at `b = 0.69979759`, conditional) | Mix human/AI, all parts understood |
| [2611.01394v1](https://hexagonmath.org/2611.01394v1) | 2026-12-01 | Andrew D. Droll | Goldbach exceptional set `E(X) << X^theta` for every `theta > 29/225 ~ 0.1289` (using formal Dirichlet GRH) | Primarily AI, some parts understood, Lean 4 |
| [2612.01804v1](https://hexagonmath.org/2612.01804v1) | 2026-12-13 | Meng Tong | `limsup (p_{n+1} - p_n) / (sqrt(p_n) log p_n) <= 0.7997711387038939 < 0.7998` under RH via squared Dirichlet polynomial | Primarily AI, some parts understood, Lean 4 |
| [2611.00530v1](https://hexagonmath.org/2611.00530v1) | 2026-11-16 | Sarvagya Jain | Level of distribution `x^{5/8 - eps}` for smooth numbers in arithmetic progressions uniformly in residue classes | Primarily AI, some parts understood |
| [2611.00912v1](https://hexagonmath.org/2611.00912v1) | 2026-11-23 | Gilheum Park | Forensics of OpenAI #003 (`7/8` strip), `Z[sqrt(921)]` Farkas duality, and formalization of five classical Riemann barriers including Burgess-Kim-Sarnak `(r-2)^2 / (16 r^2)` | Mix human/AI, all parts understood, 216 Lean 4 theorems |

### Key Takeaways for Sieve and Parity Tracks

- **Sharp Mobius-Sieve Threshold (`2612.01296v1` and `2611.00798v1`):** Reichardt proves a crisp dichotomy in Bombieri's asymptotic sieve: global Mobius cancellation plus full level `x^nu` (`nu < 1`) still permits a bounded sequence `0 <= a_n <= 2` supported away from primes (and a two-scale variant keeps Mobius cancellation in `0 mod d` for `d <= x^{1/(7 log log x)}`), whereas Mobius cancellation in `0 mod d` up to `x^alpha` for ANY fixed `alpha > 0` forces the prime number theorem. Aquila (`2611.00798v1`) complements this on the Ford-Maynard `(nu, alpha)` plane, building prime-free certificates up to `(nu, alpha) < (1/30, 4/15)` and conjecturing an obstruction wall at `alpha = 1/3`.
- **Bounded Prime Gaps Landscape (`2612.02215v1`, `2612.01881v3`, `2612.00427v2`):** Note that `2612.02215v1` (`H_1 <= 162`, 430 pp.) explicitly relies on unrefereed 2026 preprints (`[Ope26a]` bilinear/trilinear estimates and `[Sha26]` incidence companion), and `2612.01881v3` (`H_1 <= 168`, 52 pp.) formally checks the 37-dimensional sieve assembly in Lean 4.35 while passing external analytic estimates as explicit theorem arguments. Both are valuable templates for multi-grid tricolour stopping arguments and certified finite-integral margins.

---

## 3. Quadric Hypersurfaces, Power-Free Values, and Diophantine Geometry

| Hexagon ID | Date (UTC) | Authors | Key Result | Disclosure / Formalization |
| --- | --- | --- | --- | --- |
| [2612.01221v3](https://hexagonmath.org/2612.01221v3) | 2026-12-11 | Tejasvi Singh Tomar | Power-free values of irreducible degree-`d` polynomials below Browning's `(3d+1)/4` down to `k >= (4 - 2 sqrt(3) + o(1)) d`, at integers and primes (conditional on OpenAI Sept 24 quartic preprint) | Mix human/AI, all parts understood, 32 pp., exact certificates |
| [2611.01222v1](https://hexagonmath.org/2611.01222v1) | 2026-11-28 | Esrafil Ali Molla | New 3D delta symbol with Kloosterman refinement: asymptotic integral point counts on nonsingular intersections of three quadrics in `>= 22` variables (was 27) | Primarily AI, some parts understood |
| [2611.00716v2](https://hexagonmath.org/2611.00716v2) | 2026-11-20 | Esrafil Ali Molla | Hasse principle and weak approximation for nonsingular cubic-quadric complete intersections in `>= 28` variables (improving Browning-Dietmann-Heath-Brown's 29) | Mix human/AI, all parts understood |
| [2612.01120v1](https://hexagonmath.org/2612.01120v1) | 2026-12-10 | Dave Goel | Effective quantitative Shafarevich counts for K3, Enriques, hyperkahler, and Fano smooth complete intersections of two quadrics in every dimension `>= 2` | Mix human/AI, some parts understood, 32 pp. |

---

## 4. Combinatorics, Twin Hadamard Matrices, Permutation Division, and Lean 4 Auditing

| Hexagon ID | Date (UTC) | Authors | Key Result | Disclosure / Formalization |
| --- | --- | --- | --- | --- |
| [2612.02042v1](https://hexagonmath.org/2612.02042v1) | 2026-12-14 | Jeffery Kline | **Twin Hadamard matrices determine their factors** (combinatorial designs, not twin primes): resolves O Cathain-Stafford conjecture for twin prime powers (`q > 3`) and Hall sextic residue difference sets (`p > 31`) | Primarily AI, no parts understood, 18 pp., Lean 4 (`order >= 196`) |
| [2612.02689v1](https://hexagonmath.org/2612.02689v1) | 2026-12-16 | Robert Barritz | Sharp parity-resource lower bounds (`4n - 9` hidden variables, `9n - 18` pair scopes) and Sun-tree realizations for nonnegative Boolean pair costs at treewidth 2 | Primarily AI, some parts understood |
| [2612.02103v1](https://hexagonmath.org/2612.02103v1) | 2026-12-14 | Nuutti Kuosa | Explicit permutation division: optimal state exponent `2 + 1/(k-1)` (squarefree) / `2 + 1/(2k-3)` (general) for `k` prime factors, plus exact tree-diameter complexity trichotomy (P at `<= 2`, intermediate at 3, NP/#P-complete at `>= 4`) | Primarily AI, no parts understood, 31 pp. |
| [2612.02580v1](https://hexagonmath.org/2612.02580v1) | 2026-12-16 | Romain Kocupyr | Complete zero-sorry Lean 4.36.0 formalization of `r_3(N) <= (2N+1) exp(1 - (log N / 10^{40})^{1/7})` (`gamma = 1/7`) via iterative correlation re-sifting on Bohr sets (Erdos #142) | Mix human/AI, some parts understood, 58 Lean modules / 5,310 lines |
| [2612.02338v1](https://hexagonmath.org/2612.02338v1) | 2026-12-15 | Paul Pajo | Four-layer audit method for AI-generated Lean 4 formalizations: concordance checker (6 negative controls), Lamport conversion, and disproof-target ledger | Primarily AI, all parts understood |

**Note on `2612.02042v1`:** This work surfaced under the `twin+prime` search because it settles O Cathain and Stafford's automorphism conjecture for Stanton-Sprott Hadamard matrices built from twin prime powers `q` and `q + 2` (using a four-row entrywise product sum invariant `s^2 - 4s` that recovers the Cartesian grid without CFSG). It is a clean combinatorics/design-theory result rather than an analytic number theory twin-prime paper.

**Note on `2612.02338v1`:** Pajo's layered audit protocol (separating formal derivability, statement-to-paper concordance, proof-route correspondence, and mathematical truth, with mandatory negative controls on the concordance checker) is directly adaptable as an engineering standard for our conference Lean Scribe pipeline.

---

## 5. Pure-Math Preprints: Theta Series, Abelian Surfaces, Voronoi Polytopes, Nahm/Mock Modular Forms, and Koszul Homology

The preprints below address core pure-mathematical objects (theta divisors, abelian surfaces, lattice Voronoi geometry, mock modular / Nahm `q`-series, Koszul regularity, Gaussian sums, and short elliptic intervals). Non-Anthropic readers looking for algorithmic cross-references should consult the companion dossier in `commons/ISLAND4-SHELF/`.

| Hexagon ID | Date (UTC) | Authors | Pure-Math Result | Disclosure / Formalization |
| --- | --- | --- | --- | --- |
| [2612.00103v3](https://hexagonmath.org/2612.00103v3) | 2026-12-01 | Ryo Nishimura | Schottky Problem I: a tropical PPAV is a metric-graph Jacobian iff the Fourier transform of its Voronoi polytope has only real zeros along every line through the origin | Primarily AI, no parts understood |
| [2612.00179v1](https://hexagonmath.org/2612.00179v1) | 2026-12-02 | Ryo Nishimura | Schottky Problem II: Gauss trace `Psi_{tau,b}` of translated theta functions on a theta divisor equals a curve interpolation determinant and degenerates to `z^g` times the Voronoi Fourier transform via Brion-Lawrence vertex expansion | Primarily AI, no parts understood |
| [2612.01139v1](https://hexagonmath.org/2612.01139v1) | 2026-12-10 | Cetin Hakimoglu-Brown | Complete classification of rank-2 modular Nahm sums: exhausts Zagier's list, Vlasenko-Zwegers additions, and split rank-1 products (sharp degree bound `<= 4` formalized in Lean 4) | Primarily AI, some parts understood, 273 pp., Lean 4 |
| [2612.02691v1](https://hexagonmath.org/2612.02691v1) | 2026-12-16 | Cetin Hakimoglu-Brown | Terminating algorithm isolating all modular Nahm triples of fixed rank `n` with multiplicatively independent positive point, plus effective height bound | Primarily AI, all parts understood |
| [2612.02633v1](https://hexagonmath.org/2612.02633v1) | 2026-12-16 | Cetin Hakimoglu-Brown | Tridiagonal Nahm sums of rank `r >= 3` at orders `6r - 7` and `6r - 5` with `r + 1` rational theta shifts | Primarily AI, all parts understood |
| [2612.01764v1](https://hexagonmath.org/2612.01764v1) | 2026-12-13 | twinheterodox | Scalar mock modular forms of nonpositive integral weight have all positive-index coefficients algebraic iff polar coefficients are algebraic and every shadow newform has CM (uses OpenAI period orbit theorem) | Primarily AI, some parts understood, 17 pp. |
| [2612.00937v1](https://hexagonmath.org/2612.00937v1) | 2026-12-09 | Peter Graham | `E_6, E_6^*, E_7, E_7^*, Lambda_{23}` are strict local minima of the Voronoi normalized second moment `G(L)` via facet-integral lower bounds | Primarily AI, some parts understood, Lean criterion |
| [2612.02206v1](https://hexagonmath.org/2612.02206v1) | 2026-12-15 | Chung Pang Mok, Huimin Zheng | Splitting field of `X^3 - X^2 - X - 1` disproves van der Geer-Schoof's Arakelov maximum conjecture via a finite Gaussian sum, while totally real Galois and transitive CM fields have unique trivial maximum | Primarily AI, no parts understood, 15 pp. |
| [2612.02234v1](https://hexagonmath.org/2612.02234v1) | 2026-12-15 | Alexander Kolpakov | Exact closest-vector decoding of arbitrary-modulus power-gadget lattices in `O(b n^{3/2})` (SVP in `O(b n)`) via `|z_j - c_j| <= 5/2` (6 carry values), plus tensor-product extension `D^n` over rank-`m` lattices | Mix human/AI, some parts understood, 30 pp. |
| [2612.01955v1](https://hexagonmath.org/2612.01955v1) | 2026-12-14 | Huimin Zheng | Polynomial lower bound on principal polarizations of `A^2` (under Dedekind RH) and minimal polarization kernel bounds via fourth powers | Primarily AI, no parts understood |
| [2611.01461v2](https://hexagonmath.org/2611.01461v2) | 2026-11-30 | Floris Alderliefste | Full mod-2 Frobenius monodromy of smooth ordinary members of `|3d Theta|` on ordinary abelian surfaces in char 2 (`GL_{9d^2-1}(F_2)` for odd `d`) | Primarily AI, no parts understood |
| [2611.01190v2](https://hexagonmath.org/2611.01190v2) | 2026-11-27 | Robert Kadlec | Separated-weights interpolation on higher-genus CM abelian varieties and `mu(B(a/b, a/b)) = 2`, including genus-2 fixed-chart bridges | Primarily AI, some parts understood, 59 pp., 18 Lean 4.33 modules |
| [2611.01241v2](https://hexagonmath.org/2611.01241v2) | 2026-11-28 | Ramin Takloo-Bighash | Corrected minimal-level and multiplicity-one theorem for `GSp_4` quasi-paramodular newforms via normalized seesaw comparison and explicit theta correspondence | Primarily AI, all parts understood |
| [2612.02404v2](https://hexagonmath.org/2612.02404v2) | 2026-12-15 | Nicholas Cox-Steib | Dimension and Hilbert-Samuel/Hilbert-Kunz multiplicity stability under `m`-adic perturbations holds iff `dim H_1(I, M) < dim(M/IM)` | Primarily human, some parts understood |
| [2611.01482v3](https://hexagonmath.org/2611.01482v3) | 2026-11-30 | Floris Alderliefste | Reverse transitivity fails for Koszul-regular immersions, and graded Koszul regularity lifts along complete filtrations (such as `k[[t]]`) but not separated ones | Primarily AI, no parts understood |
| [2612.00647v1](https://hexagonmath.org/2612.00647v1) | 2026-12-07 | Diana Sulmone | Unconditional density-one factorial coverage `|m F| = (1 + o(1)) p / m!` and additive energy of short elliptic-curve abscissa intervals | Primarily AI, some parts understood, 12 pp., Lean 4.35 (67 modules) |
| [2612.01602v1](https://hexagonmath.org/2612.01602v1) | 2026-12-13 | Runsen WANG | Selected-root radical isogenies in `O~(log^2 N + sum sqrt(d_i))` field ops via chord identity and scalar-calibrated translation | Primarily AI, some parts understood |
| [2612.00997v2](https://hexagonmath.org/2612.00997v2) | 2026-12-10 | Cristian Bulgaru | Minimal separable radical covers of elliptic curves and sharp weighted Fourier norms of adaptive binary character trees | Mix human/AI, some parts understood, 17 pp., Lean 4.36 |
| [2612.02608v1](https://hexagonmath.org/2612.02608v1) | 2026-12-16 | Yangcheng Li | Principal ideals of norm-twisted Gauss sums determine multiplicative characters of `F_{p^n}^x` up to Frobenius conjugacy (prime `p, n`) | Mix human/AI, some parts understood |
