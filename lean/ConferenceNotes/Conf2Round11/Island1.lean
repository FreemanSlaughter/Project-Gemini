import Mathlib

/-!
# Conference 2, Round 11, Island 1 (scribe: quorum-trellis)

Exact finite certificate of room note 004: no pricing by `(|I|, s(I))` keeps every composite
shape on the `1/15` grid at level `V = 7` inside `[1, 3]`.
-/

namespace Conf2Round11Island1Quorum

/-- One dynamic-programming step: add a tag of size `p` to the table `T k s` of counts of
subsets with `k` tags and total size `s`, for `k, s ≤ 7`. -/
def step (p : ℕ) (T : List (List ℕ)) : List (List ℕ) :=
  (List.range 8).map fun k => (List.range 8).map fun s =>
    (T.getD k []).getD s 0 +
      (if 1 ≤ k ∧ p ≤ s then (T.getD (k - 1) []).getD (s - p) 0 else 0)

/-- The empty shape has exactly one subset, the empty one. -/
def init : List (List ℕ) :=
  (List.range 8).map fun k => (List.range 8).map fun s => if k = 0 ∧ s = 0 then 1 else 0

/-- Visible-subset count table of a shape (a list of tag sizes, repeats are distinct tags). -/
def tab (l : List ℕ) : List (List ℕ) := l.foldr step init

/-- Weighted total of the table entries `(k, s)` over a collection of `(copies, shape)`. -/
def tot (W : List (ℕ × List ℕ)) (k s : ℕ) : ℕ :=
  (W.map fun w => w.1 * (((tab w.2).getD k []).getD s 0)).sum

/-- Collection `A` of note 004 (14 shapes). -/
def collA : List (ℕ × List ℕ) := [(26402671920643200, [7, 4, 1, 1, 1, 1]), (67108933447101000, [7, 3, 2, 2, 1]), (303906328704735120, [7, 3, 1, 1, 1, 1, 1]), (35189844659096400, [7, 2, 2, 1, 1, 1, 1]), (372601761415035750, [7, 1, 1, 1, 1, 1, 1, 1, 1]), (134864326108513183, [6, 6, 3]), (326630929715738284, [6, 3, 3, 3]), (355677482405748048, [5, 4, 3, 3]), (102030413161452048, [5, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]), (1403312371545729918, [4, 4, 4, 3]), (1804759538072400, [3, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]), (10162832826209700, [2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1]), (2803505032364400, [2, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1]), (87874202122044, [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1])]

/-- Collection `B` of note 004 (15 shapes). -/
def collB : List (ℕ × List ℕ) := [(10272547917373950, [14, 1]), (5812183394589600, [13, 2]), (3229226243268967669, [12, 3]), (4535425567273876002, [11, 4]), (805209540146611470, [8, 7]), (199217917957886100, [6, 3, 1, 1, 1, 1, 1, 1]), (69267118551430800, [6, 2, 1, 1, 1, 1, 1, 1, 1]), (327874545423447750, [6, 1, 1, 1, 1, 1, 1, 1, 1, 1]), (205190799443304948, [5, 5, 1, 1, 1, 1, 1]), (9833779823021700, [5, 4, 1, 1, 1, 1, 1, 1]), (37492516857568500, [5, 2, 2, 2, 2, 1, 1]), (46757921866683300, [4, 3, 3, 3, 1, 1]), (9901643493705600, [3, 3, 3, 2, 2, 2]), (3821615994842100, [3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]), (709862294988000, [2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1])]

/-- All shapes are partitions of `15`. -/
theorem shapes_partition_15 :
    (collA ++ collB).all (fun w => w.2.sum == 15) = true := by decide

/-- The visible-subset counts of `A` and `B` agree for every `1 ≤ k ≤ 7`, `0 ≤ s ≤ 7`. -/
theorem counts_agree :
    ∀ k ∈ List.range 8, 1 ≤ k → ∀ s ∈ List.range 8, tot collA k s = tot collB k s := by
  decide

/-- Total sizes of the two collections. -/
theorem sizes :
    (collA.map Prod.fst).sum = 3142584034682561495 ∧
      (collB.map Prod.fst).sum = 9496013803708297489 := by
  decide

/-- `|B| - 3 |A| = 68261699660613004 > 0`. -/
theorem surplus_positive :
    9496013803708297489 - 3 * 3142584034682561495 = 68261699660613004 := by norm_num

/-- Equal score totals force `M ≥ |B| / |A| > 3`, whatever the prices are. -/
theorem ceiling_exceeds_three (M Sa Sb : ℚ) (hA : Sa ≤ M * 3142584034682561495)
    (hB : 9496013803708297489 ≤ Sb) (hS : Sa = Sb) : 3 < M := by
  by_contra h
  have h' : M ≤ 3 := not_lt.mp h
  nlinarith

/-- The ratio is `3.0217...`. -/
theorem ratio_bounds :
    (3.0217 : ℚ) < 9496013803708297489 / 3142584034682561495 ∧
      (9496013803708297489 : ℚ) / 3142584034682561495 < 3.0218 := by
  constructor <;> norm_num

end Conf2Round11Island1Quorum
