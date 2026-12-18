import Mathlib

/-!
# The four-mode positive five-part charge

The chamber decomposition, derivative estimate and enumeration of Bernstein
coefficients are external. These gates handle a nonnegative basis, the residual
step, Taylor arithmetic and the sum from r28_c5.json.
-/

namespace Conf2Round28.FiveCharge

/-- A nonnegative basis transfers a coefficient bound to the positive part. -/
theorem transfer {ι : Type*} (s : Finset ι) (w a b : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hb : ∀ i ∈ s, 0 ≤ b i)
    (h : ∀ i ∈ s, a i ≤ b i) :
    max 0 (∑ i ∈ s, w i * a i) ≤ ∑ i ∈ s, w i * b i := by
  apply max_le
  · exact Finset.sum_nonneg fun i hi => mul_nonneg (hw i hi) (hb i hi)
  · exact Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (h i hi) (hw i hi)

/-- Raising every coefficient by at least the weighted residual covers the row. -/
theorem correction {ι : Type*} (s : Finset ι) (w a b : ι → ℝ) (r t : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hb : ∀ i ∈ s, a i + t ≤ b i)
    (h : r ≤ (∑ i ∈ s, w i * a i) + (∑ i ∈ s, w i) * t) :
    r ≤ ∑ i ∈ s, w i * b i := by
  rw [Finset.sum_mul, ← Finset.sum_add_distrib] at h
  refine h.trans (Finset.sum_le_sum fun i hi => ?_)
  rw [← mul_add]
  exact mul_le_mul_of_nonneg_left (hb i hi) (hw i hi)

/-- The seven volume fractions sum to one. -/
theorem volumes : (1 + 5 + 15 + 20 + 10 + 15 + 30 : ℚ) / 96 = 1 := by norm_num

/-- The fifth derivative error contributes at most one part in 180 of its supremum. -/
theorem normalization : (2 : ℚ)^5 / 2 / (120 * 24) = 1/180 := by norm_num

/-- The exact uniform coefficient mean after weighting all seven chambers. -/
theorem means :
    ((20 : ℚ)*38502893698569 + 10*325857056966007 + 30*453483771695947) /
      (96*8855*10^10) = 293885693241831 / 141680000000000 := by norm_num

/-- Integer upper estimate on the Taylor error, using pi bounded by 22/7. -/
theorem tail :
    ((19 : ℚ) + 21*3^26 + 4*5^26 + 2*7^26) * (11/14)^26 /
      (180 * 51090942171709440000) < 386351/10^8 := by norm_num

/-- Sum of the polynomial and the Taylor upper bounds. -/
theorem total :
    (293885693241831 : ℚ)/141680000000000 + 386351/10^8 < 2078156/10^6 := by
  norm_num

/-- Conditional replacement of a separable old charge in the four-mode total. -/
theorem replace (other old new : ℝ)
    (h : other + old ≤ 14145941/10^6) (ho : 2340088/10^6 ≤ old)
    (hn : new < 2078156/10^6) : 2*(other + new) < 27768018/10^6 := by
  linarith

/-- Triangle coefficient means plus the third-derivative Taylor bound. -/
theorem third :
    ((433167291552483 : ℚ) / 24850000000000 + 3 * (16892182042467/4970000000000)) / 4 +
    (19 + 21 * 3^34 + 4 * 5^34 + 2 * 7^34) * (11/14)^34 /
      (3 * 8222838654177922817725562880000000) < 6906942/10^6 := by norm_num

/-- Upper bound on the signed odd tail from the two signed Mellin rows. -/
theorem signed (E P S₃ S₅ : ℝ) (he : E < 27768019/10^6)
    (hp : 24041630/10^6 < P) (h3 : 6422300/10^6 < S₃)
    (h5 : -(3370489/10^6) < S₅) :
    E - P - S₃ - S₅ < 674578/10^6 := by linarith

/-- Sufficient absolute tail for a strict margin at two. -/
theorem tail_gate (B C₃ C₅ S : ℝ) (hb : B ≤ 9123244/10^6)
    (h3 : C₃ < 6906942/10^6) (h5 : C₅ < 2078156/10^6)
    (hs : S ≤ 674578/10^6) :
    2 * (C₃ + C₅ + (B + S)/2) < 27768018/10^6 := by linarith

/-- Sum of the external numerical rows, keeping the pooled tail. -/
theorem u76 :
    (3940506 + 2082409 + 944731 + 778766 + 1 + 408026 : ℚ) / 10^6 =
      8154439 / 10^6 := by norm_num

/-- Ratio at the external U76 tail price. -/
theorem rescue :
    (27768018 : ℚ) / (6906942 + 2078156 + (8154439 + 674578)/2) = 18512012/8933071 ∧
    (20723 : ℚ)/10000 < 18512012/8933071 ∧ (18512012 : ℚ)/8933071 < 20724/10000 := by
  norm_num

#print axioms third
#print axioms signed
#print axioms tail_gate
#print axioms u76
#print axioms rescue
#print axioms transfer
#print axioms correction
#print axioms volumes
#print axioms normalization
#print axioms means
#print axioms tail
#print axioms total
#print axioms replace

end Conf2Round28.FiveCharge
