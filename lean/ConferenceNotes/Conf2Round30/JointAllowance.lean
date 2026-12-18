import Mathlib

/-!
# Band allowances for discrete odd modes

The low-length cell and moment estimates and the sample enclosures are external.
The reciprocal inequality controls the geometric remainder on the giant cell.
The budget theorems use units of one hundred-millionth for all charges.
-/

namespace Conf2Round30.JointAllowance

/-- Truncate the reciprocal on the giant cell with an explicit positive remainder. -/
theorem reciprocal (y : ℝ) (hy : 0 ≤ y) (hu : y ≤ 1) (n : ℕ) :
    1 / (1 + y) ≤ (∑ j ∈ Finset.range n, ((1-y)/2)^j) / 2 + ((1-y)/2)^n := by
  let t := (1-y)/2
  have ht : 0 ≤ t := by unfold t; linarith
  have hg := geom_sum_mul t n
  change 1 / (1+y) ≤ (∑ j ∈ Finset.range n, t^j) / 2 + t^n
  apply (div_le_iff₀ (by linarith : 0 < 1+y)).mpr
  have he : 1+y = 2*(1-t) := by unfold t; ring
  rw [he]
  have hty : t^n * (1-2*t) ≥ 0 :=
    mul_nonneg (pow_nonneg ht _) (by unfold t; linarith)
  linarith only [hg, hty]

/-- Outward rounding of the endpoints survives one affine interpolation step. -/
theorem interpolation (a b A B t : ℝ) (ha : a ≤ A) (hb : b ≤ B)
    (ht : 0 ≤ t) (hu : t ≤ 1) :
    (1-t)*a + t*b ≤ (1-t)*A + t*B :=
  add_le_add (mul_le_mul_of_nonneg_left ha (sub_nonneg.mpr hu))
    (mul_le_mul_of_nonneg_left hb ht)

/-- An upper endpoint for the signed tail follows by subtracting three lower endpoints. -/
theorem signed_tail (E G x y e g a b : ℝ) (he : E ≤ e) (hg : g ≤ G)
    (hx : a ≤ x) (hy : b ≤ y) : E-G-x-y ≤ e-g-a-b := by
  linarith

/-- A strict remaining budget forces positive prime mass under the projected inequality. -/
theorem positivity (E G L B T a M : ℝ) (hg : 0 ≤ G)
    (h : M * (L + (B+T)/2) < E) (hp : E ≤ G*a + M * (L + (B+T)/2)) : 0 < a := by
  by_contra! hneg
  linarith [mul_nonpos_of_nonneg_of_nonpos hg hneg]

/-- The signed moment of order 2 for 4 modes. -/
theorem moment_4_2 :
    (19*1^2 - 21*3^2 + 4*5^2 - 2*7^2 : ℤ) = -168 := by
  norm_num

/-- The signed moment of order 4 for 4 modes. -/
theorem moment_4_4 :
    (19*1^4 - 21*3^4 + 4*5^4 - 2*7^4 : ℤ) = -3984 := by
  norm_num

/-- The abs moment of order 6 for 4 modes. -/
theorem moment_4_6 :
    (19*1^6 + 21*3^6 + 4*5^6 + 2*7^6 : ℤ) = 313126 := by
  norm_num

/-- Laplace transfer with 4 modes, in ordinary units. -/
theorem far_4 :
    (199987/20000000 : ℝ) * (125/1001) *
      (168 + 3984/144000000 + 313126/(144000000*(144000000-49))) ≤
      20977661/10^8 := by
  norm_num

/-- The low-length and signed upper price for 4 modes. -/
theorem price_4 :
    (2776801837 - 2404163056 - 642230058 - (-337048853) : ℝ) = 67457576 ∧
    (687068645 + 205595821 + 67457576/2 : ℝ) = 926393254 := by
  norm_num

/-- The band limit for 4 modes works, and increasing it by one tick fails. -/
theorem threshold_4 :
    (223/100 : ℝ) * (926393254 + (120695970+20977661+495945095)/2) < 2776801836 ∧
    (2776801836 : ℝ) < 223/100 * (926393254 + (120695970+20977661+495945096)/2) := by
  norm_num

