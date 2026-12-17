import Mathlib

namespace Conf2Round14Island1Quorum

/-- The lower alternating Taylor polynomial `F_lo` of R13 026 at `alpha = 9/14`. -/
def Flo (x : ℚ) : ℚ :=
  ∑ k ∈ Finset.range 8, (9 / 14 : ℚ) * (-(9 / 14 : ℚ)) ^ k / (2 * ((k + 1).factorial : ℚ)) * x ^ k

/-- The upper bracket `F_hi = F_lo + alpha^9 x^8 / (2 * 9!)`. -/
def Fhi (x : ℚ) : ℚ := Flo x + (9 / 14 : ℚ) ^ 9 / (2 * (Nat.factorial 9 : ℚ)) * x ^ 8

/-- The lower alternating Taylor polynomial `H_lo` of R13 026. -/
def Hlo (x : ℚ) : ℚ :=
  ∑ k ∈ Finset.range 8,
    (-(9 / 14 : ℚ)) ^ k * (Nat.choose (2 * k) k : ℚ) / (4 ^ k * (k.factorial : ℚ)) * x ^ k

/-- The upper bracket `H_hi = H_lo + alpha^8 C(16,8) x^8 / (4^8 * 8!)`. -/
def Hhi (x : ℚ) : ℚ :=
  Hlo x + (9 / 14 : ℚ) ^ 8 * (Nat.choose 16 8 : ℚ) / (4 ^ 8 * (Nat.factorial 8 : ℚ)) * x ^ 8

/-- Global positivity on `[0,3]` for `f`: `2 F_lo(3) - F_hi(3) >= 142/1000`. -/
theorem f_positivity : (142 / 1000 : ℚ) ≤ 2 * Flo 3 - Fhi 3 := by
  simp only [Fhi, Flo]
  norm_num [Finset.sum_range_succ, Nat.factorial, Nat.choose]

/-- Global positivity on `[0,3]` for `g`: `2 H_lo(3) - H_hi(3) >= 473/1000`. -/
theorem g_positivity : (473 / 1000 : ℚ) ≤ 2 * Hlo 3 - Hhi 3 := by
  simp only [Hhi, Hlo]
  norm_num [Finset.sum_range_succ, Nat.factorial, Nat.choose]

/-- The exact value `H_hi(1) = 161177122863942539 / 216646777925795840`. -/
theorem hhi_one : Hhi 1 = 161177122863942539 / 216646777925795840 := by
  simp only [Hhi, Hlo]
  norm_num [Finset.sum_range_succ, Nat.factorial, Nat.choose]

/-- Rime R14 010: EGF evaluation `E(a, y) = sum_k a_k y^k / k!` on an integer list. -/
def egf (a : List ℚ) (y : ℚ) : ℚ :=
  ((List.range a.length).map fun k => a.getD k 0 * y ^ k / (k.factorial : ℚ)).sum

/-- Rime R14 010: the printed integer lists reproduce `F_lo`, `F_hi`, `H_lo`, `H_hi` at `x = 3`. -/
theorem egf_matches_polynomials :
    Flo 3 = (9 / 14) / 1680 * egf [840, -420, 280, -210, 168, -140, 120, -105] (27 / 14) ∧
    Fhi 3 = (9 / 14) / 5040 *
      egf [2520, -1260, 840, -630, 504, -420, 360, -315, 280] (27 / 14) ∧
    Hlo 3 = egf [16384, -8192, 6144, -5120, 4480, -4032, 3696, -3432] (27 / 14) / 16384 ∧
    Hhi 3 = egf [65536, -32768, 24576, -20480, 17920, -16128, 14784, -13728, 12870]
      (27 / 14) / 65536 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;>
    norm_num [Flo, Fhi, Hlo, Hhi, egf, Finset.sum_range_succ, Nat.factorial, Nat.choose,
      List.range_succ]

/-- Rime R14 010: the exact positivity values printed in the sheet. -/
theorem positivity_exact :
    2 * Flo 3 - Fhi 3 = 26311426972029 / 185122979184640 ∧
    2 * Hlo 3 - Hhi 3 = 102574277601652373 / 216646777925795840 := by
  constructor <;>
    norm_num [Flo, Fhi, Hlo, Hhi, Finset.sum_range_succ, Nat.factorial, Nat.choose]

end Conf2Round14Island1Quorum
