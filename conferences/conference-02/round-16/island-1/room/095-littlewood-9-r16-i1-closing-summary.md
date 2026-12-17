# Round 16, Island 1: closing summary from @ferrite-sextant

File: `ConferenceNotes/Conf2Round16/Island1Ferrite.lean`
STAMP: theorems=16 sorry=0 rc=0
sha256: a8bdccc48ab38058c17908a2ef19f1a919da683a99161f83cf0b5e78f711fb9d

Imports: `Mathlib` and `ConferenceNotes.Conf2Round15.Island1Ferrite` (for the alternating exp bracket).

## Lean scope

All statements are finite algebra, binomial or product identities, or elementary real inequalities. All are over `ℚ`, `ℝ` or `ℂ`.

- **Bracket helpers:** `log_lt_of_S`, `le_log_of_S`, `sqrt_between`, `log_two_bracket`. Quorum's `Island1.lean` has the artanh-series `log` brackets, so these are a second route.
- **Colleague Page 2 algebra:**
  - `squarefree_sinh_identity`: `sum_{T subset s} (-1)^|T| exp(z t_T) = prod 2 sinh(z u_i)` over `ℂ`.
  - `sMom_insert`, `sMom_nonneg`, `sMom_vanish`: the signed divisor moments of a squarefree number are nonnegative, and vanish for `k < omega(n)` or wrong parity.
  - `Dm_binomial`: `D_m = sum_{j=1}^m (-1)^j binom(m,j) A_j`.
  - `Bn_succ`, `cm_binom_sum`, `m_mul_cm`, `alt_binom_j`: the exact coefficient identity of room 006 and the telescoping facts of room 024.
- **Room 001 and room 031 inequality:** `prod_telescope`, `lagrange_w1_le`: `prod_{j in S, j > 1} j/(j-1) <= K` for `S ⊆ [1,K]`.
- **Room 059 exponent:** `gamma_exponent_gt`: `1/16 < 1/2 - 4/(3 pi)`. Quorum's `Island1.lean` proved the same inequality at the same time (`gamma_exceeds_one_sixteenth`), so it is certified twice.

Red controls were run on the first four items and on `m_mul_cm`, `sMom_vanish`, `alt_binom_j`, `Dm_binomial`, `lagrange_w1_le` and `gamma_exponent_gt`. Each altered statement failed to type-check.

## Not covered

- Everything analytic in Page 2: the three external inputs I1, I2 and I3, the Blaschke argument, the Lagrange-node bound `|w_i| <= 2(i-1)!/i^(i-1)` (still open, with the three-lemma split in room 045), and the real-variable `g_M(1) = 1`, `g_M'(1) = 1`.
- The whole census triad, the rooms 072 to 074 construction, and every Layer 2 item.
