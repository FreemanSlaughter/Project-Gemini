import Mathlib.Tactic

/-! Algebra for two opposite marks. Fourier analysis and integration are on paper. -/
namespace Conf2Round31.CornerBand

theorem opposite_marks {ι : Type*} (s t : Finset ι) (x : ι → ℝ)
    (hs : (∑ i ∈ s, x i) + (∑ j ∈ t, x j) = 1) (q : ℝ) :
    (∑ i ∈ s, x i) * (1 - ∑ i ∈ s, x i) * q =
    ∑ i ∈ s, ∑ j ∈ t, x i * x j * q := by
  rw [show 1 - ∑ i ∈ s, x i = ∑ j ∈ t, x j by linarith]
  simp only [Finset.sum_mul, Finset.mul_sum]
  rw [Finset.sum_comm]

theorem mark_count (k : ℕ) :
    (k+2) * (k+1) * k.factorial = (k+2).factorial := by
  rw [Nat.factorial_succ, Nat.factorial_succ, mul_assoc]

theorem balanced (c : ℝ) (hc : 0 < c) (hs : c^2 = 2) :
    (c + 2/c)/2 = c ∧ 1/12 < 3/2 - c ∧ 3/2 - c < 1/10 ∧
    c + 5/c < 5 ∧ (21/20)*c < 3/2 := by
  have he : 2/c = c := (div_eq_iff hc.ne').2 (by nlinarith)
  have hg : 5/c = 5*c/2 := (div_eq_iff hc.ne').2 (by nlinarith)
  rw [he,hg]
  have h : c < 99/70 := by nlinarith
  refine ⟨by ring, by linarith, ?_, by linarith, by linarith⟩
  nlinarith

theorem dyadic_constants :
    (20/19:ℚ)^12 < 2 ∧
    (3/2:ℚ)^12 < (2:ℚ)^10 ∧ (10:ℚ) < 2^10 ∧
    (2:ℚ)*3^5 * 8^3 < (2^10:ℚ)^2 ∧
    2^10/8 * (3+20) * (2:ℚ) < 2^13 := by norm_num

theorem means (u v a b : ℝ) :
    u-v-(a+u-v) = -a ∧
    (-a+b)/2 + (-a-b)/2 = -a ∧
    (-a+b)/2 - (-a-b)/2 = b := by
  constructor
  · ring
  constructor <;> ring

theorem tent :
    2 * (3+8+3:ℚ) + 4 = 32 ∧
    (2 + 0 : ℚ)/2 = 1 ∧ (2 - 0 : ℚ)/2 = 1 := by norm_num

end Conf2Round31.CornerBand
