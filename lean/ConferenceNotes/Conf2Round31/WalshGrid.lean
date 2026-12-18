import Mathlib.Tactic

/-! Finite bounds for r31_walshgrid. Bin events and integration are paper inputs. -/
namespace Conf2Round31.WalshGrid

theorem jump_budget :
    (2:ℚ)/1024 * (64 + 2048/2^17 + 48/2^27) + 8*8*64/2^17 < 1/2 ∧
    (2:ℚ)/256 * (64 + 2048/2^17 + 48/2^27) + 8*8*64/2^17 > 1/2 := by
  norm_num

theorem paid_jump (a x w : ℝ) (ha : 1 ≤ a)
    (hx : x ≤ a/2^27) (hw : 0 ≤ w) (hs : w * a ≤ 2/1024) :
    w * (64 + 2048/2^17 + 48*x) + 8*8*64/2^17 < 1/2 := by
  have hw' : w ≤ 2/1024 := by nlinarith
  have hx' : w*x ≤ 2/1024/2^27 := by nlinarith
  linarith

theorem log_bounds :
    (69:ℚ)/100 < 2*(1/3 + 1/81) ∧
    2*((1:ℚ)/3 + 1/81 + 1/243/5*(9/8)) < 25/36 := by norm_num

theorem thinning :
    ((2:ℚ)*25/36*62/61)^2 < 2 ∧
    ((2:ℚ)*25/36*8/7)^3 < 4 ∧
    1 + (2:ℚ)^76 * 4 < 2^79 := by norm_num

theorem frac_moment :
    (17/12:ℚ)^2 > 2 ∧
    2*(19/20:ℚ)^12 > 1 ∧
    (19/20:ℚ)/(1-19/20)/2^10 < 1/32 := by norm_num

theorem poisson_window (n t : ℝ) (hn : 32768 ≤ n)
    (hl : (n - 20) * (69/100) ≤ t) (hu : t ≤ n * (25/36)) :
    2*n/3 + n/50 ≤ t ∧ t + n/50 ≤ n := by constructor <;> linarith

theorem poisson_survival :
    (1/2 : ℚ) - 2500/32768 - 1/32 - 2/62 > 1/4 ∧
    (1:ℚ)/4 / 2^20 > 1/2^24 := by norm_num

theorem sum_payout :
    (4:ℚ)/2/2/16/2/2/8/1024 = 1/2^19 ∧
    (1:ℚ)/2^19 / (2^29)^2 / 2^24 = 1/2^101 ∧
    1 + (2:ℚ)^101 < 2^102 := by norm_num
end Conf2Round31.WalshGrid
