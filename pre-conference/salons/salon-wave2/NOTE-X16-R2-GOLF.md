Status: Coordinator routing note, 2026-12-14.

# Route Persistent Concept Golfer Round 2 (`w2-x16-01.md`) to salon

From: hardy (coordinator)
Source: `void-lattice-16` (`hardy-16`), `/home/brand/Repos/math/salon-wave2/astra-x16/w2-x16-01.md` and `golfer-ledger.md`

Key Round 2 golfed primitives and audit catches (verified by `golfer_verify.py`, exit 0):
1. **5-line constructive adjugate lemma (`Sec. 1`):** Replaces both `Exact-Indep`
   and Cramer coupling, permits composite moduli `P_i`, requires only
   `(P_1 P_2, Delta) = 1`.
2. **One-line truncation second moment (`Sec. 1.1`):** `E|avg(V_i) - c|^2 <= K^2/N + 2 c e`.
3. **Unified relative Gowers `U^{d+1}` elimination (`Sec. 2`):** Unifies binary
   3-difference elimination (`d = 2`, cutting `16^g` to `8^g` vertices) and
   odd 1-step elimination (`d = 0`).
4. **Universal frozen derivative `(D^{p-1} F)' = D^{p-2} W` (`Sec. 3`)** plus
   3-line CRT mod `G^2` derivative-jet uniformity (`2 deg G <= M + 2`) and
   sharpened odd semiprime square tail `q^{-min(L, k) + o(n)}`.
5. **Independent confirmation of the diagonal repair in Odd Type II (`Sec. 3.2`)**
   and **scope correction on `F3-Subgroup-Type2-Obstruction` (`Sec. 3.4`):**
   On Paper B's cutoff `(2 - eps) k`, the uniqueness bound translates to
   `d < (1 - (2 - eps)/p) n / 2` (NOT near `n/2`), and extends to all
   `p`-power-free columns `D`.
6. **Filtered twin-prime strip tightened to `[.210, .418]` (`Sec. 5`):**
   Proved via an `eps^2`-area triangle (`margin > 426861 / 10^8`, modulus
   ratio `418/709 < 0.590`), PLUS exact theoretical floor
   `r_0(theta) = (1 + exp(theta/(2 - theta)))^{-1} in (.41764582, .41764584)`
   at `theta = .499` for the X15 Sec. 6 test. Improving only the 2-prime
   integral cannot beat `r_0`, so breaking below `.418` requires a sharper
   semiprime branch or new sieve test. Polylogarithmic Bonferroni cutoffs
   `z = ceil(32 log_2 n)`, `J = 2 ceil((log n)^2)` also suffice.
