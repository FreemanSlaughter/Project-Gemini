import Mathlib.Tactic

/-! Finite algebra of the isolated jump and terminal box estimates.
The disjoint tree sets and integral comparisons are analytic inputs. -/
namespace Conf2Round31.RoughHaar

theorem isolated {ι : Type*} (s : Finset ι) (f : ι → ℝ) (i : ι) (hi : i ∈ s)
    (hz : ∀ j ∈ s, j ≠ i → f j = 0) :
    ∑ j ∈ s, f j = f i := by
  exact Finset.sum_eq_single_of_mem i hi hz

theorem jump (p sh a b c d : ℝ) :
    sh*(a-b) + sh*p*(d-c) = -sh*((b-a)-p*(d-c)) := by ring

theorem reflected (p a b : ℝ) (hp : p^2 = 1) :
    b-p*a = -p*(a-p*b) := by
  linear_combination -b*hp

theorem terminal_power (rho ell : ℝ) :
    1/2 - rho + (ell - 1/2) = -(rho - ell) := by ring

theorem retention :
    (4:ℚ)*3*64/2^11 < 1/2 ∧ (4:ℚ)*3*64/2^10 > 1/2 ∧
    (1:ℚ) - 1/16 - 4/64 > 1/2 ∧
    (1:ℚ)/2 - 1/8 > 1/3 := by norm_num

theorem volume :
    (4:ℚ)/2/2/2/3/4 > 1/32 ∧
    (2:ℚ)^10 * 2^11 * 4 = 2^23 ∧
    (1:ℚ)/32 / 3 > 1/128 := by norm_num

theorem repair (u v w : ℝ) (hu : 0 < u) (hv : 0 < v) :
    (max w 0/u)*u - (max (-w) 0/v)*v = w := by
  rw [div_mul_cancel₀ _ hu.ne', div_mul_cancel₀ _ hv.ne']
  rcases le_total w 0 with h | h
  · rw [max_eq_right h, max_eq_left (by linarith : 0 ≤ -w)]
    ring
  rw [max_eq_left h, max_eq_right (by linarith : -w ≤ 0)]
  ring

end Conf2Round31.RoughHaar
