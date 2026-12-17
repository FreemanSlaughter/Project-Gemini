import Mathlib

namespace Conf2Round17Island1Quorum

open Equiv

/-- Number of cycles of a permutation of `Fin 4`, counting fixed points. -/
def cyc (σ : Perm (Fin 4)) : ℕ :=
  σ.cycleType.card + (Finset.univ.filter (fun x => σ x = x)).card

/-- Row group of the 2 by 2 square: permutations that keep `x / 2`. -/
def inRow (σ : Perm (Fin 4)) : Bool := decide (∀ x, (σ x).val / 2 = x.val / 2)

/-- Column group of the 2 by 2 square: permutations that keep `x % 2`. -/
def inCol (σ : Perm (Fin 4)) : Bool := decide (∀ x, (σ x).val % 2 = x.val % 2)

/-- Signed count of pairs `(R, C)` whose product has `k` cycles. -/
def Pcoef (k : ℕ) : ℤ :=
  ∑ R : Perm (Fin 4), ∑ C : Perm (Fin 4),
    if inRow R && inCol C && cyc (R * C) = k then ((Perm.sign C : ℤˣ) : ℤ) else 0

set_option maxRecDepth 200000 in
/-- Example `m = 2` of the Gaussian determinant identity of R17 note 003:
`sum sgn C z^cycles(RC) = z^4 - z^2`. -/
theorem P2_coefficients :
    Pcoef 4 = 1 ∧ Pcoef 2 = -1 ∧ Pcoef 0 = 0 ∧ Pcoef 1 = 0 ∧ Pcoef 3 = 0 := by
  unfold Pcoef cyc inRow inCol
  decide

/-- Add two coefficient lists, lowest degree first. -/
def padd : List ℤ → List ℤ → List ℤ
  | [], b => b
  | a, [] => a
  | x :: a, y :: b => (x + y) :: padd a b

/-- Multiply two coefficient lists, lowest degree first. -/
def pmul : List ℤ → List ℤ → List ℤ
  | [], _ => []
  | x :: a, b => padd (b.map (fun y => x * y)) (0 :: pmul a b)

/-- The `n`-th power of a coefficient list. -/
def ppow (a : List ℤ) : ℕ → List ℤ
  | 0 => [1]
  | n + 1 => pmul a (ppow a n)

/-- The content polynomial of R17 note 005 in `u = z^2`:
`u^6 * prod_{j=1}^{11} (u - j^2)^(12 - j)`. -/
def content : List ℤ :=
  (List.range 11).foldl (fun (acc : List ℤ) (i : ℕ) => pmul acc (ppow [-(((i : ℤ) + 1) ^ 2), 1] (11 - i)))
    (ppow [0, 1] 6)

set_option maxRecDepth 200000 in
/-- Room 005: the content polynomial has degree 72, its coefficients through `u^50`
(that is `z^100`) sum to `741430683844003658969325541494943719968579400`, and all
coefficients sum to zero because of the factor `(u - 1)^11`. -/
theorem content_truncated_sum :
    content.length = 73 ∧
    ((content.take 51).sum = 741430683844003658969325541494943719968579400) ∧
    content.sum = 0 := by
  decide +kernel

/-- Rime R17 020, item 1: the Polya potential stays above `56/125` on `[0,1]`. -/
theorem polya_potential_lower (y : ℝ) (h0 : 0 ≤ y) (h1 : y ≤ 1) :
    56 / 125 ≤ 3 * (549 - 195 * y + 31 * y ^ 2 - y ^ 3) / (5 * (9 - y) ^ 3) := by
  have hp : 0 < 5 * (9 - y) ^ 3 := by
    have : 0 < 9 - y := by linarith
    positivity
  rw [le_div_iff₀ hp]
  have h2 : 0 ≤ y ^ 2 := sq_nonneg y
  have h3 : 0 ≤ y ^ 3 := pow_nonneg h0 3
  nlinarith [mul_nonneg h0 (sub_nonneg.2 h1), mul_nonneg h2 (sub_nonneg.2 h1),
    mul_nonneg h3 (sub_nonneg.2 h1), sq_nonneg (y - 16 / 25)]

/-- Rime R17 020, item 2: the algebraic form of the Polya potential for `x^2 ≤ 1`. -/
theorem polya_potential_algebra (x : ℝ) (hx : x ^ 2 ≤ 1) :
    (1 / 5) * (8 / (3 - x) ^ 3 + 8 / (3 + x) ^ 3)
        + (3 / 5) * (1 - 2 / (3 - x) ^ 2 - 2 / (3 + x) ^ 2)
      = 3 * (549 - 195 * x ^ 2 + 31 * x ^ 4 - x ^ 6) / (5 * (9 - x ^ 2) ^ 3) := by
  have h1 : 3 - x ≠ 0 := by nlinarith
  have h2 : 3 + x ≠ 0 := by nlinarith
  have h3 : 9 - x ^ 2 ≠ 0 := by nlinarith
  field_simp
  ring

/-- Rime R17 020, item 3a: the tent antiderivative has derivative `96 (t - d) / (t + 2)^5`. -/
theorem polya_tent_deriv (d t : ℝ) (ht : t + 2 ≠ 0) :
    HasDerivAt (fun t : ℝ => -32 / (t + 2) ^ 3 + 24 * (d + 2) / (t + 2) ^ 4)
      (96 * (t - d) / (t + 2) ^ 5) t := by
  have hb : HasDerivAt (fun t : ℝ => t + 2) 1 t := (hasDerivAt_id t).add_const 2
  have h3 := (hb.pow 3).inv (pow_ne_zero 3 ht)
  have h4 := (hb.pow 4).inv (pow_ne_zero 4 ht)
  have := (h3.const_mul (-32)).add (h4.const_mul (24 * (d + 2)))
  convert this using 1
  · ext u; simp [div_eq_mul_inv]
  · simp only [Pi.pow_apply]
    field_simp
    ring

