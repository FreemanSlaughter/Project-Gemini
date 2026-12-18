import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-!
# Changing the joint mass on each edge of a matching

A finite signed test with zero mixed difference at each edge has the same
expectation for any independent family of edge laws with prescribed marginals.
The four weights are algebraic, so this also covers signed interpolation.
-/

namespace Conf2Round24Matching

/-- A test has zero second difference in both bits of every edge in every context. -/
def Flat (f : List (Bool × Bool) → ℚ) : Prop :=
  ∀ l r : List (Bool × Bool),
    f (l ++ (true, true) :: r) - f (l ++ (true, false) :: r) -
    f (l ++ (false, true) :: r) + f (l ++ (false, false) :: r) = 0

/-- Integrate one edge with marginal masses p and q and joint mass t. -/
def integrateEdge (p q t : ℚ) (f : List (Bool × Bool) → ℚ)
    (r : List (Bool × Bool)) : ℚ :=
  (1 - p - q + t) * f ((false, false) :: r) +
  (p - t) * f ((true, false) :: r) + (q - t) * f ((false, true) :: r) +
  t * f ((true, true) :: r)

/-- The mixed difference measures exactly the effect of varying joint occupancy. -/
theorem edge_difference (p q t u : ℚ) (f : List (Bool × Bool) → ℚ)
    (r : List (Bool × Bool)) :
    integrateEdge p q t f r - integrateEdge p q u f r =
    (t - u) * (f ((true, true) :: r) - f ((true, false) :: r) -
    f ((false, true) :: r) + f ((false, false) :: r)) := by
  unfold integrateEdge
  ring

/-- Averaging the first edge preserves the vanishing differences at all later edges. -/
theorem flat_integrate (p q t : ℚ) {f : List (Bool × Bool) → ℚ} (hf : Flat f) :
    Flat (integrateEdge p q t f) := by
  intro l r
  have h (v : Bool × Bool) := hf (v :: l) r
  simp only [List.cons_append] at h
  unfold integrateEdge
  linear_combination (1 - p - q + t) * h (false, false) + (p - t) * h (true, false) +
    (q - t) * h (false, true) + t * h (true, true)

/-- Product expectation on a matching for a given joint mass rule. -/
def evaluate (joint : ℚ → ℚ → ℚ) :
    List (ℚ × ℚ) → (List (Bool × Bool) → ℚ) → ℚ
  | [], f => f []
  | (p, q) :: tail, f => evaluate joint tail (integrateEdge p q (joint p q) f)

/-- All mixed-difference-free tests agree even when every joint mass changes. -/
theorem matching_invariance (t u : ℚ → ℚ → ℚ) (edges : List (ℚ × ℚ))
    (f : List (Bool × Bool) → ℚ) (hf : Flat f) :
    evaluate t edges f = evaluate u edges f := by
  induction edges generalizing f with
  | nil => rfl
  | cons e tail ih =>
    obtain ⟨p, q⟩ := e
    have h : integrateEdge p q (t p q) f = integrateEdge p q (u p q) f := by
      funext r
      apply sub_eq_zero.mp
      rw [edge_difference, show f ((true, true) :: r) - f ((true, false) :: r) -
        f ((false, true) :: r) + f ((false, false) :: r) = 0 from hf [] r, mul_zero]
    simp only [evaluate, h]
    exact ih _ (flat_integrate _ _ _ hf)

/-- In particular, the test cannot distinguish independent bits from no double hits. -/
theorem delete_twins (edges : List (ℚ × ℚ)) (f : List (Bool × Bool) → ℚ) (hf : Flat f) :
    evaluate (fun p q => p * q) edges f = evaluate (fun _ _ => 0) edges f :=
  matching_invariance _ _ edges f hf

end Conf2Round24Matching
