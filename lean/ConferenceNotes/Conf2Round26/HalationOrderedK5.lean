import Mathlib

/-!
# Round 26, Island 3 (halation draft): the ordered five-part bound

The five-part score `Q5 a1 a2 a3 a4 a5 g y` (iterated backward difference) is invariant under
every adjacent transposition of its parts, hence under all of `S_5`. So the integral over all
orderings is `5!` times the integral over `a1 <= ... <= a5`, and on the ordered cell the two
smallest parts `a1, a2` may be taken inner, giving `|Q5| <= 12 a1 a2`.
Standalone: `bd` is restated here with the same definition as `Conf2Round26Island3.bd`.
-/

namespace HalationOrderedK5

/-- Backward difference `Delta_a f (y) = f y - f (y - a)`. -/
def bd (a : ℝ) (f : ℝ → ℝ) (y : ℝ) : ℝ := f y - f (y - a)

theorem bd_comm (a b : ℝ) (f : ℝ → ℝ) : bd a (bd b f) = bd b (bd a f) := by
  funext y
  simp only [bd]
  ring_nf

/-- The five-part score in canonical order. -/
def Q5 (a1 a2 a3 a4 a5 : ℝ) (g : ℝ → ℝ) : ℝ → ℝ := bd a1 (bd a2 (bd a3 (bd a4 (bd a5 g))))

theorem Q5_swap12 (a1 a2 a3 a4 a5 : ℝ) (g : ℝ → ℝ) :
    Q5 a1 a2 a3 a4 a5 g = Q5 a2 a1 a3 a4 a5 g := by
  unfold Q5; rw [bd_comm a1 a2]

theorem Q5_swap23 (a1 a2 a3 a4 a5 : ℝ) (g : ℝ → ℝ) :
    Q5 a1 a2 a3 a4 a5 g = Q5 a1 a3 a2 a4 a5 g := by
  unfold Q5; rw [bd_comm a2 a3]

theorem Q5_swap34 (a1 a2 a3 a4 a5 : ℝ) (g : ℝ → ℝ) :
    Q5 a1 a2 a3 a4 a5 g = Q5 a1 a2 a4 a3 a5 g := by
  unfold Q5; rw [bd_comm a3 a4]

theorem Q5_swap45 (a1 a2 a3 a4 a5 : ℝ) (g : ℝ → ℝ) :
    Q5 a1 a2 a3 a4 a5 g = Q5 a1 a2 a3 a5 a4 g := by
  unfold Q5; rw [bd_comm a4 a5]

/-- The canonical score equals the form with `a1, a2` inner (three outer moves). -/
theorem Q5_inner12 (a1 a2 a3 a4 a5 : ℝ) (g : ℝ → ℝ) :
    Q5 a1 a2 a3 a4 a5 g = bd a3 (bd a4 (bd a5 (bd a1 (bd a2 g)))) := by
  unfold Q5
  -- move the pair (a1, a2) past a3, a4, a5 one step at a time
  have e1 : bd a2 (bd a3 (bd a4 (bd a5 g))) = bd a3 (bd a2 (bd a4 (bd a5 g))) := bd_comm a2 a3 _
  have e2 : bd a2 (bd a4 (bd a5 g)) = bd a4 (bd a2 (bd a5 g)) := bd_comm a2 a4 _
  have e3 : bd a2 (bd a5 g) = bd a5 (bd a2 g) := bd_comm a2 a5 _
  have f1 : bd a1 (bd a3 (bd a4 (bd a5 (bd a2 g)))) = bd a3 (bd a1 (bd a4 (bd a5 (bd a2 g)))) :=
    bd_comm a1 a3 _
  have f2 : bd a1 (bd a4 (bd a5 (bd a2 g))) = bd a4 (bd a1 (bd a5 (bd a2 g))) := bd_comm a1 a4 _
  have f3 : bd a1 (bd a5 (bd a2 g)) = bd a5 (bd a1 (bd a2 g)) := bd_comm a1 a5 _
  rw [e1, e2, e3, f1, f2, f3]

theorem bd_abs_le_of_nonneg (a M : ℝ) (f : ℝ → ℝ) (h0 : ∀ y, 0 ≤ f y) (hM : ∀ y, f y ≤ M)
    (y : ℝ) : |bd a f y| ≤ M := by
  unfold bd
  rw [abs_le]
  constructor <;> linarith [h0 y, h0 (y - a), hM y, hM (y - a)]

theorem bd_abs_le_double (a M : ℝ) (f : ℝ → ℝ) (hM : ∀ y, |f y| ≤ M) (y : ℝ) :
    |bd a f y| ≤ 2 * M := by
  unfold bd
  have h1 := hM y
  have h2 := hM (y - a)
  rw [abs_le] at *
  constructor <;> linarith [h1.1, h1.2, h2.1, h2.2]

/-- Ordered five-part bound: with `0 <= g'' <= 3` in discrete form, the canonical score at
`(a1, ..., a5)` is at most `12 a1 a2`. On the ordered cell `a1 <= ... <= a5` these are the two
smallest parts. -/
theorem Q5_ordered_bound (g : ℝ → ℝ)
    (hg : ∀ a b y : ℝ, 0 ≤ a → 0 ≤ b → 0 ≤ bd a (bd b g) y ∧ bd a (bd b g) y ≤ 3 * a * b)
    (a1 a2 a3 a4 a5 : ℝ) (h1 : 0 ≤ a1) (h2 : 0 ≤ a2) (y : ℝ) :
    |Q5 a1 a2 a3 a4 a5 g y| ≤ 12 * a1 * a2 := by
  rw [Q5_inner12]
  have hF : ∀ z, |bd a5 (bd a1 (bd a2 g)) z| ≤ 3 * a1 * a2 :=
    fun z => bd_abs_le_of_nonneg a5 (3 * a1 * a2) _ (fun w => (hg a1 a2 w h1 h2).1)
      (fun w => (hg a1 a2 w h1 h2).2) z
  have hG : ∀ z, |bd a4 (bd a5 (bd a1 (bd a2 g))) z| ≤ 2 * (3 * a1 * a2) :=
    fun z => bd_abs_le_double a4 _ _ hF z
  have hH := bd_abs_le_double a3 _ _ hG y
  linarith

end HalationOrderedK5
