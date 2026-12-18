import Mathlib
import ConferenceNotes.Conf2Round26.Island3Trunc

/-!
# Centered differences for the degree-eight profile

Pair the steps to keep an even polynomial after each pair.
The signed projection is half the difference at zero for an even number of parts.
-/

namespace Conf2Round27Centered

/-- Even polynomial through degree eight. -/
def E (a b c d e t : ℝ) : ℝ := a + b*t^2 + c*t^4 + d*t^6 + e*t^8

/-- Centered difference with full step h. -/
noncomputable def D (h : ℝ) (f : ℝ → ℝ) (t : ℝ) : ℝ := f (t+h/2) - f (t-h/2)

/-- The degree-eight profile in coordinates centered at one half. -/
noncomputable def G : ℝ → ℝ := E 0 (31/16) (-23/8) 3 (-1)

set_option maxHeartbeats 1500000 in
/-- A pair of steps preserves evenness and removes the leading degree. -/
theorem pair (a b c d e x y : ℝ) :
    D y (D x (E a b c d e)) =
    E (x*y*(2*b+(x^2+y^2)*c+(3*x^4+10*x^2*y^2+3*y^4)/8*d+
      (x^6+7*x^4*y^2+7*x^2*y^4+y^6)/8*e))
      (x*y*(12*c+15*(x^2+y^2)*d+7/2*(3*x^4+10*x^2*y^2+3*y^4)*e))
      (x*y*(30*d+70*(x^2+y^2)*e)) (x*y*56*e) 0 := by
  funext t
  unfold D E
  ring

/-- Six differences leave a quadratic with a variance correction. -/
theorem six (a b c d e f : ℝ) :
    D f (D e (D d (D c (D b (D a G))))) =
      fun t => a*b*c*d*e*f*(2160-1680*(a^2+b^2+c^2+d^2+e^2+f^2)-20160*t^2) := by
  unfold G
  rw [pair, pair, pair]
  funext t
  unfold E
  simp only [mul_zero, zero_mul, add_zero]
  ring

/-- The half-projection at six parts. -/
theorem q6 (a b c d e f : ℝ) :
    D f (D e (D d (D c (D b (D a G))))) 0 / 2 =
      a*b*c*d*e*f*(1080-840*(a^2+b^2+c^2+d^2+e^2+f^2)) := by
  rw [six]
  ring

/-- The negative half-projection at eight parts. -/
theorem q8 (a b c d e f g h : ℝ) :
    D h (D g (D f (D e (D d (D c (D b (D a G))))))) 0 / 2 =
      -20160*a*b*c*d*e*f*g*h := by
  rw [six]
  unfold D
  ring

/-- The six-part factor is positive throughout the simplex. -/
theorem six_lower (s : ℝ) (hs : s ≤ 1) : 240 ≤ 1080-840*s := by linarith

/-- Price the normalized six-part moment given the uniform second moment. -/
theorem price : ((1080-840*(2/7))/(720*120) : ℚ) = 7/720 := by norm_num

#print axioms pair
#print axioms six
#print axioms q6
#print axioms q8
#print axioms six_lower
#print axioms price
open Finset

/-- Alternating sum over labelled subsets in centered coordinates. -/
noncomputable def alt {k : ℕ} (x : Fin k → ℝ) (s : Finset (Fin k)) (t : ℝ) :=
  ∑ u ∈ s.powerset, (-1 : ℝ)^u.card * G (t + (∑ i ∈ s, x i)/2 - ∑ i ∈ u, x i)

/-- The empty set needs no difference. -/
theorem alt_empty {k : ℕ} (x : Fin k → ℝ) : alt x ∅ = G := by
  funext t
  simp [alt]

/-- Each extra index contributes exactly one centered difference. -/
theorem alt_insert {k : ℕ} (x : Fin k → ℝ) {i : Fin k} {s : Finset (Fin k)}
    (hi : i ∉ s) : alt x (insert i s) = D (x i) (alt x s) := by
  funext t
  unfold D alt
  rw [sum_powerset_insert hi, sum_insert hi, sub_eq_add_neg, ← sum_neg_distrib]
  congr 1
  · refine sum_congr rfl fun u _ => ?_
    rw [show t + (x i + ∑ j ∈ s, x j)/2 =
        t + x i/2 + (∑ j ∈ s, x j)/2 by ring]
  · refine sum_congr rfl fun u hu => ?_
    have h : i ∉ u := fun h => hi (mem_powerset.mp hu h)
    rw [sum_insert h, card_insert_of_notMem h, pow_succ,
      show t + (x i + ∑ j ∈ s, x j)/2 - (x i + ∑ j ∈ u, x j) =
        t - x i/2 + (∑ j ∈ s, x j)/2 - ∑ j ∈ u, x j by ring]
    ring

/-- The actual truncated profile, including the zero at one half. -/
noncomputable def truncG (s : ℝ) : ℝ := if s < 1/2 then G (1/2-s) else 0

/-- Complement pairing applies to the degree-eight profile. -/
theorem half {k : ℕ} (hk : Even k) (x : Fin k → ℝ) (hs : ∑ i, x i = 1) :
    (∑ u : Finset (Fin k), (-1 : ℝ)^u.card * truncG (∑ i ∈ u, x i)) =
      alt x univ 0 / 2 := by
  have hp : ∀ s, truncG s + truncG (1-s) = G (1/2-s) := by
    intro s
    unfold truncG
    rcases lt_trichotomy s (1/2) with h|h|h
    · rw [ite_eq_left h, ite_eq_right (by linarith), add_zero]
    · rw [h]
      norm_num [G, E]
    · rw [ite_eq_right (by linarith), ite_eq_left (by linarith), zero_add]
      unfold G E
      ring
  have H := Conf2Round26Island3Trunc.trunc_half hk x hs truncG (fun s => G (1/2-s)) hp
  unfold alt
  rw [hs, powerset_univ]
  simp only [zero_add]
  linarith

