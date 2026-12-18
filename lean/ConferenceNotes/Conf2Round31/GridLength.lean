import Mathlib.Tactic

/-! Finite constants for the one-length repair on separated moving grids.
The volume argument and short-list converse are analytic inputs. -/
namespace Conf2Round31.GridLength

theorem elementary_lower :
    2*((1:ℚ)/3 + 1/(3*3^3) + 1/(5*3^5) + 1/(7*3^7) +
        1/(9*3^9) + 1/(11*3^11)) > 693147/10^6 ∧
    (986410:ℚ)/362880 > 271828/10^5 := by norm_num

theorem root_gate :
    2*(271828:ℚ)/10^5*(693147/10^6)/(647/2500) > 145607/10000 ∧
    (145607:ℚ)^125 > 16^120 * 8 * (10000:ℚ)^125 ∧
    (647:ℚ)/2500 * (483/125) - 1 = 1/312500 ∧
    1 - (647:ℚ)/2500 = 7412/10000 := by norm_num

theorem rejection :
    2 * (24*64/(2:ℚ)^14 + 12/2^24) < 1/2 ∧
    2 * (24*64/(2:ℚ)^12 + 12/2^24) > 1/2 ∧
    (1:ℚ)/16 + 4/2^24 < 1/2 ∧
    (1:ℚ)/2/2/3/2/4/3 > 1/2^9 := by norm_num

theorem endpoints (T d : ℝ) (hT : 128 ≤ T)
    (hd : 647/2500*T-26 < d) :
    2 < d ∧ T/312500 - 101 < 9/10*d ∧
    T/312500 - 101 < -T + 483/125*d := by
  constructor
  · linarith
  constructor <;> linarith

theorem budget :
    (9:ℕ) + 25 + 101 = 135 ∧
    (1/2 - 1/4 : ℚ) = 1/4 ∧
    (4:ℚ)*4*3 = 48 := by norm_num

theorem prime_charge (a b m : ℝ) (hm : 0 < m) :
    1/m * m * (a-b) = a-b := by field_simp

theorem drift :
    (11/4:ℚ)^3 < (19/10:ℚ)^5 ∧ (19/20:ℚ)/(1-19/20)/2^10 + 2/62 < 1/2 ∧
    (1/2:ℚ)/(1-10/100) < 3/5 ∧
    (271828/10^5:ℚ)*(693147/10^6) > 3/2 := by norm_num

end Conf2Round31.GridLength
