import Mathlib.Tactic

/-!
# Numerical bounds for the two ballot estimates

The stopped walk, positive product measure and frequency integrations
are analytic inputs. The scalar implications here apply at each length.
-/

namespace Conf2Round30.TwoBallots

/-- Conditional overshoots of first two moments at most two and six give the survival bound. -/
theorem survival (b t p e : ℝ) (hb : 0 ≤ b) (ht : 1 ≤ t) (hbt : b ≤ t)
    (hp : p*t ≤ b+2) (he : e ≤ 11*p*t^2+b^2+4*b+6) :
    p*t^2 + e ≤ 32*(1+b)*t := by
  nlinarith [mul_le_mul_of_nonneg_right hp (by linarith : 0 ≤ t)]

/-- Survival on two ends and a local bound in the middle. -/
theorem bridge :
    ((32:ℚ)^2)^2 * 6^3 < (2^14)^2 ∧
    (32:ℚ)*2*6*3*9*2^14 < 2^29 := by norm_num

/-- Binwise cosine cost and the exponential-series constants for the second square. -/
theorem bins :
    (12+1+18+2:ℚ) < 36 ∧
    (11/4:ℚ)^36 < 2^54 ∧ (12:ℚ)^3 < 2^11 ∧
    (3/4:ℚ)*(7/5) > 1 ∧ 1 + 2/((3/4:ℚ)*(7/5)-1) < 64 ∧
    (2:ℚ)^14*37*2^11*2^54*64 < 2^91 := by norm_num

/-- Splitting the deficit into two independent geometric sums. -/
theorem reindex (k j a d : ℕ) (h : j + d = k + a) :
    1+a+(k-j) ≤ (1+a)*(1+d) := by
  have hle : k-j ≤ d := by omega
  nlinarith

/-- Bounds on the two geometric moments and on the physical and frequency sums. -/
theorem sums :
    2 < ((99/100:ℚ)*(14425/10000))^2 ∧
    2/(1-99/100:ℚ)^3 < 2^21 ∧ 2/(1-3/4:ℚ)^3 ≤ 2^7 ∧
    2/(1-1/2:ℚ)^3 ≤ 2^4 ∧
    ((2:ℚ)^29 * 2^91) = (2^60)^2 ∧
    60+21+7+56+1+2+4+2+2 ≤ (160:ℕ) := by norm_num

/-- Compact taper constants through the fourth derivative. -/
theorem taper :
    (630:ℚ)*16*8^3 < 2^23 ∧
    (2:ℚ)^28*2^10*16 = 2^42 ∧
    (2:ℚ)^48*16^2 = 2^56 := by norm_num

/-- With no center correction the cap discount pays for the center charge. -/
theorem cap_gate :
    (160:ℚ)-176+47*(7/80) < -10 ∧
    (160:ℚ)-174+47*(7/80) > -10 ∧
    (7/80:ℚ)+3/2/2 < 1 ∧
    1-17/24-1/512-1/1024-1/1024-(197:ℚ)/2^22 > 2/7 := by norm_num

/-- Paying the optional center correction in the previous sufficient test. -/
theorem corrected :
    1-17/24-1/512-1/1024-1/1024-(197:ℚ)/2^22-(321/80)/4096 > 2/7 := by
  norm_num

end Conf2Round30.TwoBallots