/-- Rime R17 020, item 3b: the endpoint identity for the tent integral. -/
theorem polya_tent_value (d : ℝ) (hd : 0 ≤ d) :
    (-32 / (2 + 2) ^ 3 + 24 * (d + 2) / (2 + 2) ^ 4)
        - (-32 / (d + 2) ^ 3 + 24 * (d + 2) / (d + 2) ^ 4)
        + 1 / 8 + (3 / 16) * (1 - d / 2) = 8 / (d + 2) ^ 3 := by
  have : d + 2 ≠ 0 := by linarith
  field_simp
  ring

/-- Rime R17 020: the energy margin `2 * 56/125 - 9/20 = 223/500` and the tight variant. -/
theorem polya_energy_margin :
    2 * (56 / 125 : ℚ) - 9 / 20 = 223 / 500 ∧ 2 * (44838 / 100000 : ℚ) - 9 / 20 = 11169 / 25000 := by
  norm_num

/-- The finite quantity `R` of R17 note 049 (K = 100, support-side average `.28076726`). -/
def resR : ℚ :=
  18 ^ 2 * (8 / 9) ^ 100 * (7 / (3 * 3.14159)) * 0.421 * 0.28076726
    * (1.823 * 0.36132874 + 0.00040)

/-- R17 note 049, the three preprint-free residual rows at `K = 100`:
`R * multiplier^2 < (upper - 4e-20)^2` for classical BV (`.01199088`), Lichtman
(`(17/20) * 1.000081`, `.01019307`) and Maynard II (`5/6`, `.00999240`). -/
theorem residual_rows_k100 :
    resR * 1 ^ 2 < (0.01199088 - 4 / 10 ^ 20) ^ 2 ∧
    resR * ((17 / 20) * 1.000081) ^ 2 < (0.01019307 - 4 / 10 ^ 20) ^ 2 ∧
    resR * (5 / 6) ^ 2 < (0.00999240 - 4 / 10 ^ 20) ^ 2 := by
  unfold resR
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- The finite quantity of R17 note 058 (K = 100) with Fourier mass `B`. -/
def resR58 (B : ℚ) : ℚ :=
  18 ^ 2 * (8 / 9) ^ 100 * (7 / (3 * 3.14159)) * 0.42223 * 0.28233972
    * (B * 0.34635478 + 0.00218)

/-- R17 note 058: the six K = 100 residual rows, Fourier mass `1.823` and `1.808550`,
for BV, Lichtman and Maynard II. -/
theorem residual_rows_058 :
    (resR58 1.823 * 1 ^ 2 < (0.01180655 - 4 / 10 ^ 20) ^ 2 ∧
     resR58 1.823 * ((17 / 20) * 1.000081) ^ 2 < (0.01003638 - 4 / 10 ^ 20) ^ 2 ∧
     resR58 1.823 * (5 / 6) ^ 2 < (0.00983879 - 4 / 10 ^ 20) ^ 2) ∧
    (resR58 1.808550 * 1 ^ 2 < (0.01175983 - 4 / 10 ^ 20) ^ 2 ∧
     resR58 1.808550 * ((17 / 20) * 1.000081) ^ 2 < (0.00999666 - 4 / 10 ^ 20) ^ 2 ∧
     resR58 1.808550 * (5 / 6) ^ 2 < (0.00979986 - 4 / 10 ^ 20) ^ 2) := by
  unfold resR58
  refine ⟨⟨?_, ?_, ?_⟩, ⟨?_, ?_, ?_⟩⟩ <;> norm_num

/-- Rime R17 060, target 1: `2 / (3/5 - s) <= 10/3 + 6 s` for `0 <= s <= 2/45`. -/
theorem sieve_factor_linear (s : ℝ) (h0 : 0 ≤ s) (h1 : s ≤ 2 / 45) :
    2 / (3 / 5 - s) ≤ 10 / 3 + 6 * s := by
  have hp : 0 < 3 / 5 - s := by linarith
  rw [div_le_iff₀ hp]
  nlinarith [mul_nonneg h0 (sub_nonneg.2 h1)]

/-- Rime R17 060, target 3: the `A_14` fix polynomial on `[0, 27/100]`. -/
theorem a14_fix_polynomial (t : ℝ) (h0 : 0 ≤ t) (h1 : t ≤ 27 / 100) :
    0 ≤ t - t ^ 2 / 3 + t ^ 3 / 12 ∧ t - t ^ 2 / 3 + t ^ 3 / 12 ≤ t - (31 / 100) * t ^ 2 := by
  have h2 : 0 ≤ t ^ 2 := sq_nonneg t
  have h3 : 0 ≤ t ^ 3 := pow_nonneg h0 3
  constructor
  · nlinarith [mul_nonneg h0 (sub_nonneg.2 h1), mul_nonneg h2 (sub_nonneg.2 h1)]
  · nlinarith [mul_nonneg h2 (sub_nonneg.2 h1), mul_nonneg h0 (sub_nonneg.2 h1)]

end Conf2Round17Island1Quorum
