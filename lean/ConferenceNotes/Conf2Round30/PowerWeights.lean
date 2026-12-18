import Mathlib

/-!
# Six and eight projected odd modes with power weights

The cell and transform bounds are supplied by r30_low, r30_mid and r30_pair.
All inputs are expressed in units of one hundred-millionth.
-/

namespace Conf2Round30.PowerWeights

/-- The seven absolute costs add to the reported upper bound at 6 modes. -/
theorem tail_6 :
    (19899047122 + 8903509343 + 2672041548 + 1015539884 + 367950779 +
      7801044834 + 1196725778 : ℤ) = 41855859288 := by
  norm_num

/-- Combine both positive low charges and the signed tail at 6 modes. -/
theorem charge_6 :
    (21775997478 + 9519153566 + (1721808160 + 41855859288)/2 : ℝ) =
      (53083984768) := by
  norm_num

/-- Two lies below the sufficient ratio, which lies below three. -/
theorem threshold_6 :
    (2 : ℝ) < 217607922/10^8 ∧
    (217607922/10^8 : ℝ) < 115514956392/(53083984768) ∧
    (115514956392 : ℝ) / (53083984768) < 3 := by
  norm_num

#print axioms tail_6
#print axioms charge_6
#print axioms threshold_6

/-- The seven absolute costs add to the reported upper bound at 8 modes. -/
theorem tail_8 :
    (28928659668 + 13374749657 + 4106338406 + 1536780099 + 555370678 +
      11767162563 + 1805078363 : ℤ) = 62074139434 := by
  norm_num

/-- Combine both positive low charges and the signed tail at 8 modes. -/
theorem charge_8 :
    (22223734230 + 12295449505 + (1219861047 + 62074139434)/2 : ℝ) =
      (132332367951/2) := by
  norm_num

/-- Two lies below the sufficient ratio, which lies below three. -/
theorem threshold_8 :
    (2 : ℝ) < 216382287/10^8 ∧
    (216382287/10^8 : ℝ) < 143171902682/(132332367951/2) ∧
    (143171902682 : ℝ) / (132332367951/2) < 3 := by
  norm_num

#print axioms tail_8
#print axioms charge_8
#print axioms threshold_8

end Conf2Round30.PowerWeights
