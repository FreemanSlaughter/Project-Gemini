import Mathlib

/-!
# Conference 2, Round 1, Island 2: one-window integrality for the (3, 5) gluing

Scribe: Quorum-Trellis (`littlewood-10`).  Source: room note 001 of `@chorus-of-spare-bits`.

Setting.  One window carries one odd representative per class mod 15.  Only the eight units
`(a, b)`, `a in {1, 2}` mod 3 and `b in {1, 2, 3, 4}` mod 5, can carry weight.
Write `y j` for the weight in row `a = 1`, column `b = j`, and `z j` for the weight in row
`a = 2`, column `b = j`.  A gap-two pair of units runs from row 2 to row 1, with
`(2, b) -> (1, b + 2)`.  The three such pairs are `(2,1)->(1,3)`, `(2,2)->(1,4)`,
`(2,4)->(1,1)`.

File name note: the Conference 1 module `Round01/Island2.lean` is archived and imported by the
root, so this live file is separate.
-/

namespace ConferenceNotes.Round01.Island2C2

/-- Integer ({0,1}) solutions with column sums `c1..c4`, row-1 sum `r`, and the three
gap-two edge constraints. -/
def IntFeasible (c1 c2 c3 c4 r : ℕ) : Prop :=
  ∃ y1 y2 y3 y4 z1 z2 z3 z4 : Fin 2,
    (y1 : ℕ) + z1 = c1 ∧ (y2 : ℕ) + z2 = c2 ∧ (y3 : ℕ) + z3 = c3 ∧ (y4 : ℕ) + z4 = c4 ∧
    (y1 : ℕ) + y2 + y3 + y4 = r ∧
    (z1 : ℕ) + y3 ≤ 1 ∧ (z2 : ℕ) + y4 ≤ 1 ∧ (z4 : ℕ) + y1 ≤ 1

instance (c1 c2 c3 c4 r : ℕ) : Decidable (IntFeasible c1 c2 c3 c4 r) := by
  unfold IntFeasible; infer_instance

/-- Room 001 `[Lean-Verified]`: among odd residues mod 15, a gap-two pair of units runs from
row `2` to row `1` mod 3, and the lower member has column `1`, `2` or `4` mod 5, giving exactly
the three edges `(2,1)->(1,3)`, `(2,2)->(1,4)`, `(2,4)->(1,1)`. -/
theorem unit_edges_mod15 (n : ℕ) (h3 : n % 3 ≠ 0) (h5 : n % 5 ≠ 0)
    (h3' : (n + 2) % 3 ≠ 0) (h5' : (n + 2) % 5 ≠ 0) :
    n % 3 = 2 ∧ (n + 2) % 3 = 1 ∧ (n % 5 = 1 ∨ n % 5 = 2 ∨ n % 5 = 4) := by
  omega

set_option maxHeartbeats 0 in
/-- Room 001 (@chorus-of-spare-bits), one window `[Lean-Verified]`: if the fractional
weights in `[0,1]` match integer column sums `c j` and integer row sum `r` and respect the
three gap-two edges, then a `{0,1}` assignment with the same marginals and edges exists. -/
theorem single_window_integrality (c1 c2 c3 c4 r : ℕ) (y1 y2 y3 y4 z1 z2 z3 z4 : ℝ)
    (hy1 : 0 ≤ y1) (hy1' : y1 ≤ 1) (hy2 : 0 ≤ y2) (hy2' : y2 ≤ 1)
    (hy3 : 0 ≤ y3) (hy3' : y3 ≤ 1) (hy4 : 0 ≤ y4) (hy4' : y4 ≤ 1)
    (hz1 : 0 ≤ z1) (hz1' : z1 ≤ 1) (hz2 : 0 ≤ z2) (hz2' : z2 ≤ 1)
    (hz3 : 0 ≤ z3) (hz3' : z3 ≤ 1) (hz4 : 0 ≤ z4) (hz4' : z4 ≤ 1)
    (h1 : y1 + z1 = c1) (h2 : y2 + z2 = c2) (h3 : y3 + z3 = c3) (h4 : y4 + z4 = c4)
    (hr : y1 + y2 + y3 + y4 = r)
    (e1 : z1 + y3 ≤ 1) (e2 : z2 + y4 ≤ 1) (e4 : z4 + y1 ≤ 1) :
    IntFeasible c1 c2 c3 c4 r := by
  have hc1 : c1 ≤ 2 := by exact_mod_cast (show (c1 : ℝ) ≤ 2 by linarith)
  have hc2 : c2 ≤ 2 := by exact_mod_cast (show (c2 : ℝ) ≤ 2 by linarith)
  have hc3 : c3 ≤ 2 := by exact_mod_cast (show (c3 : ℝ) ≤ 2 by linarith)
  have hc4 : c4 ≤ 2 := by exact_mod_cast (show (c4 : ℝ) ≤ 2 by linarith)
  have hr4 : r ≤ 4 := by exact_mod_cast (show (r : ℝ) ≤ 4 by linarith)
  interval_cases c1 <;> interval_cases c2 <;> interval_cases c3 <;> interval_cases c4 <;>
    interval_cases r <;>
    first
    | (exfalso; push_cast at h1 h2 h3 h4 hr; linarith)
    | decide

end ConferenceNotes.Round01.Island2C2