#print axioms alt_empty
#print axioms alt_insert
#print axioms half

/-- The truncated alternating sum on 6 parts of total one. -/
theorem trunc6 (x : Fin 6 → ℝ) (hs : ∑ i, x i = 1) :
    (∑ u : Finset (Fin 6), (-1 : ℝ)^u.card * truncG (∑ i ∈ u, x i)) =
      x 5*x 4*x 3*x 2*x 1*x 0*(1080-840*((x 5)^2+(x 4)^2+(x 3)^2+(x 2)^2+(x 1)^2+(x 0)^2)) := by
  have hu : (univ : Finset (Fin 6)) = insert 0 (insert 1 (insert 2 (insert 3 (insert 4 (insert 5 (∅)))))) := by decide
  rw [half (by decide) x hs, hu,
    alt_insert x (by decide),
    alt_insert x (by decide),
    alt_insert x (by decide),
    alt_insert x (by decide),
    alt_insert x (by decide),
    alt_insert x (by decide), alt_empty, q6]

#print axioms trunc6

/-- The truncated alternating sum on 8 parts of total one. -/
theorem trunc8 (x : Fin 8 → ℝ) (hs : ∑ i, x i = 1) :
    (∑ u : Finset (Fin 8), (-1 : ℝ)^u.card * truncG (∑ i ∈ u, x i)) =
      -20160*x 7*x 6*x 5*x 4*x 3*x 2*x 1*x 0 := by
  have hu : (univ : Finset (Fin 8)) = insert 0 (insert 1 (insert 2 (insert 3 (insert 4 (insert 5 (insert 6 (insert 7 (∅)))))))) := by decide
  rw [half (by decide) x hs, hu,
    alt_insert x (by decide),
    alt_insert x (by decide),
    alt_insert x (by decide),
    alt_insert x (by decide),
    alt_insert x (by decide),
    alt_insert x (by decide),
    alt_insert x (by decide),
    alt_insert x (by decide), alt_empty, q8]

#print axioms trunc8

/-- Price the k = 6 and k = 8 signed terms with a ninth cutoff. -/
theorem price_ninth :
    ((1080-840*(6/81+2/27+2/63))*(1/3)^5/(720*120) : ℚ) = 209/4723920 ∧
    (-20160*(1/9)^7/(40320*5040) : ℚ) = -1/48212327520 := by
  constructor <;> norm_num

#print axioms price_ninth
/-- When x is a giant part, the other four steps see the full polynomial. -/
theorem giant8 (x a b c d : ℝ) :
    D d (D c (D b (D a G))) (x/2) = a*b*c*d*
      (-69+270*x^2-105*x^4+(90-210*x^2)*(a^2+b^2+c^2+d^2)
       -35*(a^2+b^2+c^2+d^2)^2+14*(a^4+b^4+c^4+d^4)) := by
  unfold G
  rw [pair, pair]
  unfold E
  ring

/-- The same difference for the degree-six Beta profile. -/
theorem giant6 (x a b c d : ℝ) :
    D d (D c (D b (D a (E 0 (15/8) (-5/2) 2 0)))) (x/2) =
      a*b*c*d*60*(3*x^2+a^2+b^2+c^2+d^2-1) := by
  rw [pair, pair]
  unfold E
  ring

/-- Polynomial slope bound with t and u the second and fourth power sums. -/
theorem slope8 (y t u : ℝ) (hy : 0 ≤ y) (hy' : y ≤ 1/2)
    (ht : 0 ≤ t) (ht' : t ≤ 1) (hu : u ≤ t^2) :
    -120-720*y+1260*y^2-420*y^3+t*(-240*y+1260*y^2-840*y^3)+
      4*(14*u-35*t^2)*y^3 ≤ -75 := by
  have a : 0 ≤ 1-2*y := by linarith
  have b : 0 ≤ 1-y := by linarith
  have c : 0 ≤ 35*t^2-14*u := by nlinarith [sq_nonneg t]
  have d : 0 ≤ 1-t := by linarith
  linarith only [hy', mul_nonneg hy a, pow_nonneg hy 3,
    mul_nonneg (mul_nonneg ht hy) (mul_nonneg a b), mul_nonneg d hy,
    mul_nonneg c (pow_nonneg hy 3)]

/-- Degree-eight endpoint sign and bound for the proposed displacement. -/
theorem endpoint8 (t u : ℝ) (ht : 0 ≤ t) (ht' : t ≤ 1) (hu : 0 ≤ u)
    (hu' : u ≤ t^2) :
    0 ≤ (129-150*t+35*t^2-14*u)/(16*198) ∧
      (129-150*t+35*t^2-14*u)/(16*198) ≤ 1/16 := by
  constructor <;> nlinarith [mul_nonneg ht (show 0 ≤ 1-t by linarith), sq_nonneg (1-t)]

/-- The degree-six slope bound. -/
theorem slope6 (y t : ℝ) (hy : 0 ≤ y) (hy' : y ≤ 1/2) (ht : t ≤ 1) :
    -360 + 120*(3+t)*y ≤ -120 := by nlinarith

/-- The error triangle from a residual R and slope floor m at weight one quarter. -/
theorem area_gate (w R m : ℝ) (hm : 0 < m) :
    (R*w-m*w^2/2)/4 ≤ R^2/(8*m) := by
  rw [le_div_iff₀ (by positivity : 0 < 8*m)]
  nlinarith [sq_nonneg (R-m*w)]

#print axioms giant8
#print axioms giant6
#print axioms slope8
#print axioms endpoint8
#print axioms slope6
#print axioms area_gate
end Conf2Round27Centered
