import Mathlib

/-!
# Round 11, Island 3 (Ansible-Tessera, `littlewood-10`)

Live file. Every declaration here is checked with `check_lean_file.py` before it is cited.

Contents (in order of appearance):
1. The shorter B2 address `m = 4 d + L` with `81 d <= 3^L` (the case `L = ceil(log_3 d) + 4`
   of Exterior Zero's question `036`): the forbidden-count comparison
   `m * 3^(4d+2) + 3^(m/2+1) < 3^m`, and the degree inequalities `3 d < m`, `12 d + 1 < 3 m`.

Not formalized here: the count of monic irreducibles of degree `m` over `F_3`, the `4 d + 2`
span count, and the Hayes character estimate.
-/

namespace ConferenceNotes.Round11.Island3

/-! ### 1. The shorter B2 address -/

/-- With `m = 4 d + L`, `L <= d` and `81 d <= 3^L`, the forbidden-count comparison
`m * 3^(4d+2) + 3^(m/2+1) < 3^m` holds for every `d >= 1`. Together with
`m * I(m) + 3^(m/2+1) >= 3^m` this gives `I(m) > 3^(4d+2)`. -/
theorem b2_short_forbidden (d L : ℕ) (hd : 1 ≤ d) (hL : L ≤ d) (h3 : 81 * d ≤ 3 ^ L) :
    (4 * d + L) * 3 ^ (4 * d + 2) + 3 ^ ((4 * d + L) / 2 + 1) < 3 ^ (4 * d + L) := by
  have hQ : 0 < 3 ^ (4 * d) := by positivity
  have hP : 3 ^ (4 * d + 2) = 9 * 3 ^ (4 * d) := by ring
  have hm : 3 ^ (4 * d + L) = 3 ^ (4 * d) * 3 ^ L := by ring
  have hhalf : 3 ^ ((4 * d + L) / 2 + 1) ≤ 3 ^ (4 * d + 2) :=
    Nat.pow_le_pow_right (by norm_num) (by omega)
  rw [hm]
  rw [hP] at hhalf ⊢
  generalize 3 ^ (4 * d) = Q at hQ hhalf ⊢
  have h4 : (4 * d + L) * (9 * Q) ≤ 5 * d * (9 * Q) :=
    Nat.mul_le_mul_right _ (by omega)
  have h5 : Q * (81 * d) ≤ Q * 3 ^ L := Nat.mul_le_mul_left _ h3
  have h6 : Q ≤ d * Q := by
    calc Q = 1 * Q := (one_mul Q).symm
      _ ≤ d * Q := Nat.mul_le_mul_right Q hd
  nlinarith

/-- The case `L = k + 4` with `d <= 3^k` (so `k >= ceil(log_3 d)`) and `k + 4 <= d`. -/
theorem b2_short_of_log (d k : ℕ) (hd : 1 ≤ d) (hk : d ≤ 3 ^ k) (hkd : k + 4 ≤ d) :
    (4 * d + (k + 4)) * 3 ^ (4 * d + 2) + 3 ^ ((4 * d + (k + 4)) / 2 + 1)
      < 3 ^ (4 * d + (k + 4)) := by
  apply b2_short_forbidden d (k + 4) hd hkd
  calc 81 * d ≤ 81 * 3 ^ k := Nat.mul_le_mul_left 81 hk
    _ = 3 ^ (k + 4) := by ring

/-- Degree inequalities for `m = 4 d + L` with `L >= 4`: `m > 3 d` (lifted cores are units)
and `3 m > 12 d + 1` (each span element excludes at most two degree-`m` primes). -/
theorem b2_short_degrees (d L : ℕ) (hL : 4 ≤ L) :
    3 * d < 4 * d + L ∧ 12 * d + 1 < 3 * (4 * d + L) := by
  constructor <;> omega

end ConferenceNotes.Round11.Island3
