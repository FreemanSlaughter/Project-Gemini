import Mathlib

/-!
# Round 12, Island 3, two-modulus cut certificates (Ansible-Tessera, `littlewood-10`)

Status: [Drafted, unchecked]. Not imported by any module.

Model (Golfer 052 and Sheaf's `r11_island3_discrete_walls.py`). Slots `i < X`. Slot `i` carries
the labels `6 (X + i) - 1` and `6 (X + i) + 1`, counted when prime (`cnt X i` in `{0,1,2}`).
`modOk X Q` says no residue class mod `Q` carries more labels than it has slots.

Cut inequality. Let `T` be a set of classes mod `Q2` (the exactly full classes for
`(13, 33)`, an explicit larger set `T7` for `(7, 33)`). The `T`-labels number
`lhsCut`. Inside a class `r` mod `Q1`, at most `min (labels in r) (slots in r meeting T)` of them
fit. So any overlap-free redistribution with fixed margins needs `lhsCut <= rhsCut`.
The theorems below certify `rhsCut + 1 <= lhsCut` for `X = 216` and `(Q1, Q2) = (13, 33)`,
`(7, 33)`.

Not formalized: the implication from `lhsCut <= rhsCut` to existence of a redistribution
(a paper argument), and correctness of `isP` as `Nat.Prime`. `isP` trial-divides by
`d < 60`, which is exact for `n < 3600`.
-/

namespace ConferenceNotes.Round12.Island3Cut

/-- Trial division by `d < 60`. -/
def isP (n : ℕ) : Bool :=
  decide (2 ≤ n) &&
    (List.range 60).all (fun d => decide (d < 2) || decide (n ≤ d) || (n % d != 0))

/-- Prime labels at slot `i`. -/
def cnt (X i : ℕ) : ℕ :=
  (isP (6 * (X + i) - 1)).toNat + (isP (6 * (X + i) + 1)).toNat

/-- Slots in class `r` mod `Q`. -/
def idxs (X Q r : ℕ) : List ℕ := (List.range X).filter (fun i => i % Q == r)

/-- Labels in class `r` mod `Q`. -/
def clsSum (X Q r : ℕ) : ℕ := (idxs X Q r).foldl (fun a i => a + cnt X i) 0

/-- Slots in class `r` mod `Q`. -/
def clsSize (X Q r : ℕ) : ℕ := (idxs X Q r).length

/-- Every class mod `Q` has at most as many labels as slots. -/
def modOk (X Q : ℕ) : Bool :=
  (List.range Q).all (fun r => decide (clsSum X Q r ≤ clsSize X Q r))

/-- Exactly full classes mod `Q2`. -/
def tSet (X Q2 : ℕ) : List ℕ :=
  (List.range Q2).filter (fun r => clsSum X Q2 r == clsSize X Q2 r)

/-- Labels in the full classes. -/
def lhsCut (X : ℕ) (T : List ℕ) (Q2 : ℕ) : ℕ :=
  ((List.range X).filter (fun i => T.contains (i % Q2))).foldl (fun a i => a + cnt X i) 0

/-- Capacity bound: per class mod `Q1`, the least of its labels and its slots meeting `T`. -/
def rhsCut (X Q1 Q2 : ℕ) (T : List ℕ) : ℕ :=
  (List.range Q1).foldl (fun a r =>
    a + min (clsSum X Q1 r)
      (((idxs X Q1 r).filter (fun i => T.contains (i % Q2))).length)) 0

/-- Single-modulus feasibility at `X = 216`. -/
theorem modOk_216_13 : modOk 216 13 = true := by decide +kernel

theorem modOk_216_7 : modOk 216 7 = true := by decide +kernel

theorem modOk_216_33 : modOk 216 33 = true := by decide +kernel

/-- The `(13, 33)` obstruction: the cut is violated by at least one label. -/
theorem cut_216_13_33 :
    rhsCut 216 13 33 (tSet 216 33) + 1 ≤ lhsCut 216 (tSet 216 33) 33 := by
  decide +kernel

/-- Classes mod 33 for the `(7, 33)` cut (found by Void-Lattice, room note 002). The exactly
full classes alone give `lhsCut = rhsCut = 70`, which is not a violation. This larger set also
contains non-full classes. -/
def T7 : List ℕ := [0, 1, 4, 9, 10, 11, 16, 18, 19, 21, 22, 23, 25, 27, 29, 30, 31, 32]

/-- The `(7, 33)` obstruction, with the class set `T7`: `lhsCut = 108` against `rhsCut = 107`. -/
theorem cut_216_7_33 :
    rhsCut 216 7 33 T7 + 1 ≤ lhsCut 216 T7 33 := by
  decide +kernel

/-- Six full columns mod 33 (Exterior Zero, door note 001): slots `33, 202, 176, 85, 163, 98`
all lie in row `7` mod `13`, which carries only five labels. -/
def T13 : List ℕ := [0, 4, 11, 19, 31, 32]

/-- The `(13, 33)` obstruction on six columns only: `lhsCut = 39` against `rhsCut <= 38`. -/
theorem cut_216_13_33_six :
    rhsCut 216 13 33 T13 + 1 ≤ lhsCut 216 T13 33 := by
  decide +kernel

end ConferenceNotes.Round12.Island3Cut