/-- The signed moment of order 2 for 6 modes. -/
theorem moment_6_2 :
    (51*1^2 - 59*3^2 + 19*5^2 - 13*7^2 + 4*9^2 - 2*11^2 : ℤ) = -560 := by
  norm_num

/-- The signed moment of order 4 for 6 modes. -/
theorem moment_6_4 :
    (51*1^4 - 59*3^4 + 19*5^4 - 13*7^4 + 4*9^4 - 2*11^4 : ℤ) = -27104 := by
  norm_num

/-- The abs moment of order 6 for 6 modes. -/
theorem moment_6_6 :
    (51*1^6 + 59*3^6 + 19*5^6 + 13*7^6 + 4*9^6 + 2*11^6 : ℤ) = 7538260 := by
  norm_num

/-- Laplace transfer with 6 modes, in ordinary units. -/
theorem far_6 :
    (199987/20000000 : ℝ) * (125/1001) *
      (560 + 27104/144000000 + 7538260/(144000000*(144000000-121))) ≤
      69925548/10^8 := by
  norm_num

/-- The low-length and signed upper price for 6 modes. -/
theorem price_6 :
    (6442180261 - 5939696961 - 1066299283 - (-662670487) : ℝ) = 98854504 ∧
    (1158858145 + 546345841 + 98854504/2 : ℝ) = 1754631238 := by
  norm_num

/-- The band limit for 6 modes works, and increasing it by one tick fails. -/
theorem threshold_6 :
    (235/100 : ℝ) * (1754631238 + (402332393+69925548+1501186187)/2) < 6442180260 ∧
    (6442180260 : ℝ) < 235/100 * (1754631238 + (402332393+69925548+1501186188)/2) := by
  norm_num

/-- The signed moment of order 2 for 8 modes. -/
theorem moment_8_2 :
    (62*1^2 - 56*3^2 - 4*5^2 + 2*7^2 - 2*9^2 - 3*11^2 +
      2*13^2 - 1*15^2 : ℤ) = -856 := by
  norm_num

/-- The signed moment of order 4 for 8 modes. -/
theorem moment_8_4 :
    (62*1^4 - 56*3^4 - 4*5^4 + 2*7^4 - 2*9^4 - 3*11^4 +
      2*13^4 - 1*15^4 : ℤ) = -52720 := by
  norm_num

/-- The abs moment of order 6 for 8 modes. -/
theorem moment_8_6 :
    (62*1^6 + 56*3^6 + 4*5^6 + 2*7^6 + 2*9^6 + 3*11^6 +
      2*13^6 + 1*15^6 : ℤ) = 27760492 := by
  norm_num

/-- Laplace transfer with 8 modes, in ordinary units. -/
theorem far_8 :
    (199987/20000000 : ℝ) * (125/1001) *
      (856 + 52720/144000000 + 27760492/(144000000*(144000000-225))) ≤
      106886205/10^8 := by
  norm_num

/-- The low-length and signed upper price for 8 modes. -/
theorem price_8 :
    (8996837950 - 8626702730 - 1406093987 - (-1044520957) : ℝ) = 8562190 ∧
    (1603762721 + 740071762 + 8562190/2 : ℝ) = 2348115578 := by
  norm_num

/-- The band limit for 8 modes works, and increasing it by one tick fails. -/
theorem threshold_8 :
    (237/100 : ℝ) * (2348115578 + (615004444+106886205+2174146506)/2) < 8996837949 ∧
    (8996837949 : ℝ) < 237/100 * (2348115578 + (615004444+106886205+2174146507)/2) := by
  norm_num

#print axioms reciprocal
#print axioms interpolation
#print axioms signed_tail
#print axioms positivity
#print axioms moment_4_2
#print axioms moment_4_4
#print axioms moment_4_6
#print axioms far_4
#print axioms price_4
#print axioms threshold_4
#print axioms moment_6_2
#print axioms moment_6_4
#print axioms moment_6_6
#print axioms far_6
#print axioms price_6
#print axioms threshold_6
#print axioms moment_8_2
#print axioms moment_8_4
#print axioms moment_8_6
#print axioms far_8
#print axioms price_8
#print axioms threshold_8

end Conf2Round30.JointAllowance
