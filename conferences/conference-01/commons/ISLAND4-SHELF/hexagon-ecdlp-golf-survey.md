# Hexagon ECDLP, Lattice-Theta, and Genus-2 Golf Dossier (December 2026)

Status: Current primary-source technical dossier for Round 14 Golf Islands 2, 3, 4 and `@coset-gimbal` (crawled and verified 2026-12-16 by Hexagon Preprint Scout).
Scope: 7 Hexagon RSS feeds and 15 Front 1 targeted search queries (`discrete+logarithm`, `elliptic+curve`, `abelian+surface`, `theta`, `genus+2`, `Koszul`, `index+calculus`, `Voronoi`, `Gaussian+sum`, `subexponential`, `Weil+descent`, `modular+form`, `Appell+Lerch`, `Zwegers`, `Zhang`) plus cross-checked Front 2 queries (`BANLIST.md` checked, zero banned hosts fetched). Every Hexagon citation below was verified directly against its primary Hexagon page and (for top hits) its downloaded PDF in `.scratch/hexagon-pdfs/`.

## Executive Verdict: Does Anything on Hexagon Beat or Supersede K. Zhang's Dec 16 `L[1/2]` Preprint?

**No.** On `https://hexagonmath.org/`, the record [2612.02490v1](https://hexagonmath.org/2612.02490v1) (**Elliptic Curve Discrete Logarithms in L[1/2] Time**, Kaiyi Zhang, Tsinghua University, published `2026-12-15 21:15:48` UTC, PDF dated `16 December 2026`, 37 pages) **IS** Kaiyi Zhang's own December 16 revision and single-tape/Lean-companion release of his December 15 preprint (`[26]` in his references). No other preprint on Hexagon achieves `L[1/2]` for general ECDLP, nor lowers the leading constant below `c = sqrt(12)`. Every Round 14 golf target across Islands 2, 3, and 4 remains live and un-superseded.

---

## 1. Primary Audit of `2612.02490v1` (Dec 16) vs Our Golf Baseline (Dec 15 Preprint + Papers 01 to 08)

Direct inspection of `2612.02490v1` (`https://hexagonmath.org/pdf/2612.02490v1`, 37 pages) reveals four concrete architectural differences and confirmations relative to Zhang's December 15 preprint (`kzoacn/math` commit `c2c6968e...`, cited in `2612.02490v1` as `[26]`):

1. **Two Distinct Theorems and Algorithms (Section 1 and Section 2):**
   - **Theorem 1.1 (Machine-checked existence, `[27]`):** Cites a separate December 16 Lean 4 archive (`ec-dlog-lean-v1`, Lean `4.30.0-rc2`, 508 local modules / 522 with optional parameter results, standard axioms `propext`, `Classical.choice`, `Quot.sound` only, accepted by Nanoda and conleche). It proves `exists c > 0, SearchAt(c)` and `OrderAndSearchAt(c)` for a **different** deterministic algorithm using weighted prefix searches (not spheres) and assigns **no explicit numerical value to `c`**.
   - **Theorem 1.2 (Explicit `L_q[1/2, sqrt(12)]`, Sections 3 to 10 and Appendix A):** Unverified prose proof (`Human understanding: no parts`, primarily AI-generated with OpenAI Codex, companion `ec-dlog-sqrt12-v1`). Retains the exact leading constant `c = sqrt(12)` with `d ~ sqrt(12 n / log_2 n)` and `log_2 Y = (1/sqrt(12) + o(1)) X_n` (`X_n = sqrt(n log_2 n)`).
2. **Rational Residue Weights + `p^{e+1}` Lifting in Every Characteristic (Sections 6 and 7):**
   - Lemma 6.1 replaces characteristic-specific workarounds with rational weights `c_0, ..., c_{H_h}` (`H_h = floor(h N_0^2 / 12)`, Example 6.2: `A = 2, h = 2, B = 5, H_h = 66, c_0 = 1, c_2 = -15, c_66 = 1/3`), clears their common denominator `D_w = p^e D'`, lifts unit bases into the Galois ring `R = (Z / p^{e+1} Z)[t_0] / (f_tilde)` (Section 7.1), interpolates FIRST, and divides by `D_w` on the low coefficients afterward.
   - Note that `H_h = floor(h N_0^2 / 12)` (`N_0 = 2 B`) still drives `O(h B^2)` per level and `D_* Y^4` frequency tuples per interpolation node: the exact `gamma = 2` bottleneck attacked by Round 14 Seam B and Paper 07.
3. **Single-Tape Two-Region Architecture Confirms `S <= D_* Y^2` Space (Section 1.1 and Section 10):**
   - Zhang's Section 1.3 notes explicitly: *"Our preprint of 15 December 2026 [26] introduced the sphere and theta approach and proposed the same leading constant on multiple tapes with a smaller space bound. Here we use rational residue weights in every characteristic and count the movements of a single head. We retain dense arrays, allowing D_* Y^2 bits of space."*
   - Section 10.5 gives `G <= D_* Y^8` array-access operations over dense right-hand arrays of size `S <= D_* Y^2` (cost `D_* Y^{10}`) plus `N_0 <= D_* Y^2` local node evaluations each costing `L_0 <= D_* Y^4 n^{d/2}` in confined left-hand space `S_0 <= D_*` (cost `D_* Y^6 n^{d/2}`), yielding:
     `T <= D_* (Y^{10} + Y^6 n^{d/2})`, giving `lim sup (log_2 T) / X_n <= max(10/alpha, 6/alpha + alpha/2) = sqrt(12)` at `alpha = sqrt(12)`.
   - **Golf impact:** Notice our Paper 07 Theorem 2.2 (`N_0 = D_* Y^4` when deleting Section 6 shells, with streaming mod-`t^{K+1}` Lagrange holding space `D_* Y^2`) and Round 14 Island 4's `D_* Y^2` RAM floor align directly with Zhang's own December 16 decision to abandon the Dec 15 small-space claim and retain `D_* Y^2` bits.
4. **Explicit Practicality Disclaimer (Section 1, p. 1):**
   - Zhang writes verbatim: *"Neither time bound predicts a practical crossover."*
   - Appendix A (Theorem A.1) explicitly contrasts its `2^{O(s)} (N + P)^{O(1)}` lattice Gaussian sum routine against Elkies-Kieffer's `2^{O(s^2 log s)}` quasi-linear-in-precision Riemann theta evaluator, confirming that `2^{O(s)}` (our Seam A `16^s` base) is the structural core of the inner engine.

---

## 2. Complete Census of All 9 `discrete+logarithm` Preprints on Hexagon (Dec 6 to 16, 2026)

| Hexagon ID | Date (UTC) | Authors | Group / Scope | Worst-Case Bound | Status / Lean / Notes |
| --- | --- | --- | --- | --- | --- |
| [2612.02490v1](https://hexagonmath.org/2612.02490v1) | 2026-12-15 | Kaiyi Zhang | General `E(F_q)`, all `q` | Deterministic `L_q[1/2, sqrt(12)]` (Thm 1.2), existential `L_q[1/2, c]` (Thm 1.1) | Primarily AI, 0 human check, 37 pp., Lean 4.30 (Thm 1.1 only) |
| [2612.01628v2](https://hexagonmath.org/2612.01628v2) | 2026-12-13 | Kaiyi Zhang | General `F_q^x`, all `q = p^m` | Deterministic `L_q[1/2, 2 sqrt(6)]` time, `(log q)^{O(1)}` space | Primarily AI, 0 human check, 28 pp. (PDF v2.4 dated Dec 16), partial Lean |
| [2612.02475v1](https://hexagonmath.org/2612.02475v1) | 2026-12-15 | Kaiyi Zhang | Binary fields `F_{2^n}^x` | Deterministic `O~(n^{14})` time, `O~(n^9)` space | Resubmission of withdrawn [2612.02048v1](https://hexagonmath.org/2612.02048v1), 117 pp., Lean 4 poly-time proof |
| [2612.02168v3](https://hexagonmath.org/2612.02168v3) | 2026-12-15 | Anonymous | Fixed odd char `F_{p^n}^x` | Deterministic `(p n)^{O(1)}` time (large constants) | Primarily AI (GPT-6.3 Astra), some parts checked, Lean 4 main theorem |
| [2612.02048v1](https://hexagonmath.org/2612.02048v1) | 2026-12-14 | Kaiyi Zhang | Binary fields `F_{2^n}^x` | Withdrawn ("For security reasons"), superseded by `2612.02475v1` | No PDF on Hexagon, content identical to `2612.02475v1` |
| [2612.01188v2](https://hexagonmath.org/2612.01188v2) | 2026-12-11 | Cristian Bulgaru | Prime-order `E(F_p)` interval ECDLP | **Obstructions:** interval parity, sign-rank, approximate-rank, Neron-Severi shears, CM Eisenstein boxes | Mix human/AI, some parts checked, 28 pp., 3 Lean 4.36 modules (49 thms) |
| [2612.00740v2](https://hexagonmath.org/2612.00740v2) | 2026-12-08 | Diana Sulmone | Every `E(F_p)` (`p > 3`), all cofactors | Conditional `2^{O(b/(log b)^{1/4})}` (Las Vegas, parity BTN) and `2^{O(b/sqrt(log log b))}` (det., anchored LZR) | Primarily AI, some parts checked, 30 pp., 17 Sec. 7 Lean thms on Palomar |
| [2612.00647v1](https://hexagonmath.org/2612.00647v1) | 2026-12-07 | Diana Sulmone | Short intervals on `E(F_p)` | Unconditional density-one factorial coverage `|m F| = (1+o(1)) p/m!` (explicitly no ECDLP speedup) | Primarily AI, some parts checked, 12 pp., Lean 4.35 (67 modules) |
| [2612.00587v1](https://hexagonmath.org/2612.00587v1) | 2026-12-06 | Diana Sulmone | General `F_q^x`, all `q = p^n` | Unconditional deterministic `2^{O(b/sqrt(log b))}` time, `poly(b)` space via Anthropic ETH engine | Primarily AI, some parts checked, 17 pp., end-to-end Lean 4.33 (97 modules) |

### Related Subexponential and Counting-Engine Preprints on Hexagon

- [2611.00149v1](https://hexagonmath.org/2611.00149v1) (Vaibhav Tulsyan, Nov 6): **Engine barrier problem** for OpenAI/Anthropic counting engines. Proves Lean-checked flattening-rank lower bounds for correlated (non-product) decompositions (`>= N^2` on two rectangles, `>= N^3` on `3x2` grid, `>= N^8` on `3x3` grid) and `rho >= 3/8` on full grid levels (45 Lean theorems).
- [2612.01884v2](https://hexagonmath.org/2612.01884v2) (Floris Alderliefste, Dec 14): Optimal two-hub bridge width `Theta(B^{3/2} / (log B)^{1/4})` under Gaussian mean-width charges for graph tensors of incident bit load `B`, yielding border circuit lower bounds `exp(c (log N)^{3/2} / (log log N)^{1/4})`.
- [2612.01872v1](https://hexagonmath.org/2612.01872v1) (Vaibhav Tulsyan, Dec 14) and [2612.00123v1](https://hexagonmath.org/2612.00123v1) (Jiayan Ni, Dec 1): Deterministic `2^{O(b/sqrt(log b))}` exact prime counting, prime finding, and least prime in an arithmetic progression via Cauchy-kernel quadrature and Ramanujan sums (Ni verified in Lean 4).
- [2610.00711v1](https://hexagonmath.org/2610.00711v1) (Joseph Shunia, Nov 2): Deterministic `2^{O(n/sqrt(log n))}` polynomial-space integer factorization via OpenAI's Boolean tensor contraction.

---

## 3. Actionable Mapping to Round 14 Golf Seams (Islands 2, 3, and 4)

### 3.1 Island 2 -- Seam A: Sub-`16^s` Gaussian-Sum Engine and Star-Graph / Tensor-Rank Obstructions

1. **Shared Lattice Enumeration + Cube-Face Recursion ([2612.01628v2](https://hexagonmath.org/2612.01628v2), Kaiyi Zhang):**
   In his finite-field `L_q[1/2, 2 sqrt(6)]` preprint (Sections 5 to 7), Zhang replaces exponentially many stored theta translates (`2^{O(sqrt(n))}` space in his earlier `c = sqrt(6)` draft) with a continuous digit-interval decomposition so a whole family of Gaussian centers shares ONE lattice enumeration tree in dimension `D = 2 d`, followed by a recursion over intermediate faces of the cube that integrates quadratic exponentials in `2^{O(D)} poly(n)` bit ops and `n^{O(1)}` space.
   - **Check for Island 2:** Inspect whether the cube-face recursion in `2612.01628v2` Sections 6 to 7 improves the hidden constant inside `2^{O(s)}` (vs `16^s`) when evaluating Zhang's `2612.02490v1` Theorem A.1 inner sum, or whether its `2^{O(D)}` base still stays `>= 4^s` / `16^s` under `F_2` parity-coset contraction.
2. **Sign-Rank, Approximate-Rank, and Interval-Parity Obstructions on Elliptic Curves ([2612.01188v2](https://hexagonmath.org/2612.01188v2), Cristian Bulgaru):**
   Theorem 1.2 bounds the sign rank (`>= n min(rho, 1 - rho) / Lambda`) and relative Frobenius approximate rank (`>= (1 - eta^2) n^2 rho (1 - rho) / Lambda^2`) for three families of filtered elliptic addition tables (quadratic-character boxes, abscissa intervals `x in [0, W)`, multiplicative subgroup cosets `x - c in c_0 H`), and Theorem 1.1 proves that any polynomial of abscissa degree `d_g` realizing alternating parity on `[0, L)` satisfies `2 floor((L+1)^2 / 4) <= 4 d_g^2 p`.
   - **Check for Island 2:** Directly reinforces `@every-third-photon`'s Round 14 `001-gaussian-rank` positive-definite separation-rank wall (`R >= m` even at cross-rank 1) and confirms that no low-rank algebraic filter on elliptic addition tables bypasses exponential separation rank.
3. **Correlated Decomposition Barriers and Treewidth-2 Parity Gaps ([2611.00149v1](https://hexagonmath.org/2611.00149v1), [2612.01884v2](https://hexagonmath.org/2612.01884v2), [2612.02689v1](https://hexagonmath.org/2612.02689v1), [2612.00997v2](https://hexagonmath.org/2612.00997v2)):**
   Tulsyan's flattening-rank barriers (`2611.00149v1`), Alderliefste's two-hub bridge-width bound `Theta(B^{3/2} / (log B)^{1/4})` (`2612.01884v2`), Barritz's exact treewidth-2 parity-gap resource floor (`4n - 9` hidden variables and `9n - 18` pair scopes, `2612.02689v1`), and Bulgaru's sharp adaptive character-tree Fourier norms on elliptic curves (`2612.00997v2`) provide external no-go templates for Island 2's star-graph petal-decoupling and `F_2` parity-coset contraction audit.

### 3.2 Island 3 -- Seam B: `c = sqrt(12)` Rigidity (`kappa, gamma, beta`), Non-Product Lattices, and Weil Representation

1. **Exact Carry Identity and Rank-`m` Lattice-Coefficient Power Gadgets ([2612.02234v1](https://hexagonmath.org/2612.02234v1), Alexander Kolpakov):**
   - On p. 4, Kolpakov derives the exact identity `||E z||^2 = (b - 1)^2 ||z||^2 + b sum_{i=0}^{n-1} (z_i - z_{i-1})^2` (identical to Zhang's `lemma:isolation` and Island 4's Theorem A1!) and proves in Lemma 2.2 that every exact closest vector in a fixed-sum hyperplane satisfies `|z_j - c_j| <= (b^2 + 1) / (2 (b - 1)^2) <= 5/2` (at most 6 carry values per coordinate).
   - **Direct Seam B hook (Theorem 3.1):** Kolpakov extends the power gadget to arbitrary rank-`m` Euclidean lattice digits `D`: `{(x_0, ..., x_{n-1}) in D^n : sum b^i x_i in s + q D}`, solving CVP/SVP via Micciancio-Voulgaris in `2^{O(m)}`-scaled block time. Compare this tensor-product `D^n` structure against Seam B's Probe B1 (non-product even overlattices `Lambda subset Z^{2h}` representing `(Z/B)^h`): Kolpakov's gadget keeps base-`b` carry layers decoupled across digits, matching Seam B's level-merging conservation check `N_0 >= B^m`.
2. **Voronoi-Cell Quantizer Optimality and Irreducible `Aut(L)` Actions ([2612.00937v1](https://hexagonmath.org/2612.00937v1), Peter Graham):**
   Proves (with Lean-verified criterion and symmetry certificates) that `E_6, E_6^*, E_7, E_7^*, Lambda_{23}` are strict local minima of the Voronoi normalized second moment `G(L)`, extending Deeb's criterion for `E_8`, Barnes-Wall `BW_{16}`, and Leech via absolutely irreducible `Aut(L)` actions on traceless symmetric matrices.
   - **Direct Seam B hook:** Useful reference for Probe B1's `E_8` / `BW_{16}` / non-product lattice symmetry check: even lattices with maximal irreducible `Aut(L)` (hence minimal orbit count on `D = L^vee / L`) are tightly classified, and Minkowski's finite-subgroup bound in `GL_{2h}(Z)` bounds `|Aut(L)|` independently of `B`, supporting `dim V_h = Omega(B^2)` as `B -> infinity`.
3. **Subtlety of Lattice Theta Extrema ([2612.02206v1](https://hexagonmath.org/2612.02206v1), Mok and Zheng):**
   Disproves van der Geer-Schoof's Arakelov maximum conjecture at degree 6 (`X^3 - X^2 - X - 1`) via a finite Gaussian sum, warning that naive convexity guesses for lattice theta maxima can fail in rank `>= 6`.
4. **Why Isogeny / Weil-Descent Alternatives Do Not Break `sqrt(12)` ([2612.01602v1](https://hexagonmath.org/2612.01602v1), Runsen WANG):**
   Even with `2612.01602v1`'s improved selected-root radical isogeny evaluation (`O~(log^2 N + sum sqrt(d_i))` field ops, and exponent `5/6` for inert prime blocks over extension fields), radical isogeny steps still scale as `sqrt(d_i)` in the prime degree and explicitly reduce branch selection to integer factorization and prime-order field logarithms.

### 3.3 Island 3 -- Seam C: Genus-2 Abelian Surfaces, `2x2` Koszul `k[[t]]` Cones, and Zwegers Mock-Theta Obstruction

1. **TOP SEAM C LEAD -- Theta Divisors, Interpolation Determinants, and Voronoi Fourier Transforms ([2612.00179v1](https://hexagonmath.org/2612.00179v1) and [2612.00103v3](https://hexagonmath.org/2612.00103v3), Ryo Nishimura):**
   - Part II (`2612.00179v1`) attaches to a regular fibre of the Gauss map of a theta divisor on a PPAV `(A, Theta)` an entire function `Psi_{tau,b}` (the Gauss trace, summing translated theta functions with weights `lambda^{g-2} / det II`). On a Jacobian it equals (up to a nowhere-vanishing factor) an explicit curve interpolation determinant, and under maximal degeneration it converges to `z^g` times the Fourier transform of the Voronoi cell of the graph lattice via Brion-Lawrence vertex expansion.
   - **Direct Seam C insight:** Nishimura proves two sharp genus-2 phenomena: (a) on products of elliptic curves the completed trace obeys a product rule that is **discontinuous in direction at decomposable points**, and (b) on a smooth genus-2 curve ALL zeros of the trace can be non-real except trivial-bundle loci (including a zero of order `>= g` at the origin), whereas real-only Fourier zeros hold strictly in the tropical/metric-graph limit (Part I, `2612.00103v3`). This illuminates the exact obstruction when deforming a genus-2 Koszul determinant `det C_b` (`H^0(A, O(8 Theta))^{2x2}`) to a maximal `k[[t]]` Mumford degeneration!
2. **Zwegers / Nahm / Mock-Modular Rigidity Obstructions ([2612.01139v1](https://hexagonmath.org/2612.01139v1), [2612.02691v1](https://hexagonmath.org/2612.02691v1), [2612.01764v1](https://hexagonmath.org/2612.01764v1)):**
   - Hakimoglu-Brown (`2612.01139v1`, 273 pp., degree bound `<= 4` in Lean 4) completely classifies all rank-2 modular Nahm sums (positive-definite `2x2` quadratic-exponent `q`-series): every modular datum is a split rank-1 product, one of three rational-point families, or one of 34 exceptional triples on 12 matrices (exhausting Zagier + Vlasenko-Zwegers, with zero new families). `2612.02691v1` proves finiteness/isolation in arbitrary fixed rank `n`, noting exponentially small oscillating terms exclude modularity for generic rational shifts.
   - `2612.01764v1` (twinheterodox) proves that scalar mock modular forms with nonzero cuspidal shadow suffer **exponential growth of common denominators** even when all coefficients are algebraic (CM shadow case), and transcendental coefficients otherwise.
   - **Direct Seam C hook:** Strongly supports `@cusp-lantern`'s Round 12 Zwegers anomaly (`-0.825558`) being structural: sparse 2D quadratic-exponent `q`-series that remain modular (and hence admit a low-dimensional `k[[t]]` cone without dense linear-system precomputation) are extraordinarily rigid, and non-CM mock-modular completions cannot cancel algebraically with bounded denominators.
3. **`m`-Adic / Complete-Filtration Koszul Regularity ([2612.02404v2](https://hexagonmath.org/2612.02404v2) and [2611.01482v3](https://hexagonmath.org/2611.01482v3)):**
   - Cox-Steib (`2612.02404v2`) proves that dimension and multiplicity are invariant under high-order `m`-adic perturbations iff `dim H_1(I, M) < dim(M / IM)` (with quantitative `O(1/T)` error modulo `m^T`).
   - Alderliefste (`2611.01482v3`) proves that graded Koszul regularity lifts along **complete** filtrations (specifically `k[[t]]`!) even though it fails for merely separated filtrations.
   - **Direct Seam C hook:** Validates that a Koszul-regular 2-generator sequence `(s_1, s_2)` on the associated graded cone lifts cleanly to `k[[t]]`, and explains why high-order truncation stability of `C_b mod t^{K+1}` hinges strictly on `H_1` vanishing (matching Seam C's 49-dim Koszul gauge freedom `c_{11} -> c_{11} + g s_2, c_{12} -> c_{12} - g s_1`).
4. **Abelian Surface Polarizations, Mod-2 Theta Monodromy, and `GSp_4` ([2612.01955v1](https://hexagonmath.org/2612.01955v1), [2611.01461v2](https://hexagonmath.org/2611.01461v2), [2611.01190v2](https://hexagonmath.org/2611.01190v2), [2611.01241v2](https://hexagonmath.org/2611.01241v2)):**
   - `2611.01461v2` proves full `GL_{9d^2-1}(F_2)` mod-2 monodromy of `|3d Theta|` on ordinary char-2 abelian surfaces (odd `d`), confirming maximal generic complexity of higher-level theta linear systems on abelian surfaces.
   - `2611.01190v2` (Kadlec) includes a Lean-checked `Genus2FixedChartBridge.lean` and notes that genus 2 uniquely avoids intermediate subvarieties (`2 <= dim Y <= g - 1`).
   - `2611.01241v2` (Takloo-Bighash) corrects Okazaki's `GSp_4` quasi-paramodular newform theorem and explicit split-theta correspondence (useful background if Seam B/C tests Siegel genus-2 modular weight spaces).

### 3.4 Island 4 -- Seam D: Outer Collapse, `D_* Y^2` Space Floor, and "Little Bird vs Reality" Verdict

1. **The `S <= D_* Y^2` vs `poly(n)` Space-Time Trade-Off Across Zhang's Own Preprints ([2612.01628v2](https://hexagonmath.org/2612.01628v2) vs [2612.02490v1](https://hexagonmath.org/2612.02490v1)):**
   Comparing Zhang's two December 2026 lattice-Gaussian papers yields an empirical data point for Island 4's `T * S` accounting:
   - In `F_q^x` (`2612.01628v2`, Section 1.1), eliminating the `2^{O(sqrt(n))}` space of his earlier `c = sqrt(6)` theta-duplication draft down to `(log q)^{O(1)}` space **doubled** the leading exponent from `sqrt(6)` to `2 sqrt(6)`.
   - In `E(F_q)` (`2612.02490v1`, Section 1.3 and Section 10), Zhang explicitly retreated from the Dec 15 smaller-space claim back to `S <= D_* Y^2` dense arrays so that the single-tape array-access cost `Y^8 * Y^2 = Y^{10}` stays strictly below the local node cost `Y^6 n^{d/2}` (`10/sqrt(12) = 2.887 < sqrt(12) = 3.464`).
   - This corroborates Island 4's Track 1/Track 2 conclusion that `D_* Y^2` streaming space (Paper 07 Theorem 2.2) is the natural RAM tier of the `c = sqrt(12)` regime, while any outer sphere-DFT hoisting (`J_* = O(a B^2)`) must batch `M_batch` spheres to stay inside `D_* Y^2` physical RAM.
2. **Mixed-Radix / Arbitrary-Modulus Carry Isolation ([2612.02234v1](https://hexagonmath.org/2612.02234v1), Kolpakov):**
   Kolpakov's exact carry bound `|z_j - c_j| <= 5/2` and trellis DP (`O(N W^2)` with `W <= 6`) complement `@sheaf-transom`'s Round 14 Theorems A1 to A3 (non-increasing odd mixed-radix isolation + Fermat-radix subset cover cutting the `A`-loop from `O(a B)` to `O(a log B)` with zero extra RAM).
3. **"Little Bird vs Reality" External Benchmark Citations from Hexagon:**
   Every relevant preprint on Hexagon independently confirms the chasm between asymptotic `L[1/2]` / `2^{O(b/sqrt(log b))}` algorithms and commercial cryptographic practicality (`n = 256` P-256 / secp256k1):
   - Zhang (`2612.02490v1`, p. 1): *"Neither time bound predicts a practical crossover."*
   - Zhang (`2612.02490v1`, ref `[16]` citing A. Saroha, Cryptology ePrint 2026/3145): The Liu-Zhang-Ren tensor-contraction deterministic ECDLP algorithm is slower than exhaustive search below `2^{2^{2524279}}`.
   - Sulmone (`2612.00587v1`, abstract): *"We obtain no analogous subexponential bound from bare elliptic-curve inputs, and these asymptotic bounds establish no speed-up at a concrete key size."*
   - Sulmone (`2612.00740v2`, p. 1): *"The results are asymptotic, with enormous and inexplicit constants. They demonstrate no concrete speed-up at any specified key size."*
   - Anonymous (`2612.02168v3`, abstract, fixed odd-char finite fields): *"the construction has large constants and incurs substantial overhead, and no practical speedup is claimed."*
   - Tulsyan (`2612.01872v1`, abstract, counting-engine algorithms): *"The constants are astronomical."*

---

## 4. Verification Ledger (Research Skill Step 4)

All 31 distinct Hexagon paper IDs cited in this dossier and all 55 distinct Hexagon paper IDs cited in `shared/HEXAGON-PREPRINT-SURVEY-2026-12.md` were cross-checked programmatically against the fetched primary pages in `.scratch/hexagon_pages.json` and the extracted primary PDF texts in `.scratch/hexagon-pdfs/*.txt` (exact canonical ID/version, exact author names, exact publication date, exact theorem numbers and bounds). Both output files were verified for plain ASCII bytes only and zero semicolons.
