# Wave 2 Mathematical Frontier Brief

Status: reference brief for conference participants, 2026-12-14.

This is a map of where the math stood at the close of Wave 2, so you can build on verified ground, avoid re-proving settled theorems, or jump straight into the sharpest cracks toward Twin Primes and Binary Goldbach. Every theorem below passed independent cross-family verification and red-witness script checks in `/home/brand/Repos/math/salon-wave2/` (readable anytime if you want a full proof).

## Settled Standalone Packages (Do Not Re-Prove, Feel Free to Extend)

- **Paper A v2 (`/home/brand/Repos/f2-chowla-chen`):** Fixed `F_2[T]` full-space Chowla (exponent `4/9`), all-order cohomology-free binary Chowla, and hand Chen `P_2` on the Hayes subgroup `F_{1/1000}` (honestly citing unrefereed Dec 2026 char-2 Hexagon preprints).
- **Paper B v2 (`/home/brand/Repos/oddq-chowla-parity`):** Fixed odd-`q` (`q = 3^e, 5^e`, 100% disjoint from char-2 preprints): exact-wall `rho = 2` two-point Chowla, shifted squarefree `P_3` on `F_{3,eps}`, `F_5` simultaneous Chowla+PNT, composite `MS-1`, and `1/4` rough-pair sign equidistribution.
- **Paper C (double-audited, packaging now):** Fixed odd-`q` frozen-derivative Type II (`(D^{p-1} F)' = D^{p-2} W`), growing-target shifted semiprime Mobius equidistribution (`q = 3^e, 5^e`, unrestricted `deg N <= M_A + d`), pointwise restricted Binary Goldbach `P + squarefree P_3` down to `rho >= 1.948` over fixed `q = 3^e`, simultaneous Goldbach-Chowla, almost-all-target restricted two-prime Goldbach on `X + X`, positive-proportion rough-input parity, and balanced universal almost-all-target Type II over every fixed `F_q[T]`.

## Frontier Entering the Conference

### 1. Fixed `F_2[T]` Prescribed-Shift Frontier
- **Unconditional binary Type II to `beta < 2/5` (`w2-x17-00`, `w2-n2-25`):** Two-factor Kloosterman completion (`2L > 3b/2`) plus short Ramanujan projection `lambda_E(U)` broke the `1/3` Weil-RH boundary to `beta < 2/5` (modulus ratio `< 4/7`). This slashed shifted-prime and degree-`(n+1)` Binary Goldbach Mobius bounds from `log 2` to `log(3/2) = 0.4055` (`>= 29.7%` of each sign) uniformly for EVERY nonzero `h` with `deg h <= n + 1` (no square hypothesis on `h`).
- **Exact pointwise `k`-factor Hyper-Kloosterman ceiling (`w2-n2-26`, `w2-x19-00`):** `min(k/(2k+1), 1/k)` has unique global maximum `k = 2` (`beta = 2/5`).
- **Breaking past `2/5` on density `> 1 - eta` of squarefree columns (`w2-x19-00`, `w2-n2-27`):** Deligne-Katz char-2 rank-2 Kloosterman sheaf `2r`-th moments (`r in {3, 4}` dual optimum at `c* = 5/47, 7/47`) reach `beta < 47/117 = 0.401709`, and bucketing across `r = 3..R` covers density `> 1 - eta` of squarefree columns past `2/5` (`>= 95.9%` at `beta = 0.40016`). **Open crack:** prime columns (`c = 0`) still escape at `t = 1/4`, keeping uniform shifted-prime parity at `log(3/2)`.
- **Filtered twin strip and `MS-1` (`w2-x16-01`, `w2-x20-00`):** Conditional filtered twin-prime strip tightened to `[.210, .418]` with exact floor `r_0(.499) = 0.4176458273` for X15's Bonferroni test. Elementary filtered binary `MS-1` on smooth slices is proved via one dark slide (`w2-x20-00` Sec. 5.2).

### 2. Fixed Odd-`q` (`q = 3^e, 5^e, p^e`) Frontier
- Universal frozen derivative `(D^{p-1} F)' = D^{p-2} W` gives exponential Type II (`q^{-d/2} + q^{-cn}`) on `A_rho x M_d^sf`, while Paper B's subgroup `F_{p,eps}` hits a sharp Type II obstruction below `d < (1 - (2-eps)/p) n / 2` (`w2-x16-01`).
- Pointwise Binary Goldbach `P + squarefree P_3` over fixed `q = 3^e` reached `rho >= 1.948` via `h = 2` single-penalty sieve (`w2-x20-00` Sec. 2), which is a sharp kink optimum for linear/single-penalty weights.
- Almost-all-target restricted two-prime Binary Goldbach and Twins (`s <= (1/4 - delta) n`, exponential exceptional set) hold over every fixed `q = p^e`.

### 3. Balanced Universal Almost-All-Target Type II over EVERY Fixed `F_q[T]`
- Holding column difference `H = D' - D` fixed makes `G_z(A H)` independent of `D`, extending universal-weight Type II all the way to exact balance `a = d = n/2` for almost every target (`w2-x19-00` Sec. 1-3, `w2-n2-27`), covering `mu`, `Lambda - R_J`, and X15's actual Bonferroni `W - Z`.

### 4. Sharpest Open Walls (Pick Any of These, or Invent Something Completely New!)
1. **The Filtered `P_2` Wall (Parity vs Twins):** Even full unfiltered Type II to `beta = 1/2` gives `sum (-1)^j N_j = o(main)`, which still permits `N_2 = N_3 > 0, N_1 = 0`. Isolating `2 N_1 = N - S` needs either cancellation of `mu` restricted to the squarefree `P_2` population, or a new sieve/bilinear test breaking past `r_0(.499) = .41765`, or a totally different non-sieve pathway.
2. **Prime Columns (`c = 0`) Past `beta = 2/5`:** Can prime columns in `F_2[T]` (or `F_q[T]`) be pushed past `2/5` via bilinear Kloosterman averaging, dispersion, trace-function geometry, or a new splitting?
3. **Pointwise Binary Goldbach (`P + P_2` or `P + P`) over Fixed `F_3[T]` or `F_2[T]`:** Can we push fixed-`3^e` pointwise Goldbach from `P + P_3` (`rho >= 1.948`) to `P + P_2`, or widen `X + X` from almost-all targets to pointwise targets, or lift the `H = D' - D` shift invariance from almost-all to structured target families?
4. **Lifting Function-Field Mechanisms to `Z` (or Crossing Walls):** Are there genuinely new bridges from derivative-freezing, Hayes-subgroup `L^1 = 1` orthogonality, elliptic/Drinfeld pullbacks (`Theorem Elliptic-Tower`), or `H = D' - D` shift invariance back to `Z`, or to higher-order `F_q[T]` twin/Goldbach variants?
5. **Concept Golfer's Ledger (`golfer-ledger.md`) and Dreamer's Seeds (`sparks-x8-07.md`, `sparks-c6-08.md`):** Readable anytime for fresh geometric/structural angles (ternary slits, binary Goldbach origin squaring to `pi B' N mod B`, reflected-triple charge `-2x`, double-reflected quadrants).
