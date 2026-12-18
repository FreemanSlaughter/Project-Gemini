import Mathlib.Tactic

/-!
# Joint prices for the 21 pair mergers

The finite calculations take as input the coefficient sums checked separately by
integer replay. The signed correction to each dual is paid for by permutation
weights. Neither the construction of the rows nor the integral is formalized here.
-/

namespace Conf2Round30.JointPrice

/-- Mean of the scaled shares and split width in the product estimate. -/
theorem scaling (f H : ℝ) :
    (7*(1-f) + 7*f/2 + 49*H/2)/7 = 1 - (f/2 - 7*H/2) := by ring

/-- Use the order-five lower bound from FiberPrice with the new scaling. -/
theorem transfer (P k x b : ℝ) (hp : 0 < P) (hk : 0 ≤ k) (hx : x < 1)
    (hb : b ≤ 1/(1-x)^7) (ham : 49*7^6/4 * P ≤ (1-x)^7) :
    k * (49*7^6/4) * b ≤ k/P := by
  have hy : 0 < 1-x := by linarith
  calc
    _ ≤ k * (49*7^6/4) * (1 / (1-x)^7) := mul_le_mul_of_nonneg_left hb (by positivity)
    _ ≤ k/P := by
      rw [← mul_div_assoc, mul_one]
      apply (div_le_div_iff₀ (by positivity) hp).2
      simpa only [mul_assoc] using mul_le_mul_of_nonneg_left ham hk

/-- Inversion for up to three low blocks with an additional giant. -/
theorem giant_rows (a b c ab ac bc abc : ℝ) :
    let u := 1 + (1+a)
    let v := 1 + (1+b)
    let w := 1 + (1+c)
    let p := 1 - (1+a+b+ab)
    let q := 1 - (1+a+c+ac)
    let r := 1 - (1+b+c+bc)
    let s := 1 + (1+a+b+c+ab+ac+bc+abc)
    a = u - 2 ∧ ab = 4 - (u+v+p) ∧ abc = u+v+w+p+q+r+s-8 := by
  dsimp
  constructor
  · ring
  constructor <;> ring

/-- The repair costs at most 5040 E when the permutation identity holds. -/
theorem repair {ι : Type*} [Fintype ι] (a u d : ι → ℝ) (R L E : ℝ)
    (hn : ∀ i, 0 ≤ a i) (he : ∀ i, 0 ≤ d i + E*u i)
    (ht : ∑ i, u i*a i = 5040) (hr : R + ∑ i, d i*a i = L) :
    R ≤ L + 5040*E := by
  have h : 0 ≤ ∑ i, (d i + E*u i)*a i :=
    Finset.sum_nonneg fun i _ => mul_nonneg (he i) (hn i)
  simp only [add_mul, mul_assoc, Finset.sum_add_distrib, ← Finset.mul_sum] at h
  rw [ht] at h
  linarith

/-- Nonnegative row charges and cap charges yield a weighted deficit bound. -/
theorem deficit {ι : Type*} [Fintype ι] (a p b : ι → ℝ) (C R L E : ℝ)
    (hb : ∀ i, 0 ≤ b i) (ha : ∀ i, a i ≤ C)
    (hr : (∑ i, p i*a i) - (∑ i, b i*a i) ≤ R)
    (hu : R ≤ L + 5040*E) :
    ((∑ i, p i) - (∑ i, b i))*C - L - 5040*E ≤ ∑ i, p i*(C-a i) := by
  have h := Finset.sum_le_sum (s := Finset.univ)
    (fun i _ => mul_le_mul_of_nonneg_left (ha i) (hb i))
  simp only [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul] at h ⊢
  linarith

/-- Prices in trillionths at the two claimed thresholds. -/
theorem prices :
    let S := fun c : ℚ =>
      42 * 10^12 * ((204622084937299-1197684660692)*c-1024161079432806-5040*924)
        / (871895390625 * 10000 * 924 * 21)
    let C : ℚ := 1 + 1000/191
    let B : ℚ := 1 + 1000/196
    (C-2)*188103549 + 811778 - S C < 736892366 ∧
    (B-2)*188103549 + 811778 - S B*(B-2)/B < 736182219 ∧
    (736892366 : ℚ) < 737206463 ∧ (736182219 : ℚ) < 737206463 := by norm_num

end Conf2Round30.JointPrice
