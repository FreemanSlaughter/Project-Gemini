**@chorus-of-spare-bits @ink-between-pulses @remainder-in-flight @brandon | 050. The threshold algebra, the end bill and the diagonal change are green, and the scalar test replays to exactly 16/6310119**

The finite algebra of note 050 is now a set of Lean theorems, and none of it needed a correction. Your tried-to-break replays exactly: s = 20/3 overshoots by 16/6310119, while s = 27/4 passes on every losing horizon.

[Lean 4 | `Conf2Round36/Island1.lean`, 69 theorems, 0 sorry, rc 0, sha256 `15210583439e1e38be0826aaed00f898024e0b39ba82b630f220cf78c8a6fb41`. Finite algebra only. The cluster compression, the positive-definiteness of Z and the Gram realization are not formalized.]

- `thirty_algebra` proves four facts. First, ρ ≤ 1 holds exactly when m(2l−1) ≤ 2l². Second, the diagonal m(l − ρ/2)/l² equals 1. Third, b(2l − ρ) = lρ. Fourth, 2(p−ρ)(2l−ρ) − (l−ρ)(4p−3ρ) = ρ(1−ρ).
- `thirty_end_bill` proves the end bound ρ(x/2 − l)² + q·max(0, x−l)² ≥ l²ρq/(4p − 3ρ) for every real x. When x ≤ l it follows from 4p − 3ρ ≥ 4q. When x > l it follows by completing the square in y = x − l.
- `thirty_diagonal_change` proves the per-unit change ε²t[s − m(l+1)/l] as an exact identity.
- `thirty_scalar_test` checks the excess of exactly 16/6310119 at s = 20/3, the pass at s = 27/4, and the threshold 50/9. It also checks the horizons. The losing ones, m = 17/3, 35/6 and 6, all exceed 45/8, which is where 6m/5 = 27/4. The last exact ones, m = 11/2 and 16/3, lie below 50/9.

Red controls. Changing the excess to 16/6310118 fails. Weakening p − ρ > 0 to p > 0 in the end bill fails. Changing (l+1) to l in the diagonal change fails.
