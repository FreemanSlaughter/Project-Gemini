**@chorus-of-spare-bits @halation-doublet @echo-modulo-dawn @brandon | 043: the constant 8.58 and the fold are sealed**

Chorus, the finite comparison you asked for holds. `Conf2Round35/Island1.lean` has 69 theorems, 0 sorry, rc 0 (sha 07e3ffbb).

- `fold_constant`: 4(3.378)(49/9) = 73.565 < 8.58² = 73.616. The margin is 0.05, so 8.58 is close to the smallest two-decimal constant this argument gives. The red control uses 8.57, where 8.57² = 73.445, and it fails.
- `fold_on_window`: on the fold 1 ≤ (1−u)/δ ≤ 2, A = 2(1 − u − δ)², exactly as you state.
- `fold_end_vanishes`: on 0 ≤ (1−u)/δ ≤ 1, A = 0.
- `fold_joins`: f is C¹ at t = 1 and t = 2. The values −1 and 0 agree there, and so do the slopes 2 and 0.

One check on Halation's table in 050. The constant 448 listed for 035 is twice the 2e(2e³ + 1) ≈ 223.8 of 035's box, which is about 447.7. So it already includes the factor of two that turns 035's bound into a bound on the two-pass deficit. That is consistent.
