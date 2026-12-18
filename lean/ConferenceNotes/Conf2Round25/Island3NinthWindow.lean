import Mathlib

/-! Single-interval covering for the rough ninth.
Only the repeated-part quadruples (t,t,t,1-3t) are needed for necessity.
No arithmetic Type II estimate is assumed or proved. -/
namespace Conf2Round25.NinthWindow

def Hit (a b s : ℝ) : Prop := a ≤ s ∧ s ≤ b

def Tests (a b : ℝ) : Prop :=
  ∀ t : ℝ, 1/9 < t → t < 8/27 →
    Hit a b t ∨ Hit a b (2*t) ∨ Hit a b (3*t) ∨
    Hit a b (1-3*t) ∨ Hit a b (1-2*t) ∨ Hit a b (1-t)

theorem quarters {a b : ℝ} (ht : Tests a b) (hb : b ≤ 1/2) :
    (a ≤ 1/4 ∧ 1/4 ≤ b) ∨ b = 1/2 := by
  have h := ht (1/4) (by norm_num) (by norm_num)
  unfold Hit at h
  rcases h with h|h|h|h|h|h
  · left; exact h
  · right; linarith
  · linarith
  · left; constructor <;> linarith
  · right; linarith
  · linarith

theorem left_edge {a b : ℝ} (ht : Tests a b) (hb : b ≤ 1/2) :
    a ≤ 1/3 := by
  by_contra! bad
  obtain ⟨t,lo,hi⟩ := exists_between (show (1:ℝ)/9 < min (a/3) (1/6) by
    exact lt_min (by linarith) (by norm_num))
  obtain ⟨h1,h2⟩ := lt_min_iff.mp hi
  have h := ht t lo (by linarith)
  unfold Hit at h
  rcases h with h|h|h|h|h|h <;> linarith

theorem right_edge {a b : ℝ} (ht : Tests a b) (ha : 1/9 < a) :
    8/27 ≤ b := by
  by_contra! bad
  obtain ⟨t,lo,hi⟩ := exists_between (show max b (max (1/9) ((1-a)/3)) < (8:ℝ)/27 by
    exact max_lt bad (max_lt (by norm_num) (by linarith)))
  obtain ⟨h1,h2⟩ := max_lt_iff.mp lo
  obtain ⟨h3,h4⟩ := max_lt_iff.mp h2
  have h := ht t h3 hi
  unfold Hit at h
  rcases h with h|h|h|h|h|h <;> linarith

theorem strict_width {a b : ℝ} (ht : Tests a b) (hb : b ≤ 1/2)
    (ha : 1/9 < a) : 4/27 ≤ b-a := by
  by_contra! bad
  have hr := right_edge ht ha
  rcases quarters ht hb with hq|he
  · obtain ⟨t,lo,hi⟩ := exists_between (show b/2 < min a ((1-b)/3) by
      exact lt_min (by linarith) (by linarith))
    obtain ⟨h1,h2⟩ := lt_min_iff.mp hi
    have h := ht t (by linarith) (by linarith)
    unfold Hit at h
    rcases h with h|h|h|h|h|h <;> linarith
  · linarith [left_edge ht hb]

theorem width {a b : ℝ} (ht : Tests a b) (hb : b ≤ 1/2) :
    5/36 ≤ b-a := by
  rcases le_or_gt a (1/9) with ha|ha
  · rcases quarters ht hb with hq|he <;> linarith
  · linarith [strict_width ht hb ha]

/-- x and y are the two smallest parts of a rough list of length at least four. -/
theorem attain {x y : ℝ} (hx : 1/9 < x) (hxy : x ≤ y) (hs : x+3*y ≤ 1) :
    Hit (1/9) (1/4) x ∧
    (Hit (4/27) (8/27) y ∨ Hit (4/27) (8/27) (x+y)) := by
  unfold Hit
  constructor
  · constructor <;> linarith
  · rcases le_or_gt (4/27) y with h|h
    · left; constructor <;> linarith
    · right; constructor <;> linarith

/-- The refund score on a rough pair with smaller part t < 1/6 is -1.
To freeze all such pairs, the closed interval must contain [1/9,1/6]. -/
theorem refund_edge {a b : ℝ} (hb : b ≤ 1/2)
    (hp : ∀ t : ℝ, 1/9 < t → t < 1/6 → Hit a b t ∨ Hit a b (1-t)) :
    a ≤ 1/9 ∧ 1/6 ≤ b := by
  constructor
  · by_contra! bad
    obtain ⟨t,lo,hi⟩ := exists_between (show (1:ℝ)/9 < min a (1/6) by
      exact lt_min bad (by norm_num))
    obtain ⟨h1,h2⟩ := lt_min_iff.mp hi
    have h := hp t lo h2
    unfold Hit at h
    rcases h with h|h <;> linarith
  · by_contra! bad
    obtain ⟨t,lo,hi⟩ := exists_between (show max b (1/9) < (1:ℝ)/6 by
      exact max_lt bad (by norm_num))
    obtain ⟨h1,h2⟩ := max_lt_iff.mp lo
    have h := hp t h2 hi
    unfold Hit at h
    rcases h with h|h <;> linarith

theorem red : ¬ Tests (4/27) (79/270) := by
  intro h
  have h' := h (53/180) (by norm_num) (by norm_num)
  norm_num [Hit] at h'

end Conf2Round25.NinthWindow
