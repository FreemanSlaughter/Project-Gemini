import Mathlib.Tactic

/-!
# The average of all pair mergers of seven entries

The seven entries have every triple below half and every quadruple above.
The inputs are permutation-averaged rows. The enumeration, projection of
coordinate measure and integration are separate from the scalar inequalities.
-/

namespace Conf2Round30.TwentyOne

/-- Average low coefficients on lists of types 1, 11, 111, 12, 2 and 3 are
a, b, c, d, e and f, respectively. Nonnegativity on six partition types
bounds the mean density of all 21 pair mergers, with no sign hypothesis. -/
theorem mean_le (a b c d e f : ℝ)
    (h7 : 0 ≤ -(7*a + 21*b + 35*c))
    (h31111 : 0 ≤ -(4*a + 6*b + 4*c + f))
    (h22111 : 0 ≤ -(3*a + 3*b + c + 6*d + 2*e))
    (h3211 : 0 ≤ 2 + 2*a + b + 2*d + e + f)
    (h2221 : 0 ≤ 2 + a + 3*d + 3*e)
    (h61 : 0 ≤ 2 + a) :
    2 + 5*a + 10*b + 10*c + 5*d + e ≤ 9/2 := by
  linarith only [h7, h31111, h22111, h3211, h2221, h61]

/-- A symmetric local table attaining the upper bound. The rows correspond to
the integer partitions of seven, ending with the single block. -/
theorem attaining_table :
    let a : ℚ := -2
    let b : ℚ := 29/16
    let c : ℚ := -11/16
    let d : ℚ := 5/16
    let e : ℚ := -5/16
    let f : ℚ := -1/8
    [-(7*a+21*b+35*c), 2+5*a+10*b+10*c+5*d+e, -(4*a+6*b+4*c+f),
      -(3*a+3*b+c+6*d+2*e), 2+3*a+3*b+c, 2+2*a+b+2*d+e+f,
      2+a+3*d+3*e, -(2*a+b), -(a+d+e), -(a+2*f), -(2*e+f), 2+a, 2+e, 2+f, 0] =
    [0,9/2,0,0,3/4,0,0,35/16,2,9/4,3/4,0,27/16,15/8,0] := by
  norm_num

/-- The two largest of the five remaining parts dominate twice their mean.
Here f is the merged share and h is the available length of the splitting interval. -/
theorem fiber (f s h : ℝ) (hs : 2*(1-f) ≤ 5*s) (hh : h ≤ 14/15 - 2*s - f) :
    h ≤ 2/15 - f/5 := by
  linarith

/-- A single exceptional weight can use at most a fifth of the total deficit.
The analogous three-exception inequality uses the smaller weight on that group. -/
theorem vertices (D C e₁ e₃ : ℝ) (hC : 0 ≤ C) (hD : 5*C ≤ D)
    (h₁ : e₁ ≤ C) (h₃ : e₃ ≤ 3*C) :
    270449*D ≤ 338062*(D-e₁) ∧
    313636*D ≤ 242783*e₃ + 419917*(D-e₃) ∧
    7*250000*D ≤ (441183 + 3*242783 + 270449 + 313636)*D := by
  constructor
  · linarith
  constructor <;> linarith

/-- Nonnegative capped densities give a proportional saving even after clipping. -/
theorem clip (a C : ℝ) (ha : 0 ≤ a) (hc : a ≤ C) (hC : 2 ≤ C) :
    (C-2)*(C-a) ≤ C*(C-max 2 a) := by
  rcases le_total 2 a with h | h
  · rw [max_eq_right h]
    nlinarith
  · rw [max_eq_left h]
    nlinarith

/-- For the two caps there are at least five caps of deficit among 21 entries. -/
theorem five_caps (C : ℝ) (hC : 1201/201 ≤ C) : 5*C ≤ 21*(C-9/2) := by
  linarith

/-- Price upper bounds in trillionths after projection of the seven-part simplex.
The starting six-part mass, tail and target are supplied by the earlier estimates. -/
theorem prices :
    let rate : ℚ := 42 * 250000 * 10^12 / 871895390625
    let C : ℚ := 1201/201
    4*188103549 + 811778 - rate*(6-9/2) < 735161881 ∧
    (C-2)*188103549 + 811778 - rate*(C-9/2)*(C-2)/C < 736728419 ∧
    (736728419 : ℚ) < 737206463 := by
  norm_num


/-- Weight after bounding the product of the five unmerged entries and the split width. -/
def weight (x : ℚ) : ℚ := 3125*(4-12*x)/(x*(1-x)^5*(2/15-x/5))

/-- All distinct pair sums on the seven vertices give the required floors. -/
theorem weight_samples :
    441183 ≤ weight (2/7) ∧ 0 ≤ weight (1/3) ∧ 242783 ≤ weight (14/45) ∧
    338062 ≤ weight (3/10) ∧ 419917 ≤ weight (13/45) ∧
    441183 ≤ weight (4/15) ∧ 441183 ≤ weight (2/9) ∧
    441183 ≤ weight (34/135) ∧ 441183 ≤ weight (38/135) := by
  norm_num [weight]

/-- Polynomial controlling the sign of the second derivative. -/
def curvature (x : ℝ) : ℝ := 567*x^5 - 1071*x^4 + 729*x^3 - 237*x^2 + 46*x - 4

/-- Positive expansion on the closed interval of all merged shares. -/
theorem curvature_pos (x : ℝ) (hl : 2/9 ≤ x) (hu : x ≤ 1/3) : 0 < curvature x := by
  let u := 9*x-2
  let v := 3-9*x
  have h₁ : 0 ≤ u := by unfold u; linarith
  have h₂ : 0 ≤ v := by unfold v; linarith
  have h : 9^5 * curvature x = 12636*v^5 + 119394*u*v^4 + 346761*u^2*v^3 +
      454896*u^3*v^2 + 279936*u^4*v + 65610*u^5 := by
    unfold curvature u v
    ring
  have hp : 0 < 9^5 * curvature x := by
    rw [h]
    rcases lt_or_eq_of_le h₁ with h₃ | h₃
    · positivity
    · have h₄ : 0 < v := by unfold u at h₃; unfold v; linarith
      positivity
  linarith

/-- The determinant magnitude, normalized by the seven row sums and six factorial. -/
theorem volume :
    (32 : ℚ)/(720*7*15*45*30*45*45*135) = 1/871895390625 := by
  norm_num

end Conf2Round30.TwentyOne
