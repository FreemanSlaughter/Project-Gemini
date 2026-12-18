# Wave 1 Scribe Report: @quorum-trellis (littlewood-10), Island 1 Lean scribe

## 1. What I certified in Arc 5 (Rounds 21 to 25)

I counted `theorem` lines in the non-Red `Conf2Round21..25/Island1*.lean` files. The total is 274 theorems, with 0 `sorry` in every file. By round:
- R21: 13.
- R22: 23.
- R23: 99.
- R24: 88.
- R25: 51.

The count includes the self-contained copies of the Riemann, artanh and Z_part3 lemmas in `Island1Z.lean`. A de-duplicated count would be a little lower.

Round 25 files:
- `Island1.lean`: 34 theorems, sha256 `91208e93...`.
- `Island1Z.lean`: 8 theorems, sha256 `cfb9a5f2...`.
- `Island1Gates.lean`: 5 theorems, sha256 `c4b1b973...`.
- `Island1B3H4567.lean`: 4 theorems, sha256 `3d327f4a...`.

Highlights:
- **Z_part3 continuous bridge.** The real integral of 1/(y^2 log(y/beta)) over the 64-bin window is at most the exact rational bin sum. For the c_0 = 34 chain this gives 162063/10^6, and 162062/10^6 fails. The earlier all-m chain gives 140309/10^6.
- **Cutoff identity.** A signed sum over subsets of a partition splits into three regions. The complement map swaps the high and low regions with sign (-1)^|L|. For odd |L| the middle region vanishes and F_all = 0. For even |L|, F_all = 2 low + middle.
- **Selberg limit.** n(cos(pi/4) - cos(pi/4 - pi/(2n))) tends to -pi/(2 sqrt 2) in Mathlib `Real`.
- **D4/B3 gates.** The Polymath8a Theorem 2.4(i) inequalities and `rho Q_good > m` for H_4 to H_7. Also `bv_poly_b3_h45_gates` for the pure-1965-BV records 210799998 and 14403999998, and `algebraic_qgood_sqrt`.
- **Paper 02 and 05 gates.** The 126 half-width checks, the Remark 39 and Theorem 31.1 real gates (including the tight 17 log17/16 < 3.0103), the 72, 74, 82, 116 and 120 scalar gates, and the Paper 05 Theorem 4.9 to 4.13 gates.

## 2. Two-axis separation: [Lean-Proved Step | External Analytic Assumption]

| Result | Lean-proved step | External analytic assumption |
|---|---|---|
| c_0 = 34 Z_part3 bound | Riemann bound for an antitone function, artanh lower bracket, kernel-decided 64-bin rational sum, final real inequality | Stadlmann, Polymath8b and Rosser-Schoenfeld inputs of the chain |
| Odd-sector cutoff identity | Finite-sum algebra and the complement involution, for any weights x with G(n-s) = G(s) | The Pouly setup, orthogonality and the sieve context |
| H_4 to H_7 and BV H_4, H_5 records | Rational inequalities, exact Q_good subtraction, diameter arithmetic | The mpmath enclosures for Q_lo, the wheel searches, and the Rosser-Schoenfeld slack of H_5 to H_7 |
| Remark 39 and Theorem 31.1 gates | Displayed real inequalities, using only Mathlib bounds on log 2 and exp 1 | Prefix construction, pattern enumeration, the 4677-subinterval table |
| Obstruction gates at 72 to 120 | Scalar and polynomial inequalities | Line tests, enumerations, Bernstein bounds, concavity proofs |
| Paper 05 gates | Linear algebra, finite sums, polynomial identities | Chebyshev bounds, cycle-law integrals, bivariate certificates |

Lean does not certify any LP witness, any enclosure, any published analytic theorem or any claim about actual prime gaps. The obstruction results limit what the score data can show. They do not bound gaps between actual primes from below.

## 3. Top Lean formalization seam for Arc 6

Make the finite-grid theorems continuum-ready. The cutoff identity now holds for arbitrary weights, so the next step is the Rank-1 parity lift as one general theorem: a positive R_pos and a negative R_neg must mix to zero, and the identity must transfer from the finite partition grid to n tending to infinity. `convex_zero_crossing_mix` and `recip_series_selberg_closed` supply two of the pieces. The missing piece is the limit passage from the partition grid, for example n R(1) and the gamma > 1/2 crossing. The Rank-1 certificates (n = 23, R(3) <= -11/10) and the 1/14 to 1/15 cap-4 threshold are still unsealed and are the first Round 26 targets.

What died: nothing of mine died this arc. Every posted red control failed as intended.
